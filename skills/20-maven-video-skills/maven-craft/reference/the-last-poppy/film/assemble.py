"""Put picture + captions + soundtrack together.

py -3.12 assemble.py part <n>      -> ../out/parts/The Last Poppy - Part <n>.mp4
py -3.12 assemble.py film          -> ../out/The Last Poppy.mp4
"""
import json
import subprocess
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from captions import overlay_graph  # noqa: E402

R = Path(__import__("os").environ.get("LAST_POPPY_RENDER", str(Path(__file__).resolve().parents[1] / "render")))
OUT = Path(__file__).resolve().parents[1] / "out"
SOUND = OUT / "audio" / "soundtrack.wav"
FPS = 24
PARTS = {1: (1, 720), 2: (721, 1440), 3: (1441, 2640), 4: (2641, 3601)}


def build(first, last, out, fade_in=False, fade_out=False):
    t0 = (first - 1) / FPS
    dur = (last - first + 1) / FPS
    meta = json.loads((R / "captions" / "captions.json").read_text())
    inputs, chain, last_lab = overlay_graph(meta, t0, t0 + dur)
    vf = []
    if fade_in:
        vf.append("fade=t=in:st=0:d=0.8")
    if fade_out:
        vf.append(f"fade=t=out:st={dur - 1.6:.3f}:d=1.6")
    post = ",".join(vf + ["format=yuv420p"])
    graph = ";".join(chain + [f"{last_lab}{post}[vout]"]) if chain else f"[0:v]{post}[vout]"
    n_in = 1 + len(inputs) // 6
    cmd = ["ffmpeg", "-v", "error", "-y", "-framerate", str(FPS), "-start_number", str(first),
           "-i", str(R / "frames" / "f%04d.png"), *inputs,
           "-ss", f"{t0:.4f}", "-t", f"{dur:.4f}", "-i", str(SOUND),
           "-filter_complex", graph, "-map", "[vout]", "-map", f"{n_in}:a",
           "-frames:v", str(last - first + 1),
           "-c:v", "libx264", "-preset", "slow", "-crf", "16", "-profile:v", "high", "-pix_fmt", "yuv420p",
           "-c:a", "aac", "-b:a", "256k", "-ar", "48000",
           "-movflags", "+faststart", "-fflags", "+bitexact", "-shortest", str(out)]
    out.parent.mkdir(parents=True, exist_ok=True)
    subprocess.run(cmd, check=True)
    print("wrote", out)


if __name__ == "__main__":
    if sys.argv[1] == "part":
        n = int(sys.argv[2])
        a, b = PARTS[n]
        build(a, b, OUT / "parts" / f"The Last Poppy - Part {n}.mp4", fade_in=(n == 1), fade_out=(n == 4))
    else:
        build(1, 3601, OUT / "The Last Poppy.mp4", fade_in=True, fade_out=True)
