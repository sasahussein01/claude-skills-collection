"""Delivery aspects and the lens conversion between them (pure Python: usable outside Blender)."""
import math

ASPECTS = {"9:16": (1080, 1920), "16:9": (1920, 1080), "4:5": (1080, 1350), "1:1": (1080, 1080),
           "4:3": (1440, 1080), "3:4": (1080, 1440), "2:3": (1080, 1620), "21:9": (2560, 1080),
           "2.39:1": (2560, 1072), "1.85:1": (1998, 1080), "4k": (3840, 2160), "4k-9:16": (2160, 3840)}


def resolution(aspect):
    """'9:16' -> (1080, 1920); also 'WIDTHxHEIGHT' or any 'a:b' (short side 1080)."""
    if aspect in ASPECTS:
        return ASPECTS[aspect]
    if "x" in aspect:
        w, h = aspect.lower().split("x")
        return int(w), int(h)
    a, b = (float(v) for v in aspect.split(":"))
    if a >= b:
        return int(round(1080 * a / b / 2) * 2), 1080
    return 1080, int(round(1080 * b / a / 2) * 2)


def ratio(aspect):
    w, h = resolution(aspect)
    return w / h


def kind_of(aspect):
    r = ratio(aspect)
    return "portrait" if r < 0.95 else "square" if r < 1.05 else "landscape"


def tag(aspect):
    return aspect.replace(":", "x").replace(".", "_")


def lens_for(lens, ref_aspect, aspect, fit=None):
    ra, a = ratio(ref_aspect), ratio(aspect)
    if abs(ra - a) < 1e-3:
        return lens
    if fit is None:
        fit = 0.55 if a < ra else 0.8
    tw = 18.0 / lens                     # tan(half horizontal fov) of the planned frame
    th = tw / ra                         # tan(half vertical fov)
    keep_h, keep_w = th * a, tw          # new tan(half horizontal) for each strategy
    t = math.exp((1 - fit) * math.log(keep_h) + fit * math.log(keep_w))
    return 18.0 / t
