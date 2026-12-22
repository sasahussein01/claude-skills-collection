#!/usr/bin/env python3
"""Understand a silent (or any) video: metadata, per-frame motion energy, motion peaks, contact sheets,
and optional time-stamped montages for frame-accurate checking.
   python scripts/analyze_video.py video.mp4 --out work/analysis
   python scripts/analyze_video.py video.mp4 --out work/analysis --at 2.4,2.5,2.6,2.7   # zoom montage"""
import argparse, json, os, subprocess
import numpy as np
from scipy.signal import find_peaks


def sh(cmd):
    return subprocess.run(cmd, capture_output=True)


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("video"); ap.add_argument("--out", default="analysis")
    ap.add_argument("--sheet-fps", type=float, default=2.0, help="frames per second for contact sheets")
    ap.add_argument("--at", default="", help="comma list of times (s) -> labelled montage zoom.png")
    ap.add_argument("--prominence", type=float, default=0.7)
    a = ap.parse_args()
    os.makedirs(a.out, exist_ok=True)
    pr = sh(["ffprobe", "-v", "error", "-show_entries", "format=duration:stream=codec_type,codec_name,width,height,r_frame_rate",
             "-of", "json", a.video])
    info = json.loads(pr.stdout)
    vs = [s for s in info["streams"] if s["codec_type"] == "video"][0]
    has_audio = any(s["codec_type"] == "audio" for s in info["streams"])
    num, den = vs["r_frame_rate"].split("/"); fps = float(num) / float(den)
    dur = float(info["format"]["duration"])
    # motion energy
    w, h = 319, 180
    raw = sh(["ffmpeg", "-v", "error", "-i", a.video, "-vf", f"fps=30,scale={w}:{h},format=gray", "-f", "rawvideo", "-"]).stdout
    fr = np.frombuffer(raw, np.uint8).reshape(-1, h, w).astype(np.float32)
    d = np.abs(np.diff(fr, axis=0)).mean(axis=(1, 2))
    pk, _ = find_peaks(d, prominence=a.prominence, distance=4)
    peaks = [{"t": round((p + 1) / 30, 3), "energy": round(float(d[p]), 2)} for p in pk]
    # contact sheets (12 frames per sheet, 4x3)
    sheets = []
    per = 12; step = 1 / a.sheet_fps
    for i in range(int(np.ceil(dur / (per * step)))):
        s = i * per * step; out = os.path.join(a.out, f"sheet_{i+1}.png")
        sh(["ffmpeg", "-v", "error", "-y", "-ss", f"{s:.3f}", "-i", a.video, "-vf",
            f"fps={a.sheet_fps},scale=420:-1,drawtext=text='%{{pts\\:hms}}':x=6:y=6:fontsize=20:fontcolor=red:box=1:boxcolor=white,tile=4x3",
            "-frames:v", "1", out])
        sheets.append({"file": out, "start_s": round(s, 2), "covers_s": round(per * step, 2)})
    if a.at:
        tmp = []
        for k, t in enumerate(a.at.split(",")):
            p = os.path.join(a.out, f"_t{k:02d}.png")
            sh(["ffmpeg", "-v", "error", "-y", "-ss", t.strip(), "-i", a.video, "-frames:v", "1", "-vf",
                f"scale=380:-1,drawtext=text='{t.strip()}':x=6:y=6:fontsize=22:fontcolor=red:box=1:boxcolor=white", p])
            tmp.append(p)
        sh(["ffmpeg", "-v", "error", "-y", "-pattern_type", "glob", "-i", os.path.join(a.out, "_t*.png"),
            "-vf", "tile=4x3", "-frames:v", "1", os.path.join(a.out, "zoom.png")])
        for p in tmp: os.remove(p)
    res = {"video": a.video, "duration_s": dur, "fps": fps, "width": vs["width"], "height": vs["height"],
           "has_audio": has_audio, "motion_peaks": peaks, "sheets": sheets}
    json.dump(res, open(os.path.join(a.out, "analysis.json"), "w"), indent=1)
    np.save(os.path.join(a.out, "motion_energy.npy"), d)
    print(f"{dur:.2f}s @ {fps:g}fps {vs['width']}x{vs['height']} audio={'yes (will be replaced)' if has_audio else 'no'}; "
          f"{len(peaks)} motion peaks; {len(sheets)} contact sheets -> {a.out}")


if __name__ == "__main__":
    main()
