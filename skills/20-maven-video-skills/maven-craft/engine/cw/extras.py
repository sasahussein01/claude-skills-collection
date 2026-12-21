"""The Last Poppy's own cast, reusable in any film: cast.json {"from": "extra:lia" | "extra:player" | "extra:golem"}.

- lia:    a villager child (teal smock, auburn braids, cream collar), kit Character body at 0.86/0.86/0.70
- player: a stranger in aqua-crystal plate armour with a crystal sword in the right hand
- golem:  a tall iron guardian on a CUSTOM 7-bone rig (long arms, small head), materials with a
          red hit-flash mix (fx.key_flash), amber emissive eyes (t.eye_mat), cracks via golem_crack()
These are original designs in the kit's block style, not copies of any game's characters.
"""
import random

from .kitlib import exp, Blocks, mat, base, new_collection
from . import fx
from .cast import Toon, make_rig


def build_lia(parent, name="Lia"):
    spec = (name, "Village child", "c98f6e 6e3a2a 3f8a7c efe1bc 4d5d63 6b4636", (0.86, 0.86, 0.70))
    c = exp.Character(spec, parent, 0, 0, False)
    c.uniform(mouth=.11)
    hair = c.hair
    c.hairline(((-.40, 3.44, .32), (-.08, 3.47, .26), (.26, 3.45, .34), (.48, 3.36, .14)))
    for sign in (-1, 1):                       # braids, tied with cream
        for i in range(4):
            c.head((sign * .60, .12, 3.22 - i * .19), (.20, .26, .18), hair if i < 3 else c.accent)
    c.collar(c.accent, w=.80)
    c.shape((0, 0, 1.42), (1.12, .74, .38), c.coat)          # smock flaring over the hips
    c.shape((0, -.37, 1.95), (.56, .06, .62), c.accent)
    c.shape((0, -.405, 1.95), (.26, .03, .20), mat(f"{name} / pocket", "d9c79c", .1))
    c.reach = (-8, -8)
    c.close()
    return Toon(name, c.rig, c.group, c.stretch, "human")


def build_player(parent, name="Player"):
    spec = (name, "Stranger", "c39274 2f2522 3fb7b4 9ce6df 2f9c9c 2a8a8c", (1.04, 1.04, 1.04))
    c = exp.Character(spec, parent, 0, 0, False)
    c.uniform(mouth=.16, brow=0)
    plate = mat(f"{name} / crystal plate", "47c4c0", .16, 0, .32)
    shine = mat(f"{name} / crystal edge", "a6f2ea", .08, 0, .25)
    dark = mat(f"{name} / plate shadow", "237577", .15, 0, .4)
    c.head((0, .02, 3.62), (1.26, 1.13, .26), plate)          # helmet: cap, sides, back; face open
    c.head((0, .47, 3.15), (1.22, .24, 1.02), plate)
    for s in (-1, 1):
        c.head((s * .60, -.02, 3.17), (.15, 1.07, .98), plate)
        c.head((s * .60, -.56, 3.40), (.16, .05, .30), shine)
    c.head((0, -.575, 3.47), (1.12, .06, .12), shine)
    c.shape((0, -.34, 2.05), (1.08, .08, 1.06), plate)        # chest and back plates
    c.shape((0, -.39, 2.30), (.62, .04, .30), shine)
    c.shape((0, -.39, 1.85), (.30, .04, .34), dark)
    c.shape((0, .34, 2.05), (1.08, .08, 1.06), plate)
    for s, side in ((-1, "R"), (1, "L")):
        c.costume.box((s * .73, 0, 2.43), (.48, .72, .22), plate, f"Arm.{side}")
        c.costume.box((s * .73, 0, 1.72), (.44, .66, .16), shine, f"Arm.{side}")
        c.costume.box((s * .254, -.30, .95), (.50, .06, .55), plate, f"Leg.{side}")
        c.costume.box((s * .254, -.10, .25), (.53, .80, .46), plate, f"Leg.{side}")
    c.belt(dark, shine)
    bone, x = c.held("Crystal sword", "R")
    hilt = mat(f"{name} / sword grip", "3b2d2a", .1)
    blade = mat(f"{name} / sword blade", "7ff0e6", .06, 0.35, .18)
    c.prop.box((x, -.30, 1.40), (.13, .13, .34), hilt, bone)
    c.prop.box((x, -.30, 1.25), (.13, .50, .10), dark, bone)
    c.prop.box((x, -.36, 1.25), (.10, .10, .10), shine, bone)
    c.prop.box((x, -.95, 1.25), (.09, 1.20, .16), blade, bone)  # blade along -Y: forward when the arm is raised
    c.prop.box((x, -1.60, 1.25), (.07, .14, .10), shine, bone)
    c.reach = (-14, -10)
    c.close()
    return Toon(name, c.rig, c.group, c.stretch, "human")


GOLEM_BONES = (
    ("Root", (0, 0, 0.03), (0, 0, 0.40), None),
    ("Torso", (0, 0, 1.65), (0, 0, 3.70), "Root"),
    ("Head", (0, -.10, 3.72), (0, -.10, 4.60), "Torso"),
    ("Arm.L", (1.32, 0, 3.50), (1.32, 0, 1.00), "Torso"),
    ("Arm.R", (-1.32, 0, 3.50), (-1.32, 0, 1.00), "Torso"),
    ("Leg.L", (.44, 0, 1.70), (.44, 0, .20), "Root"),
    ("Leg.R", (-.44, 0, 1.70), (-.44, 0, .20), "Root"),
)
GOLEM_SCALE = 0.62


def build_golem(parent, name="Golem"):
    st = (GOLEM_SCALE,) * 3
    group = new_collection(parent, f"{name} - Village guardian")
    rig = make_rig(group, name, st, GOLEM_BONES)
    gm = lambda n, c, sh=.20, glow=0, rough=.55: fx.flash_mat(base.material(f"{name} / {n}", c, sh, glow, rough))
    iron = [gm(f"iron {i}", c) for i, c in enumerate(("aeb0ac", "9fa29f", "bcbcb5"))]
    dark = gm("iron shadow", "6f716f", .18)
    rivet = gm("copper rivets", "b07a52", .12, 0, .4)
    moss = gm("shoulder moss", "6f9a4e", .30, 0, .9)
    vine = gm("vine", "4f7c3e", .22, 0, .9)
    eye = base.material(f"{name} / amber eyes", "ffbf5a", 0.02, 3.0, .3)
    brow = gm("brow", "5d5f5e", .14)
    b = Blocks(st)
    rng = random.Random(7)
    I = lambda: rng.choice(iron)
    for s, side in ((1, "L"), (-1, "R")):
        leg = f"Leg.{side}"
        b.box((s * .44, 0, .95), (.66, .66, 1.50), I(), leg)
        b.box((s * .44, -.05, .14), (.74, .80, .28), dark, leg)
        b.box((s * .44, -.34, 1.15), (.40, .04, .36), dark, leg)
    b.box((0, 0, 1.95), (1.40, .86, .70), dark, "Torso")
    b.box((0, 0, 3.00), (2.20, 1.12, 1.48), I(), "Torso")
    b.box((0, -.57, 2.98), (1.30, .04, .95), I(), "Torso")
    for x in (-.55, .55):
        for z in (2.62, 3.36):
            b.box((x, -.60, z), (.12, .04, .12), rivet, "Torso")
    b.box((0, -.60, 2.98), (.10, .03, .80), dark, "Torso")
    b.box((0, .57, 3.0), (1.6, .04, 1.1), dark, "Torso")
    for s in (-1, 1):
        b.box((s * .78, .05, 3.78), (.60, .80, .10), moss, "Torso")
        b.box((s * .55, -.58, 3.45), (.14, .05, .55), vine, "Torso")
        b.box((s * .60, -.58, 3.05), (.10, .05, .30), vine, "Torso")
    b.box((0, -.10, 4.18), (.98, .92, .96), I(), "Head")
    b.box((0, -.58, 4.42), (1.02, .08, .16), brow, "Head")
    for s in (-1, 1):
        b.box((s * .24, -.565, 4.26), (.20, .04, .12), eye, "Head")
    b.box((0, -.57, 3.92), (.40, .05, .08), dark, "Head")
    b.box((0, -.585, 4.08), (.14, .07, .22), I(), "Head")
    b.box((.30, -.20, 4.68), (.36, .40, .06), moss, "Head")
    for s, side in ((1, "L"), (-1, "R")):
        arm = f"Arm.{side}"
        b.box((s * 1.36, 0, 3.55), (.78, .86, .52), I(), arm)
        b.box((s * 1.36, 0, 2.35), (.60, .66, 2.10), I(), arm)
        b.box((s * 1.36, 0, 1.70), (.66, .72, .14), dark, arm)
        b.box((s * 1.36, -.02, 1.02), (.80, .82, .80), I(), arm)
        b.box((s * 1.36, -.43, 1.10), (.62, .05, .14), dark, arm)
        b.box((s * 1.68, 0, 3.55), (.06, .30, .30), rivet, arm)
    b.make(f"{name} | Body", group, rig)
    t = Toon(name, rig, group, st, "custom")
    t.eye_mat = eye
    return t


def golem_crack(t, label, segs, bone, axis="y"):
    """A jagged crack decal on a bone: segs [(x, y, z, w, h)] in the golem's raw units.
    axis 'y' = front/back face, 'x' = side face. Hide it, then fx.show() it on the hit frame."""
    crack = fx.flash_mat(base.material(f"{t.name} / crack", "2b2a30", .1, 0, .9))
    b = Blocks(t.st)
    for x, y, z, w, h in segs:
        b.box((x, y, z), (w, .05, h) if axis == "y" else (.05, w, h), crack, bone)
    o = b.make(f"{t.name} | crack {label}", t.group, t.rig)
    t.parts[f"crack {label}"] = o
    return o
