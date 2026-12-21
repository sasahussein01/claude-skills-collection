"""Check the maven-craft package.

  py -3.12 verify_skill.py [--source <original minecraft-kit folder>] [--poppy <original last-poppy folder>] [--smoke]

1. bundled kit files are byte-identical to the source kit (when --source is given)
2. reference copies match their sources (The Relay .blend differs only by its relinked sound path)
3. no absolute drive paths in engine / tools / templates / reference code
4. every .blend opens in Blender: scenes, rigs, asset collections, actions; The Relay's sound resolves
5. --smoke: scaffold the template into a temp folder and build it in every ratio (no render)
"""
import hashlib
import json
import re
import shutil
import subprocess
import sys
import tempfile
from pathlib import Path

SKILL = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(SKILL / "tools"))
import copperwild as T  # noqa: E402

OK, BAD = [], []


def check(cond, msg):
    (OK if cond else BAD).append(msg)
    print(("ok   " if cond else "FAIL ") + msg)


def sha(p):
    return hashlib.sha256(Path(p).read_bytes()).hexdigest()


def arg(name):
    return sys.argv[sys.argv.index(name) + 1] if name in sys.argv else None


BLEND_CHECK = r'''
import bpy, json, sys, os
out = {"scenes": [s.name for s in bpy.data.scenes],
       "rigs": sorted(o.name for o in bpy.data.objects if o.type == "ARMATURE"),
       "assets": sorted(c.name for c in bpy.data.collections if c.asset_data),
       "actions": sorted(a.name for a in bpy.data.actions),
       "markers": sum(len(s.timeline_markers) for s in bpy.data.scenes),
       "sounds": [(s.filepath, os.path.exists(bpy.path.abspath(s.filepath))) for s in bpy.data.sounds],
       "images_missing": [i.filepath for i in bpy.data.images if i.filepath and not os.path.exists(bpy.path.abspath(i.filepath))]}
print("JSON" + json.dumps(out))
'''


def blend_info(path):
    tmp = Path(tempfile.mkdtemp()) / "chk.py"
    tmp.write_text(BLEND_CHECK)
    p = subprocess.run([T.blender(), "-b", str(path), "--python-exit-code", "1", "-P", str(tmp)],
                       capture_output=True, text=True, encoding="utf-8", errors="replace")
    line = next((l for l in p.stdout.splitlines() if l.startswith("JSON")), None)
    return json.loads(line[4:]) if line else None


def main():
    kit = SKILL / "kit"
    # 1. kit vs source
    src = arg("--source")
    if src:
        src = Path(src)
        files = [p for p in src.rglob("*") if p.is_file() and "__pycache__" not in p.parts and "The Relay" not in p.name and p.suffix != ".png"]
        same = [p for p in files if (kit / p.relative_to(src)).exists() and sha(p) == sha(kit / p.relative_to(src))]
        check(len(same) == len(files), f"kit: {len(same)}/{len(files)} source files byte-identical in kit/ (preview PNGs left out)")
    # 2. Last Poppy reference
    lp = arg("--poppy")
    if lp:
        lp = Path(lp)
        ref = SKILL / "reference" / "the-last-poppy"
        pairs = [(lp / "audio/make_design.py", ref / "audio/make_design.py"), (lp / "audio/sounddesign.json", ref / "audio/sounddesign.json"),
                 (lp / "CREDITS.md", ref / "CREDITS.md"), (lp / "out/cues.json", ref / "out/cues.json")]
        pairs += [(p, ref / "film" / p.name) for p in (lp / "film").glob("shots_p*.py")]
        pairs += [(lp / "film" / n, ref / "film" / n) for n in ("anim.py", "props.py", "world.py", "captions.py")]
        same = [a for a, b in pairs if b.exists() and sha(a) == sha(b)]
        check(len(same) == len(pairs), f"Last Poppy reference: {len(same)}/{len(pairs)} files identical (kit.py/build.py/assemble.py/render*.sh have portable paths)")
    # 3. absolute paths in code
    bad = []
    pat = re.compile(r"""["'(=\s][A-Za-z]:[\\/]+(?!Program Files|Windows)[\w .-]+[\\/]|/d/reels|/c/reels""")
    for d in ("engine", "tools", "templates", "reference/the-last-poppy/film"):
        for p in (SKILL / d).rglob("*"):
            if p.suffix in (".py", ".json", ".sh") and p.name != "verify_skill.py":
                for i, line in enumerate(p.read_text(encoding="utf-8", errors="replace").splitlines(), 1):
                    if pat.search(line) and "Windows\\Fonts" not in line and "glob(" not in line:
                        bad.append(f"{p.relative_to(SKILL)}:{i}: {line.strip()[:90]}")
    check(not bad, "no absolute drive paths in code" + ("" if not bad else ":\n      " + "\n      ".join(bad)))
    # 4. blends
    expect = {"kit/Copperwild - Voxel Story Kit.blend": 5, "kit/expanded/Copperwild - Expanded Kit.blend": 20,
              "kit/expanded/monster-villains/Copperwild - Monster Villains Edition.blend": 25,
              "reference/the-relay/Copperwild - The Relay.blend": 5}
    for rel, n in expect.items():
        info = blend_info(SKILL / rel)
        if not info:
            check(False, f"{rel} opens in Blender")
            continue
        rigs = [r for r in info["rigs"] if r.endswith("| Rig")]
        check(len(rigs) >= n, f"{rel}: opens; {len(info['scenes'])} scenes, {len(rigs)} rigs (>= {n}), "
                              f"{len(info['assets'])} asset collections, {len(info['actions'])} actions")
        if info["sounds"]:
            check(all(e for _, e in info["sounds"]), f"{rel}: sound files resolve {info['sounds']}")
        check(not info["images_missing"], f"{rel}: no missing images")
    # 5. smoke build
    if "--smoke" in sys.argv:
        tmp = Path(tempfile.mkdtemp(prefix="cw-smoke-"))
        proj = tmp / "smoke"
        subprocess.run([sys.executable, str(SKILL / "tools/copperwild.py"), "new", str(proj), "--render-dir", str(tmp / "render")], check=True)
        cfg = json.loads((proj / "film.json").read_text())
        for a in cfg["aspects"]:
            p = subprocess.run([sys.executable, str(SKILL / "tools/copperwild.py"), "build", str(proj), "--aspect", a, "--nosave"],
                               capture_output=True, text=True, encoding="utf-8", errors="replace")
            info = json.loads((proj / "out" / f"shots_{a.replace(':', 'x')}.json").read_text()) if p.returncode == 0 else None
            check(bool(info and len(info["shots"]) == 3), f"smoke build {a}: {len(info['shots']) if info else 'FAILED'} shots")
        cues = json.loads((proj / "out/cues.json").read_text())
        check(len(cues["events"]) > 5, f"smoke cues: {len(cues['events'])} events")
        shutil.rmtree(tmp, ignore_errors=True)
    print(f"\n{len(OK)} passed, {len(BAD)} failed")
    sys.exit(1 if BAD else 0)


if __name__ == "__main__":
    main()
