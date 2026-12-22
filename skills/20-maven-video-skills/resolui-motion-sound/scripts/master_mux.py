#!/usr/bin/env python3
"""Master a raw render to a target loudness (gain + true-peak-safe limiter), then optionally mux onto the video.
   python scripts/master_mux.py --raw /tmp/raw.wav --video in.mp4 --out-wav out.wav --out-video out.mp4 --lufs -16.5"""
import argparse, re, subprocess, sys


def run(cmd):
    return subprocess.run(cmd, capture_output=True, text=True)


def measure(path):
    r = run(["ffmpeg", "-hide_banner", "-nostats", "-i", path, "-af", "ebur128=peak=true", "-f", "null", "-"])
    tail = r.stderr.split("Summary:")[-1]
    I = float(re.search(r"I:\s+(-?[\d.]+) LUFS", tail).group(1))
    LRA = float(re.search(r"LRA:\s+([\d.]+) LU", tail).group(1))
    TP = float(re.search(r"Peak:\s+(-?[\d.]+) dBFS", tail).group(1))
    return I, LRA, TP


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--raw", required=True)
    ap.add_argument("--out-wav", required=True)
    ap.add_argument("--video"); ap.add_argument("--out-video")
    ap.add_argument("--lufs", type=float, default=-16.5)
    ap.add_argument("--limit", type=float, default=0.84, help="linear ceiling (0.84 = -1.5 dBFS)")
    a = ap.parse_args()
    I, _, _ = measure(a.raw)
    gain = round(a.lufs - I, 2)
    r = run(["ffmpeg", "-hide_banner", "-v", "error", "-y", "-i", a.raw, "-af",
             f"volume={gain}dB,alimiter=limit={a.limit}:attack=4:release=80:level=disabled",
             "-c:a", "pcm_s24le", "-ar", "48000", a.out_wav])
    if r.returncode: sys.exit(r.stderr)
    I2, LRA, TP = measure(a.out_wav)
    print(f"raw {I:.1f} LUFS -> gain {gain:+.2f} dB -> final {I2:.1f} LUFS, LRA {LRA:.1f} LU, peak {TP:.1f} dBFS")
    if a.video and a.out_video:
        r = run(["ffmpeg", "-hide_banner", "-v", "error", "-y", "-i", a.video, "-i", a.out_wav, "-map", "0:v", "-map", "1:a",
                 "-c:v", "copy", "-c:a", "aac", "-b:a", "256k", "-ar", "48000", "-shortest", "-movflags", "+faststart", a.out_video])
        if r.returncode: sys.exit(r.stderr)
        print("muxed ->", a.out_video, "(video stream copied, original audio replaced)")


if __name__ == "__main__":
    main()
