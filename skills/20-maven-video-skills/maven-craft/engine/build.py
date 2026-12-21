"""Blender entry point. Normally run through tools/copperwild.py; directly:

blender -b -P <skill>/engine/build.py -- <project> [--aspect 9:16] [--stills shots|f1,f2,...] [--samples N]
                                          [--nosave] [--lineup NAME,NAME|all] [--check]

Builds the film from <project>/shots.py, writes out/shots_<aspect>.json, out/cues.json, out/captions.json
and saves <render_dir>/<slug>_<aspect>.blend (editable). --stills renders PNG stills (3 per shot with
'shots': start+6, middle, end-4) into <render_dir>/<aspect>/stills. --lineup renders a cast sheet.
"""
import importlib
import json
import math
import sys
from pathlib import Path

ENGINE = Path(__file__).resolve().parent
sys.path.insert(0, str(ENGINE))
sys.dont_write_bytecode = True

import bpy  # noqa: E402
import cw  # noqa: E402
from cw import motion, camera as camlib  # noqa: E402

ARGS = sys.argv[sys.argv.index("--") + 1:] if "--" in sys.argv else []


def opt(name, default=None):
    return ARGS[ARGS.index(name) + 1] if name in ARGS else default


def render_stills(film, info, frames, samples):
    out = film.render_root / film.tag / "stills"
    out.mkdir(parents=True, exist_ok=True)
    by = {s["scene"]: s for s in info["shots"]}
    for f in frames:
        shot = next((s for s in info["shots"] if s["f0"] <= f <= s["f1"]), None)
        if not shot:
            continue
        sc = bpy.data.scenes[shot["scene"]]
        bpy.context.window.scene = sc
        sc.cycles.samples = samples
        sc.frame_set(f)
        sc.camera = bpy.data.objects[shot["camera"]]
        sc.render.filepath = str(out / f"f{f:05d}.png")
        sc.render.use_overwrite = True
        bpy.ops.render.render(write_still=True, scene=sc.name)
        print("STILL", sc.render.filepath, shot["name"], flush=True)


def lineup(film, names):
    """Every requested character side by side on a plain stage (cast sheet / checking new characters)."""
    import cw.cast as C
    if names == ["all"]:
        r = C.roster()
        names = [n for group in r.values() for n in group]
    scene = bpy.data.scenes.new("Lineup")
    bpy.context.window.scene = scene
    film.render_settings(scene)
    scene.render.resolution_x, scene.render.resolution_y = max(1200, 330 * len(names)), 900
    w = bpy.data.worlds.new("Lineup")
    w.use_nodes = True
    w.node_tree.nodes["Background"].inputs[0].default_value = (0.55, 0.6, 0.75, 1)
    w.node_tree.nodes["Background"].inputs[1].default_value = .6
    scene.world = w
    coll = cw.kitlib.new_collection(scene.collection, "Lineup cast")
    film.sets["lineup"] = type("S", (), {"cast_coll": coll, "scene": scene, "key": "lineup", "ground_names": lambda s: set()})()
    film.current = "lineup"
    xs = []
    x = 0.0
    for n in names:
        spec = film.cast_specs.get(n, {}) if not n.startswith("extra:") else {"from": n}
        t = cw.cast.build(coll, n.split(":")[-1] if n.startswith("extra:") else n, spec, project_dir=film.dir)
        width = 2.6 if t.kind == "monster" else 1.3
        x += width / 2
        t.rig.location = (x, 0, 0)
        xs.append(x)
        x += width / 2 + .25
    b = cw.kitlib.Blocks()
    b.box((x / 2, 0, -.05), (x + 4, 8, .1), cw.kitlib.mat("Lineup / floor", "3a4258", .1))
    b.make("Lineup floor", coll)
    cam = bpy.data.objects.new("Lineup cam", bpy.data.cameras.new("Lineup cam"))
    coll.objects.link(cam)
    cam.data.type = "ORTHO"
    cam.data.ortho_scale = x + .8
    cam.location = (x / 2, -20, 2.4)
    cam.rotation_euler = (math.radians(86), 0, 0)
    scene.camera = cam
    sun = bpy.data.objects.new("Key", bpy.data.lights.new("Key", "SUN"))
    sun.data.energy = 3.0
    sun.rotation_euler = (math.radians(50), 0, math.radians(-30))
    coll.objects.link(sun)
    out = film.render_root / "lineup.png"
    out.parent.mkdir(parents=True, exist_ok=True)
    scene.render.filepath = str(out)
    scene.render.use_overwrite = True
    scene.cycles.samples = 24
    bpy.ops.render.render(write_still=True)
    print("LINEUP", out, names, flush=True)


def main():
    project = Path(ARGS[0]).resolve()
    film = cw.Film(project, aspect=opt("--aspect"))
    if opt("--samples"):
        film.cfg["samples"] = int(opt("--samples"))
    film.setup()
    if "--lineup" in ARGS:
        lineup(film, opt("--lineup").split(","))
        return
    sys.path.insert(0, str(project))
    shots = importlib.import_module(film.cfg.get("shots", "shots").removesuffix(".py"))
    end = shots.build(film)
    info = film.finish(end)
    print("SHOTS", len(info["shots"]), "END", end, "ASPECT", film.aspect, flush=True)
    for s in info["shots"]:
        print(f"  {s['f0']:5d}-{s['f1']:5d}  {s['scene']:<28} {s['name']}")
    print("CUES", len(motion.CUES), "CAPTIONS", len(json.loads((film.out / 'captions.json').read_text(encoding='utf-8'))))
    if "--nosave" not in ARGS:
        print("SAVED", film.save(), flush=True)
    st = opt("--stills")
    if st:
        if st == "shots":
            frames = []
            for s in info["shots"]:
                a, b = s["f0"], s["f1"]
                frames += sorted({min(b, a + 6), (a + b) // 2, max(a, b - 4)})
        else:
            frames = [int(v) for v in st.split(",")]
        render_stills(film, info, frames, int(opt("--still-samples", 24)))


if __name__ == "__main__":
    try:
        main()
    except Exception:
        import traceback
        traceback.print_exc()
        sys.exit(1)
