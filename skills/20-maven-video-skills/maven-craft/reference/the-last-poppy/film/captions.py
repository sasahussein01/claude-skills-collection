"""Caption cards for The Last Poppy (transparent 1080x1920 PNGs) + the ffmpeg overlay graph.

Usage: py -3.12 captions.py <outdir>
"""
import json
import sys
from pathlib import Path

from PIL import Image, ImageDraw, ImageFilter, ImageFont

W, H = 1920, 1080
SERIF_I = r"C:\Windows\Fonts\georgiai.ttf"
SANS = r"C:\Windows\Fonts\bahnschrift.ttf"
CREAM = (246, 236, 214, 255)
POPPY = (216, 50, 42, 255)

# (start s, end s, kind, text)
CAPTIONS = [
    (1.2, 4.6, "title", "THE LAST POPPY"),
    (10.6, 14.2, "line", "Every evening, a poppy."),
    (41.6, 45.0, "line", "He only saw iron."),
    (115.0, 118.4, "line", "He already had plenty."),
    (144.2, 148.0, "line", "She is still waiting."),
    (148.4, 150.0, "end", "THE LAST POPPY"),
]


def shadowed(img, draw_fn, blur=10, alpha=150):
    sh = Image.new("RGBA", img.size, (0, 0, 0, 0))
    draw_fn(ImageDraw.Draw(sh), (0, 0, 0, alpha), (0, 4))
    sh = sh.filter(ImageFilter.GaussianBlur(blur))
    img.alpha_composite(sh)
    draw_fn(ImageDraw.Draw(img), None, (0, 0))


def tracked(draw, xy, text, font, fill, track):
    x, y = xy
    for ch in text:
        draw.text((x, y), ch, font=font, fill=fill)
        x += draw.textlength(ch, font=font) + track


def tracked_width(draw, text, font, track):
    return sum(draw.textlength(ch, font=font) for ch in text) + track * (len(text) - 1)


def card(kind, text):
    img = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    if kind in ("title", "end"):
        f = ImageFont.truetype(SANS, 84)
        f.set_variation_by_name("SemiBold") if hasattr(f, "set_variation_by_name") else None
        small = ImageFont.truetype(SANS, 30)
        d0 = ImageDraw.Draw(img)
        track = 14
        tw = tracked_width(d0, text, f, track)
        y = 360 if kind == "title" else 430

        def draw(d, col, off):
            ox, oy = off
            tracked(d, ((W - tw) / 2 + ox, y + oy), text, f, col or CREAM, track)
            sq = 16
            gx = (W - sq) / 2 + ox
            d.rectangle((gx, y + 128 + oy, gx + sq, y + 128 + sq + oy), fill=col or POPPY)
        shadowed(img, draw, blur=14, alpha=170)
    else:
        f = ImageFont.truetype(SERIF_I, 60)
        d0 = ImageDraw.Draw(img)
        tw = d0.textlength(text, font=f)
        y = 900

        def draw(d, col, off):
            d.text(((W - tw) / 2 + off[0], y + off[1]), text, font=f, fill=col or CREAM)
        shadowed(img, draw, blur=12, alpha=190)
    return img


def main(out):
    out = Path(out)
    out.mkdir(parents=True, exist_ok=True)
    meta = []
    for i, (a, b, kind, text) in enumerate(CAPTIONS):
        p = out / f"cap{i:02d}.png"
        card(kind, text).save(p)
        meta.append({"file": str(p), "start": a, "end": b, "kind": kind, "text": text})
    (out / "captions.json").write_text(json.dumps(meta, indent=1))
    print(len(meta), "cards")


def overlay_graph(meta, t0=0.0, t1=1e9, fade=0.5):
    """ffmpeg filter graph pieces overlaying the cards that fall inside [t0, t1) (times relative to t0)."""
    inputs, chain = [], []
    last = "[0:v]"
    n = 1
    for m in meta:
        if m["end"] <= t0 or m["start"] >= t1:
            continue
        a, b = m["start"] - t0, m["end"] - t0
        inputs += ["-loop", "1", "-t", f"{t1 - t0:.3f}", "-i", m["file"]]
        lab = f"c{n}"
        chain.append(f"[{n}:v]format=rgba,fade=t=in:st={max(0, a):.3f}:d={fade}:alpha=1,"
                     f"fade=t=out:st={b - fade:.3f}:d={fade}:alpha=1[{lab}]")
        out = f"[v{n}]"
        chain.append(f"{last}[{lab}]overlay=0:0:enable='between(t,{max(0, a):.3f},{b:.3f})'{out}")
        last = out
        n += 1
    return inputs, chain, last


if __name__ == "__main__":
    main(sys.argv[1])
