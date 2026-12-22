#!/usr/bin/env python3
"""Render an event sheet (project JSON) with a palette into a raw stereo WAV.
   python scripts/render.py --project ../examples/clyro/events.json --palette soft_gear --out /tmp/raw.wav"""
import argparse, json, os, sys
sys.path.insert(0, os.path.dirname(__file__))
from soundkit.render import load_palette, render_project, write_wav
import numpy as np

ap = argparse.ArgumentParser()
ap.add_argument("--project", required=True)
ap.add_argument("--palette", default=None, help="palette name (palettes/<name>.json) or a path")
ap.add_argument("--out", required=True)
ap.add_argument("--no-depth", action="store_true", help="drop the low 'depth' layer")
ap.add_argument("--depth-only", action="store_true", help="render only the depth layer (debug)")
a = ap.parse_args()
proj = json.load(open(a.project, encoding="utf-8"))
pal = load_palette(a.palette or proj["meta"].get("palette"), os.path.join(os.path.dirname(__file__), "..", "palettes"))
if a.depth_only:
    proj["events"] = [e for e in proj["events"] if e.get("layer") == "depth"]
mix = render_project(proj, pal, depth=False if a.no_depth else None)
write_wav(a.out, mix)
print(f"rendered {a.out}  palette={pal['name']}  peak={np.abs(mix).max():.3f}  rms_db={20*np.log10(np.sqrt((mix**2).mean())+1e-12):.1f}")
