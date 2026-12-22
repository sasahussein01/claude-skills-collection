#!/usr/bin/env python3
"""Turn analysis.json motion peaks into a FIRST-DRAFT event sheet. A human/AI must then refine it by looking at the
frames (what actually happens at each peak) - the draft only guarantees correct timing, not meaning.
   python scripts/draft_events.py work/analysis/analysis.json --palette soft_gear --out work/events.json"""
import argparse, json

SCALE = ["D5", "E5", "F#5", "A5", "B5", "D6"]


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("analysis"); ap.add_argument("--out", default="events.json"); ap.add_argument("--palette", default="soft_gear")
    ap.add_argument("--big", type=float, default=25.0); ap.add_argument("--mid", type=float, default=5.0)
    a = ap.parse_args()
    an = json.load(open(a.analysis)); dur = an["duration_s"]
    ev = [{"t": 0.0, "fx": "whoosh", "db": -34, "dur": 0.5, "f0": 600, "f1": 2200, "peak": 0.6, "_c": "breath-in"},
          {"t": 0.10, "fx": "bell", "db": -23, "note": "D4", "dur": 2.4, "rv": 0.55, "_c": "opening tone"}]
    k = 0
    for p in an["motion_peaks"]:
        t, e = p["t"], p["energy"]; note = SCALE[k % len(SCALE)]; k += 1
        if e >= a.big:      # scene change / big transition
            ev += [{"t": max(0, t - .45), "fx": "whoosh", "db": -18, "dur": .5, "f0": 400, "f1": 3800, "peak": .8, "pan": [-.15, .15], "rv": .25, "_c": f"transition into {t}s (energy {e})"},
                   {"t": t, "fx": "thump", "db": -21}, {"t": t, "fx": "detent", "db": -20, "note": "D5", "vel": .8, "rs": .2},
                   {"t": t + .01, "fx": "chord", "db": -24, "notes": ["A5", "E6"], "dur": 2.2, "rv": .65},
                   {"t": t, "fx": "tock", "db": -26, "layer": "depth", "note": "D3", "rs": .15}]
        elif e >= a.mid:    # element pops / UI event
            ev += [{"t": t, "fx": "pop", "db": -21, "note": note, "rs": .25, "_c": f"pop @ {t}s (energy {e})"},
                   {"t": t, "fx": "detent", "db": -23, "note": note, "vel": .7, "rs": .2},
                   {"t": t, "fx": "tock", "db": -28, "layer": "depth", "note": "A3", "rs": .15}]
        else:               # small settle / text change
            ev += [{"t": t, "fx": "detent", "db": -27, "note": note, "vel": .5, "rs": .2, "_c": f"tick @ {t}s (energy {e})"}]
    ev.sort(key=lambda x: x["t"])
    proj = {"meta": {"name": "draft", "duration": dur, "fps": an["fps"], "palette": a.palette, "seed": 2026,
                     "notes": "AUTO-DRAFT: refine every event after viewing frames (see SKILL.md step 5)."},
            "pad": {"chords": {"A": {"notes": ["D3", "A3", "E4", "F#4"], "gate": [[0, 1], [dur + 10, 1]]}},
                    "level": [[0, 0], [1.2, .45], [dur * .5, .6], [dur - 2.6, .9], [dur, .15], [dur + 10, 0]]},
            "events": ev}
    json.dump(proj, open(a.out, "w"), indent=1)
    print(f"draft with {len(ev)} events -> {a.out}")


if __name__ == "__main__":
    main()
