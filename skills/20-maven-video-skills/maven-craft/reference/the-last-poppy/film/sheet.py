"""sheet.py out.jpg cols files... : labelled contact sheet (frame numbers)."""
import sys, re
from PIL import Image, ImageDraw, ImageFont
out, cols, files = sys.argv[1], int(sys.argv[2]), sys.argv[3:]
w = 480
ims = []
for f in files:
    im = Image.open(f).convert("RGB")
    im = im.resize((w, round(im.height * w / im.width)))
    d = ImageDraw.Draw(im)
    n = re.sub(r"\D", "", f.split("/")[-1].split("\\")[-1]).lstrip("0")
    d.rectangle((0, 0, 60, 24), fill=(0, 0, 0))
    d.text((5, 3), n, fill=(255, 230, 0), font=ImageFont.truetype(r"C:\Windows\Fonts\arial.ttf", 18))
    ims.append(im)
h = ims[0].height
rows = (len(ims) + cols - 1) // cols
S = Image.new("RGB", (cols * (w + 4), rows * (h + 4)))
for i, im in enumerate(ims):
    S.paste(im, ((i % cols) * (w + 4), (i // cols) * (h + 4)))
S.save(out, quality=88)
