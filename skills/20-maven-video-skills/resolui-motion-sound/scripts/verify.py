#!/usr/bin/env python3
"""Objective QA of a finished mix. Prints loudness/peak/band balance, checks that audio transients line up with
motion peaks, draws a spectrogram.   python scripts/verify.py final.wav --analysis work/analysis/analysis.json --png qa.png"""
import argparse, json, re, subprocess
import numpy as np
import scipy.signal as sg


def load(path):
    raw = subprocess.run(["ffmpeg", "-v", "error", "-i", path, "-f", "f32le", "-ac", "2", "-ar", "48000", "-"], capture_output=True).stdout
    return np.frombuffer(raw, np.float32).reshape(-1, 2), 48000


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("audio"); ap.add_argument("--analysis"); ap.add_argument("--png")
    ap.add_argument("--target-lufs", type=float, default=-16.5)
    a = ap.parse_args()
    x, sr = load(a.audio); m = x.mean(axis=1)
    r = subprocess.run(["ffmpeg", "-hide_banner", "-nostats", "-i", a.audio, "-af", "ebur128=peak=true", "-f", "null", "-"], capture_output=True, text=True)
    t = r.stderr.split("Summary:")[-1]
    I = float(re.search(r"I:\s+(-?[\d.]+) LUFS", t).group(1)); TP = float(re.search(r"Peak:\s+(-?[\d.]+) dBFS", t).group(1))
    LRA = float(re.search(r"LRA:\s+([\d.]+) LU", t).group(1))
    f, P = sg.welch(m, sr, nperseg=8192); tot = P.sum()
    bands = {k: round(10 * np.log10(P[(f >= lo) & (f < hi)].sum() / tot + 1e-12), 1) for k, (lo, hi) in
             {"80-300": (80, 300), "300-1k": (300, 1000), "1k-4k": (1000, 4000), "4k-12k": (4000, 12000)}.items()}
    print(f"duration {len(m)/sr:.2f}s | integrated {I:.1f} LUFS (target {a.target_lufs}) | LRA {LRA:.1f} LU | true-peak {TP:.1f} dBFS")
    print("band balance (dB rel. total):", bands)
    sub = 10 * np.log10(P[f < 80].sum() / tot + 1e-12)
    flags = []
    if abs(I - a.target_lufs) > 1.0: flags.append("loudness off target")
    if TP > -1.0: flags.append("peak too hot (> -1 dBFS)")
    if sub > -14: flags.append("too much energy < 80 Hz (phone speakers cannot play it)")
    if bands["4k-12k"] > -12: flags.append("very bright - may feel harsh, not 'soft'")
    if LRA > 9: flags.append("dynamic range large - some moments may jump out")
    # transient alignment
    if a.analysis:
        peaks = json.load(open(a.analysis))["motion_peaks"]
        env = np.abs(sg.hilbert(m)); env = sg.sosfiltfilt(sg.butter(2, 300, 'low', fs=sr, output='sos'), env)
        print("\nmotion peak -> strongest audio envelope within [-80ms, +120ms]  (offset in ms; +ve = audio after picture)")
        late = 0
        for p in peaks:
            if p["energy"] < 3: continue
            s = int((p["t"] - .08) * sr); w = env[max(0, s):s + int(.2 * sr)]
            if not len(w): continue
            off = (np.argmax(w) / sr - .08) * 1000
            if off > 70: late += 1
            print(f"  {p['t']:6.2f}s  energy {p['energy']:6.1f}   audio {off:+5.0f} ms")
        if late > len(peaks) / 2: flags.append("most hits land >70ms late - recheck event times")
    print("\nFLAGS:", flags if flags else "none - looks healthy")
    if a.png:
        import matplotlib; matplotlib.use("Agg"); import matplotlib.pyplot as plt
        ff, tt, S = sg.spectrogram(m, sr, nperseg=2048, noverlap=1536)
        fig, ax = plt.subplots(2, 1, figsize=(14, 7), gridspec_kw={"height_ratios": [1, 2]})
        ax[0].plot(np.arange(len(m)) / sr, m, lw=.3); ax[0].set_xlim(0, len(m) / sr)
        ax[1].pcolormesh(tt, ff, 10 * np.log10(S + 1e-12), vmin=-120, vmax=-45, shading="auto"); ax[1].set_ylim(0, 12000)
        plt.tight_layout(); plt.savefig(a.png, dpi=70); print("spectrogram ->", a.png)


if __name__ == "__main__":
    main()
