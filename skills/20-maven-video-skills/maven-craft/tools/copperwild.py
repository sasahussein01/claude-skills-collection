"""Copperwild film tool. Run with any Python 3.10+ that has Pillow (on Maven's PC: py -3.12).

  copperwild.py new <dir> [--title T] [--aspects 9:16,16:9] [--ref 9:16] [--mode silent|narrated] [--render-dir D]
  copperwild.py build    <project> [--aspect A|all]                 build + save the editable .blend(s)
  copperwild.py stills   <project> [--aspect A|all] [--frames 1,50]  3 stills per shot + labelled contact sheet
  copperwild.py render   <project> [--aspect A] [--range a-b] [--chunk 60] [--preview] [--frame-timeout 30]
  copperwild.py captions <project> [--aspect A]                      out/captions_<aspect>.ass
  copperwild.py assemble <project> [--aspect A] [--part N | --range a-b] [--audio F] [--preview]
                           [--no-captions] [--fade-in S] [--fade-out S] [--out F] [--lufs -14 [--tp -1.8]]
  copperwild.py lineup   [<project>] [--names Nori,Vale,extra:golem | all]   cast sheet render
  copperwild.py vo       <project> [--lang ar|en] [--words words.json]       voice-over line timings
  copperwild.py sheet    <out.jpg> <cols> <images...>
  copperwild.py loudness <media>

Blender: $BLENDER, else the newest 'Blender Foundation/Blender */blender' install, else 'blender' on PATH.
"""
import glob
import json
import os
import re
import shutil
import subprocess
import sys
import time
from pathlib import Path

SKILL = Path(__file__).resolve().parents[1]
ENGINE = SKILL / "engine" / "build.py"
TEMPLATE = SKILL / "templates" / "film"
FONTS = SKILL / "fonts"
sys.path.insert(0, str(SKILL / "engine"))
from cw.aspect import resolution, tag as atag  # noqa: E402  (pure python, no bpy)

GPU_EXPR = """
import bpy
p = bpy.context.preferences.addons['cycles'].preferences
use = False
for b in ('OPTIX', 'CUDA', 'HIP', 'METAL', 'ONEAPI'):
    try:
        p.compute_device_type = b
        p.refresh_devices()
    except Exception:
        continue
    ds = [d for d in p.devices if d.type == b]
    if ds:
        for d in p.devices:
            d.use = d in ds
        use = True
        break
for s in bpy.data.scenes:
    s.cycles.device = 'GPU' if use else 'CPU'
"""
PREVIEW_EXPR = """
import bpy
for s in bpy.data.scenes:
    s.render.resolution_percentage = 50
    s.cycles.samples = 8
    s.eevee.taa_render_samples = 4
    s.render.image_settings.file_format = 'JPEG'
    s.render.image_settings.quality = 88
"""


# ---------------------------------------------------------------- helpers
def blender():
    if os.environ.get("BLENDER"):
        return os.environ["BLENDER"]
    found = sorted(glob.glob(r"C:\Program Files\Blender Foundation\Blender */blender.exe")
                   + glob.glob("/Applications/Blender*.app/Contents/MacOS/Blender")
                   + glob.glob("/usr/share/blender*/blender"))
    return found[-1] if found else (shutil.which("blender") or "blender")


def arg(argv, name, default=None):
    return argv[argv.index(name) + 1] if name in argv else default


def load(project):
    project = Path(project).resolve()
    return project, json.loads((project / "film.json").read_text(encoding="utf-8"))


def aspects_of(cfg, choice):
    allv = cfg.get("aspects") or [cfg.get("aspect", "9:16")]
    return allv if choice == "all" else [choice] if choice else allv[:1]


def shots_info(project, aspect):
    p = project / "out" / f"shots_{atag(aspect)}.json"
    if not p.exists():
        sys.exit(f"no {p.name}: run `copperwild.py build {project} --aspect {aspect}` first")
    return json.loads(p.read_text(encoding="utf-8"))


def run_blender(args, timeout=None, log=None):
    cmd = [blender(), "-b", *args]
    t = time.time()
    with open(log, "w", encoding="utf-8", errors="replace") if log else open(os.devnull, "w") as fh:
        try:
            p = subprocess.run(cmd, stdout=subprocess.PIPE if not log else fh, stderr=subprocess.STDOUT,
                               text=True, encoding="utf-8", errors="replace", timeout=timeout)
        except subprocess.TimeoutExpired:
            return 124, "", time.time() - t
    return p.returncode, (p.stdout or ""), time.time() - t


# ---------------------------------------------------------------- commands
def cmd_new(argv):
    dst = Path(argv[0]).resolve()
    if dst.exists() and any(dst.iterdir()):
        sys.exit(f"{dst} exists and is not empty")
    shutil.copytree(TEMPLATE, dst, dirs_exist_ok=True)
    cfg = json.loads((dst / "film.json").read_text(encoding="utf-8"))
    cfg["slug"] = dst.name
    cfg["title"] = arg(argv, "--title", dst.name.replace("-", " ").title())
    if arg(argv, "--aspects"):
        cfg["aspects"] = arg(argv, "--aspects").split(",")
    cfg["ref_aspect"] = arg(argv, "--ref", cfg["aspects"][0])
    cfg["mode"] = arg(argv, "--mode", cfg["mode"])
    cfg["render_dir"] = arg(argv, "--render-dir", "")
    (dst / "film.json").write_text(json.dumps(cfg, indent=1, ensure_ascii=False), encoding="utf-8")
    print(f"new film at {dst}\n  edit cast.json, shots.py, captions.json; then: copperwild.py stills {dst}")


def cmd_build(argv, stills=None):
    project, cfg = load(argv[0])
    out = []
    for a in aspects_of(cfg, arg(argv, "--aspect")):
        extra = ["--stills", stills] if stills else []
        if arg(argv, "--samples"):
            extra += ["--samples", arg(argv, "--samples")]
        if "--nosave" in argv:
            extra.append("--nosave")
        code, text, dt = run_blender(["--python-exit-code", "1", "-P", str(ENGINE), "--", str(project), "--aspect", a, *extra])
        lines = [l for l in text.splitlines() if l.startswith(("SHOTS", "  ", "CUES", "SAVED", "STILL", "Traceback", "  File", "Error", "edit scene"))
                 or "Error" in l]
        print(f"== {a}  ({dt:.0f} s, exit {code})")
        print("\n".join(lines[-80:]))
        if code:
            print(text[-4000:])
            sys.exit(code)
        out.append(a)
    return project, cfg, out


def cmd_stills(argv):
    project, cfg, aspects = cmd_build(argv, stills=arg(argv, "--frames", "shots"))
    for a in aspects:
        info = shots_info(project, a)
        sd = Path(info["frames"]).parent / "stills"
        files = sorted(sd.glob("f*.png"))
        want = set()
        if arg(argv, "--frames"):
            want = {int(v) for v in arg(argv, "--frames").split(",")}
        else:
            for s in info["shots"]:
                a0, b0 = s["f0"], s["f1"]
                want |= {min(b0, a0 + 6), (a0 + b0) // 2, max(a0, b0 - 4)}
        files = [f for f in files if int(re.sub(r"\D", "", f.stem)) in want]
        names = {}
        for s in info["shots"]:
            for f in range(s["f0"], s["f1"] + 1):
                names[f] = s["name"]
        out = sd.parent / f"sheet_{atag(a)}.jpg"
        portrait = info["resolution"][0] < info["resolution"][1]
        sheet(out, min(9 if portrait else 3, max(1, len(files))), files, names)
        print("SHEET", out)


def sheet(out, cols, files, names=None):
    from PIL import Image, ImageDraw, ImageFont
    names = names or {}
    ims = []
    try:
        font = ImageFont.truetype("arial.ttf", 16)
    except OSError:
        font = ImageFont.load_default()
    for f in files:
        im = Image.open(f).convert("RGB")
        w = 300 if im.width < im.height else 480
        im = im.resize((w, round(im.height * w / im.width)))
        d = ImageDraw.Draw(im)
        n = int(re.sub(r"\D", "", Path(f).stem) or 0)
        label = f"{n}  {names.get(n, '')}"[:46]
        d.rectangle((0, 0, min(w, 8 + 8 * len(label)), 22), fill=(0, 0, 0))
        d.text((5, 2), label, fill=(255, 230, 0), font=font)
        ims.append(im)
    if not ims:
        print("no images for the sheet")
        return
    w, h = ims[0].size
    rows = (len(ims) + cols - 1) // cols
    S = Image.new("RGB", (cols * (w + 4), rows * (h + 4)), (20, 20, 24))
    for i, im in enumerate(ims):
        S.paste(im, ((i % cols) * (w + 4), (i // cols) * (h + 4)))
    S.save(out, quality=88)


def cmd_render(argv):
    project, cfg = load(argv[0])
    a = aspects_of(cfg, arg(argv, "--aspect"))[0]
    info = shots_info(project, a)
    preview = "--preview" in argv
    frames = Path(info["frames"]) if not preview else Path(info["frames"]).parent / "preview"
    frames.mkdir(parents=True, exist_ok=True)
    ext = "jpg" if preview else "png"
    lo, hi = 1, info["end"]
    if arg(argv, "--range"):
        lo, hi = (int(v) for v in arg(argv, "--range").split("-"))
    chunk = int(arg(argv, "--chunk", 60))
    per = float(arg(argv, "--frame-timeout", 30))
    spans = []                      # contiguous (scene, a, b)
    for s in info["shots"]:
        a0, b0 = max(lo, s["f0"]), min(hi, s["f1"])
        if a0 > b0:
            continue
        if spans and spans[-1][0] == s["scene"] and spans[-1][2] == a0 - 1:
            spans[-1][2] = b0
        else:
            spans.append([s["scene"], a0, b0])
    logs = frames / "logs"
    logs.mkdir(exist_ok=True)
    have = lambda f: (frames / f"f{f:04d}.{ext}").exists() and (frames / f"f{f:04d}.{ext}").stat().st_size > 0
    for p in range(1, 4):
        for scene, a0, b0 in spans:
            for s0 in range(a0, b0 + 1, chunk):
                e0 = min(b0, s0 + chunk - 1)
                need = [f for f in range(s0, e0 + 1) if not have(f)]
                if not need:
                    continue
                for f in need:
                    q = frames / f"f{f:04d}.{ext}"
                    if q.exists():
                        q.unlink()
                print(f"[{time.strftime('%H:%M:%S')}] {scene} {s0}-{e0} pass {p}", flush=True)
                args = [info["blend"], "-S", scene, "--python-expr", GPU_EXPR]
                if preview:
                    args += ["--python-expr", PREVIEW_EXPR]
                args += ["-o", str(frames / "f####"), "-F", "JPEG" if preview else "PNG", "-s", str(s0), "-e", str(e0), "-a"]
                code, _, dt = run_blender(args, timeout=(e0 - s0 + 1) * per + 120, log=logs / f"{s0}.txt")
                print(f"    exit {code} in {dt:.0f} s", flush=True)
    missing = [f for f in range(lo, hi + 1) if not have(f)]
    print(f"done {lo}-{hi} -> {frames}  missing={len(missing)} {missing[:10]}")
    return 0 if not missing else 2


# ---------------------------------------------------------------- captions (ASS: libass shapes Arabic, any aspect)
AR = re.compile(r"[\u0600-\u06FF\u0750-\u077F\uFB50-\uFDFF\uFE70-\uFEFF]")


def ass_color(hexs, alpha=0):
    h = hexs.lstrip("#")
    return f"&H{alpha:02X}{h[4:6]}{h[2:4]}{h[0:2]}".upper()


def ass_time(t):
    t = max(0, t)
    h, m, s = int(t // 3600), int(t % 3600 // 60), t % 60
    return f"{h}:{m:02d}:{s:05.2f}"


def write_ass(caps, aspect, path, offset=0.0, span=None):
    W, H = resolution(aspect)
    k = min(W, H) / 1080
    portrait, square = W < H * .95, abs(W - H) < H * .05
    y_line = H * (.69 if portrait else .80 if square else .86)
    y_title = H * (.22 if portrait else .30 if square else .30)
    head = f"""[Script Info]
ScriptType: v4.00+
PlayResX: {W}
PlayResY: {H}
WrapStyle: 0
ScaledBorderAndShadow: yes

[V4+ Styles]
Format: Name, Fontname, Fontsize, PrimaryColour, SecondaryColour, OutlineColour, BackColour, Bold, Italic, Underline, StrikeOut, ScaleX, ScaleY, Spacing, Angle, BorderStyle, Outline, Shadow, Alignment, MarginL, MarginR, MarginV, Encoding
Style: line,Georgia,{round(60 * k)},{ass_color('f6ecd6')},&H000000FF,&H8C000000,&H96000000,0,1,0,0,100,100,0,0,1,{2.2 * k:.1f},{2 * k:.1f},2,{round(W * .08)},{round(W * .08)},{round(H - y_line)},1
Style: title,Bahnschrift,{round(84 * k)},{ass_color('f6ecd6')},&H000000FF,&H82000000,&H96000000,-1,0,0,0,100,100,{round(14 * k)},0,1,{2.6 * k:.1f},{2 * k:.1f},5,40,40,40,1
Style: sub,Bahnschrift,{round(30 * k)},{ass_color('ffa852')},&H000000FF,&H82000000,&H96000000,0,0,0,0,100,100,{round(10 * k)},0,1,{1.6 * k:.1f},{1.2 * k:.1f},5,40,40,40,1
Style: label,Bahnschrift,{round(34 * k)},{ass_color('f6ecd6')},&H000000FF,&H8C000000,&H96000000,-1,0,0,0,100,100,{round(4 * k)},0,1,{2 * k:.1f},{1.5 * k:.1f},7,{round(W * .06)},40,{round(H * .07)},1
Style: arabic,Arial,{round(70 * k)},{ass_color("ffffff")},&H000000FF,&H8C000000,&H96000000,-1,0,0,0,100,100,0,0,1,{3 * k:.1f},{2 * k:.1f},2,{round(W * .07)},{round(W * .07)},{round(H - y_line)},1

[Events]
Format: Layer, Start, End, Style, Name, MarginL, MarginR, MarginV, Effect, Text
"""
    ev = []
    for c in caps:
        t0, t1 = c["t0"] - offset, c["t1"] - offset
        if span and (t1 <= 0 or t0 >= span):
            continue
        fade = c.get("fade", .5)
        fd = f"\\fad({int(fade * 1000)},{int(fade * 1000)})"
        blur = f"\\blur{c.get('blur', 6)}"
        text = c["text"].replace("\n", "\\N")
        kind = c.get("kind", "line")
        arabic = bool(AR.search(text))
        if kind in ("title", "end"):
            y = y_title if kind == "title" else H * .45
            ev.append(f"Dialogue: 1,{ass_time(t0)},{ass_time(t1)},{'arabic' if arabic else 'title'},,0,0,0,,"
                      f"{{\\an5\\pos({W / 2:.0f},{y:.0f}){fd}{blur}}}{text}")
            if c.get("sub"):
                ev.append(f"Dialogue: 1,{ass_time(t0)},{ass_time(t1)},sub,,0,0,0,,"
                          f"{{\\an5\\pos({W / 2:.0f},{y - 78 * k:.0f}){fd}{blur}}}{c['sub']}")
            if c.get("accent", "d8322a"):
                s = 16 * k
                ev.append(f"Dialogue: 1,{ass_time(t0)},{ass_time(t1)},title,,0,0,0,,{{\\an7\\pos({W / 2 - s / 2:.0f},{y + 70 * k:.0f})"
                          f"\\1c{ass_color(c.get('accent', 'd8322a'))}\\bord0\\shad0{fd}\\p1}}m 0 0 l {s:.0f} 0 {s:.0f} {s:.0f} 0 {s:.0f}{{\\p0}}")
        elif kind == "label":
            ev.append(f"Dialogue: 0,{ass_time(t0)},{ass_time(t1)},label,,0,0,0,,{{{fd}{blur}}}{text}")
        else:
            ev.append(f"Dialogue: 0,{ass_time(t0)},{ass_time(t1)},{'arabic' if arabic else 'line'},,0,0,0,,{{{fd}{blur}}}{text}")
    Path(path).write_text(head + "\n".join(ev) + "\n", encoding="utf-8-sig")
    return path


def cmd_captions(argv):
    project, cfg = load(argv[0])
    for a in aspects_of(cfg, arg(argv, "--aspect") or "all"):
        caps = json.loads((project / "out" / "captions.json").read_text(encoding="utf-8"))
        p = write_ass(caps, a, project / "out" / f"captions_{atag(a)}.ass")
        print("ASS", p, len(caps), "captions")


# ---------------------------------------------------------------- assemble
def loudness(path):
    p = subprocess.run(["ffmpeg", "-hide_banner", "-nostats", "-i", str(path), "-af", "ebur128=peak=true", "-f", "null", "-"],
                       capture_output=True, text=True, encoding="utf-8", errors="replace")
    txt = p.stderr[p.stderr.rfind("Summary:"):]
    i = re.search(r"I:\s+(-?[\d.]+) LUFS", txt)
    tp = re.search(r"Peak:\s+(-?[\d.]+) dBFS", txt)
    return (float(i.group(1)) if i else None), (float(tp.group(1)) if tp else None)


def cmd_assemble(argv):
    project, cfg = load(argv[0])
    a = aspects_of(cfg, arg(argv, "--aspect"))[0]
    info = shots_info(project, a)
    fps = info["fps"]
    preview = "--preview" in argv
    frames = Path(info["frames"]) if not preview else Path(info["frames"]).parent / "preview"
    ext = "jpg" if preview else "png"
    first, last = 1, info["end"]
    parts = cfg.get("parts") or []
    if arg(argv, "--part"):
        first, last = parts[int(arg(argv, "--part")) - 1]
    if arg(argv, "--range"):
        first, last = (int(v) for v in arg(argv, "--range").split("-"))
    t0, dur = (first - 1) / fps, (last - first + 1) / fps
    audio = arg(argv, "--audio")
    if not audio:
        for rel in (cfg.get("soundtrack"), cfg.get("vo", {}).get("file")):
            if rel and (project / rel).exists():
                audio = str(project / rel)
                break
    outdir = project / "out"
    name = arg(argv, "--out")
    if not name:
        suffix = f" - Part {arg(argv, '--part')}" if arg(argv, "--part") else (f" {first}-{last}" if arg(argv, "--range") else "")
        name = str(outdir / "film" / f"{info['title']}{suffix} {a.replace(':', 'x')}{' preview' if preview else ''}.mp4")
    Path(name).parent.mkdir(parents=True, exist_ok=True)
    vf = []
    if "--no-captions" not in argv and (outdir / "captions.json").exists():
        caps = json.loads((outdir / "captions.json").read_text(encoding="utf-8"))
        if caps:
            ass = outdir / f"_captions_{atag(a)}_{first}.ass"
            write_ass(caps, a, ass, offset=t0, span=dur)
            fdir = outdir / "fonts"
            fdir.mkdir(exist_ok=True)
            for f in FONTS.glob("*.ttf"):
                shutil.copy2(f, fdir / f.name)
            vf.append(f"subtitles={ass.name}:fontsdir=fonts")
    if preview:
        W, H = info["resolution"]
        vf.insert(0, f"scale={W}:{H}:flags=lanczos")
    if arg(argv, "--fade-in"):
        vf.append(f"fade=t=in:st=0:d={arg(argv, '--fade-in')}")
    if arg(argv, "--fade-out"):
        d = float(arg(argv, "--fade-out"))
        vf.append(f"fade=t=out:st={dur - d:.3f}:d={d}")
    vf.append("format=yuv420p")
    af = f"apad=whole_dur={dur:.4f}"
    if audio and arg(argv, "--lufs"):          # two-pass linear loudnorm of this segment (-14 / -1.5 for reels)
        I, TP = float(arg(argv, "--lufs")), float(arg(argv, "--tp", -1.8))   # -1.8 pre-AAC lands <= -1.5 after
        m = subprocess.run(["ffmpeg", "-hide_banner", "-ss", f"{t0:.4f}", "-t", f"{dur:.4f}", "-i", str(audio), "-af",
                            f"loudnorm=I={I}:TP={TP}:LRA=20:print_format=json", "-f", "null", "-"],
                           capture_output=True, text=True, encoding="utf-8", errors="replace").stderr
        j = json.loads(m[m.rfind("{"):m.rfind("}") + 1])
        af = (f"loudnorm=I={I}:TP={TP}:LRA=20:measured_I={j['input_i']}:measured_TP={j['input_tp']}:"
              f"measured_LRA={j['input_lra']}:measured_thresh={j['input_thresh']}:offset={j['target_offset']}:linear=true,"
              f"aresample=48000,{af}")
    cmd = ["ffmpeg", "-v", "error", "-y", "-framerate", str(fps), "-start_number", str(first),
           "-i", str(frames / f"f%04d.{ext}")]
    if audio:
        cmd += ["-ss", f"{t0:.4f}", "-t", f"{dur:.4f}", "-i", str(audio)]
    else:
        cmd += ["-f", "lavfi", "-t", f"{dur:.4f}", "-i", "anullsrc=r=48000:cl=stereo"]
    cmd += ["-vf", ",".join(vf), "-map", "0:v", "-map", "1:a", "-frames:v", str(last - first + 1),
            "-c:v", "libx264", "-preset", "slow", "-crf", "16", "-profile:v", "high", "-pix_fmt", "yuv420p",
            "-c:a", "aac", "-b:a", "256k", "-ar", "48000", "-af", af,
            "-movflags", "+faststart", "-fflags", "+bitexact", "-map_metadata", "-1", "-shortest", str(Path(name).resolve())]
    subprocess.run(cmd, check=True, cwd=outdir)
    lu, tp = loudness(name)
    print(f"WROTE {name}\n  {last - first + 1} frames, {dur:.2f} s, audio: {audio or 'silence'}; {lu} LUFS, true peak {tp} dBTP")


# ---------------------------------------------------------------- lineup, vo, loudness
def cmd_lineup(argv):
    names = arg(argv, "--names", "all")
    project = Path(argv[0]).resolve() if argv and not argv[0].startswith("--") else None
    tmp = None
    if project is None:
        tmp = Path(os.environ.get("TEMP", "/tmp")) / "copperwild-lineup"
        tmp.mkdir(exist_ok=True)
        (tmp / "film.json").write_text(json.dumps({"slug": "lineup", "render_dir": str(tmp / "render"), "samples": 24}))
        project = tmp
    code, text, dt = run_blender(["--python-exit-code", "1", "-P", str(ENGINE), "--", str(project), "--lineup", names])
    print("\n".join(l for l in text.splitlines() if l.startswith(("LINEUP", "Traceback", "  File")) or "Error" in l))
    if code:
        print(text[-3000:])


def cmd_vo(argv):
    """Voice-over line timings for narrated films: whisper words (or --words) aligned to script.txt."""
    project, cfg = load(argv[0])
    vo = cfg.get("vo", {})
    wav = project / vo.get("file", "audio/vo.wav")
    out = project / "out"
    out.mkdir(exist_ok=True)
    words_file = arg(argv, "--words")
    if not words_file:
        cli = os.environ.get("WHISPER_CLI") or next(iter(glob.glob(str(project.parent / "tools/whisper-cpp/Release/whisper-cli*"))), None)
        model = os.environ.get("WHISPER_MODEL") or next(iter(glob.glob(str(project.parent / "tools/whisper-cpp/models/ggml-large-v3*.bin"))), None)
        if not (cli and model):
            sys.exit("set WHISPER_CLI and WHISPER_MODEL (whisper.cpp), or pass --words words.json [{word,start,end}]")
        w16 = out / "_vo16k.wav"
        subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", str(wav), "-ac", "1", "-ar", "16000", str(w16)], check=True)
        subprocess.run([cli, "-m", model, "-l", arg(argv, "--lang", "ar"), "-f", str(w16), "-ml", "1", "-sow", "-oj",
                        "-of", str(out / "vo_whisper")], check=True, capture_output=True)
        j = json.loads((out / "vo_whisper.json").read_text(encoding="utf-8"))
        words = [{"word": s["text"].strip(), "start": s["offsets"]["from"] / 1000, "end": s["offsets"]["to"] / 1000}
                 for s in j["transcription"] if s["text"].strip()]
    else:
        words = json.loads(Path(words_file).read_text(encoding="utf-8"))
    (out / "vo_words.json").write_text(json.dumps(words, indent=0, ensure_ascii=False), encoding="utf-8")
    script = [l.strip() for l in (project / vo.get("script", "script.txt")).read_text(encoding="utf-8").splitlines()
              if l.strip() and not l.strip().startswith(("(", "#"))]
    counts = [len(l.split()) for l in script]
    total = sum(counts) or 1
    scale = len(words) / total             # whisper may split/merge words: spread the difference evenly
    lines, k, acc = [], 0, 0.0
    for i, (text, n) in enumerate(zip(script, counts)):
        acc += n * scale
        k1 = min(len(words), max(k + 1, round(acc)))
        seg = words[k:k1] or words[-1:]
        lines.append({"i": i, "text": text, "t0": round(seg[0]["start"], 3), "t1": round(seg[-1]["end"], 3)})
        k = k1
    (out / "vo_lines.json").write_text(json.dumps(lines, indent=1, ensure_ascii=False), encoding="utf-8")
    for ln in lines:
        print(f"{ln['i']:3d} {ln['t0']:7.2f}-{ln['t1']:7.2f}  {ln['text'][:70]}")
    print("WROTE", out / "vo_lines.json")


def main():
    if len(sys.argv) < 2 or sys.argv[1] in ("-h", "--help"):
        print(__doc__)
        return
    c, argv = sys.argv[1], sys.argv[2:]
    if c == "sheet":
        sheet(argv[0], int(argv[1]), argv[2:])
        return
    if c == "loudness":
        print("LUFS, true peak dBTP:", loudness(argv[0]))
        return
    fn = {"new": cmd_new, "build": cmd_build, "stills": cmd_stills, "render": cmd_render, "captions": cmd_captions,
          "assemble": cmd_assemble, "lineup": cmd_lineup, "vo": cmd_vo}[c]
    r = fn(argv)
    if isinstance(r, int):
        sys.exit(r)


if __name__ == "__main__":
    main()
