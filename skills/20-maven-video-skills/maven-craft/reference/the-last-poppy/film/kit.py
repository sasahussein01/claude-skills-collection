"""Copperwild kit loader + the cast and props for The Last Poppy.

Imports the kit's own procedural builders (build_kit.py, build_expansion.py) so every
block, material and rig follows the Copperwild style.
"""
import importlib.util
import math
import random
import sys
from pathlib import Path

import bpy
from mathutils import Vector, Matrix

KIT = Path(__file__).resolve().parents[3] / "kit"   # portable: the skill's bundled kit
sys.dont_write_bytecode = True


def _load(name, path):
    spec = importlib.util.spec_from_file_location(name, path)
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    return mod


base = _load("copperwild_base", KIT / "build_kit.py")
exp = _load("copperwild_expansion", KIT / "expanded" / "build_expansion.py")
Blocks = base.Blocks
S = base.CAST_SCALE  # 0.52


def mat(name, color, shade=0.2, glow=0, rough=0.76):
    return base.material(name, color, shade, glow, rough)


def init_kit_globals():
    exp.INK = mat("Cast / soot ink", "282635", .08)
    exp.IVORY = mat("Cast / clean highlights", "eee9d7", .03)
    exp.METAL = mat("Cast / forged brass", "bc8b52", .18, 0, .46)


# ---------------------------------------------------------------- rigs
STD_BONES = (
    ("Root", (0, 0, 0.03), (0, 0, 0.37), None),
    ("Torso", (0, 0, 1.54), (0, 0, 2.53), "Root"),
    ("Head", (0, 0, 2.55), (0, 0, 3.38), "Torso"),
    ("Arm.L", (0.69, 0, 2.43), (0.69, 0, 1.56), "Torso"),
    ("Arm.R", (-0.69, 0, 2.43), (-0.69, 0, 1.56), "Torso"),
    ("Leg.L", (0.25, 0, 1.48), (0.25, 0, 0.26), "Root"),
    ("Leg.R", (-0.25, 0, 1.48), (-0.25, 0, 0.26), "Root"),
)


def make_rig(group, name, stretch, bones=STD_BONES):
    data = bpy.data.armatures.new(f"{name} skeleton")
    rig = bpy.data.objects.new(f"{name} | Rig", data)
    group.objects.link(rig)
    data.display_type = "STICK"
    bpy.context.view_layer.objects.active = rig
    bpy.ops.object.mode_set(mode="EDIT")
    for bone_name, head, tail, parent in bones:
        b = data.edit_bones.new(bone_name)
        b.head = tuple(v * s for v, s in zip(head, stretch))
        b.tail = tuple(v * s for v, s in zip(tail, stretch))
        if parent:
            b.parent = data.edit_bones[parent]
    bpy.ops.object.mode_set(mode="OBJECT")
    for pb in rig.pose.bones:
        pb.rotation_mode = "XYZ"
    return rig


def new_collection(parent, name):
    c = bpy.data.collections.new(name)
    parent.children.link(c)
    return c


# ---------------------------------------------------------------- golem materials with a hit flash
HIT_NODES = []   # (material, mix node) pairs keyed for the red hit flash


def golem_mat(name, color, shade=0.22, glow=0, rough=0.55):
    m = base.material(name, color, shade, glow, rough)
    nt = m.node_tree
    bsdf = nt.nodes.get("Principled BSDF")
    link = bsdf.inputs["Base Color"].links
    mix = nt.nodes.new("ShaderNodeMix")
    mix.data_type = "RGBA"
    mix.blend_type = "MIX"
    mix.inputs["Factor"].default_value = 0.0
    mix.inputs["B"].default_value = (0.85, 0.06, 0.04, 1)
    if link:
        nt.links.new(link[0].from_socket, mix.inputs["A"])
    else:
        mix.inputs["A"].default_value = bsdf.inputs["Base Color"].default_value
    nt.links.new(mix.outputs["Result"], bsdf.inputs["Base Color"])
    HIT_NODES.append((m, mix))
    return m


def key_hit(frame, strength=0.55, length=5):
    for m, mix in HIT_NODES:
        sock = mix.inputs["Factor"]
        for f, v in ((frame - 1, 0.0), (frame, strength), (frame + length, 0.0)):
            sock.default_value = v
            sock.keyframe_insert("default_value", frame=f)


# ---------------------------------------------------------------- characters
class Toon:
    """A built character: rig + named piece objects (for hide toggles)."""

    def __init__(self, name, rig, group):
        self.name, self.rig, self.group = name, rig, group
        self.parts = {}


def piece(blocks, name, group, rig):
    if not blocks.faces:
        return None
    return blocks.make(name, group, rig)


def build_lia(parent):
    """Lia, a villager child: teal smock, auburn braids, a cream collar."""
    spec = ("Lia", "Village child", "c98f6e 6e3a2a 3f8a7c efe1bc 4d5d63 6b4636", (0.86, 0.86, 0.70))
    c = exp.Character(spec, parent, 0, 0, False)
    c.uniform(mouth=.11)
    hair = c.hair
    c.hairline(((-.40, 3.44, .32), (-.08, 3.47, .26), (.26, 3.45, .34), (.48, 3.36, .14)))
    # braids down both sides, tied with cream
    for sign in (-1, 1):
        for i in range(4):
            c.head((sign * .60, .12, 3.22 - i * .19), (.20, .26, .18), hair if i < 3 else c.accent)
    c.collar(c.accent, w=.80)
    # smock skirt flaring over the hips
    c.shape((0, 0, 1.42), (1.12, .74, .38), c.coat)
    c.shape((0, -.37, 1.95), (.56, .06, .62), c.accent)
    c.shape((0, -.405, 1.95), (.26, .03, .20), mat("Lia / pocket", "d9c79c", .1))
    c.reach = (-8, -8)
    c.close()
    t = Toon("Lia", c.rig, c.group)
    t.st = c.stretch
    return t


def build_villager(parent, spec_name):
    """Other villagers straight from the kit roster."""
    for table in (exp.EXPEDITION, exp.ARTISANS):
        for spec in table:
            if spec[0] == spec_name:
                c = exp.Character(spec, parent, 0, 0, False)
                exp.COSTUMES[spec_name](c)
                c.close()
                return Toon(spec_name, c.rig, c.group)
    for spec in base.CAST:
        if spec[0] == spec_name:
            group = base.make_character(parent, spec, 0, 0)
            rig = next(o for o in group.objects if o.type == "ARMATURE")
            return Toon(spec_name, rig, group)
    raise KeyError(spec_name)


def build_player(parent):
    """The player: aqua-crystal plate armour, a crystal blade, a blank stare."""
    spec = ("Player", "Stranger", "c39274 2f2522 3fb7b4 9ce6df 2f9c9c 2a8a8c", (1.04, 1.04, 1.04))
    c = exp.Character(spec, parent, 0, 0, False)
    c.uniform(mouth=.16, brow=0)
    plate = mat("Player / crystal plate", "47c4c0", .16, 0, .32)
    shine = mat("Player / crystal edge", "a6f2ea", .08, 0, .25)
    dark = mat("Player / plate shadow", "237577", .15, 0, .4)
    # helmet: cap, sides and back, face left open
    c.head((0, .02, 3.62), (1.26, 1.13, .26), plate)
    c.head((0, .47, 3.15), (1.22, .24, 1.02), plate)
    for s in (-1, 1):
        c.head((s * .60, -.02, 3.17), (.15, 1.07, .98), plate)
        c.head((s * .60, -.56, 3.40), (.16, .05, .30), shine)
    c.head((0, -.575, 3.47), (1.12, .06, .12), shine)
    # chestplate and shoulder pads
    c.shape((0, -.34, 2.05), (1.08, .08, 1.06), plate)
    c.shape((0, -.39, 2.30), (.62, .04, .30), shine)
    c.shape((0, -.39, 1.85), (.30, .04, .34), dark)
    c.shape((0, .34, 2.05), (1.08, .08, 1.06), plate)
    for s, side in ((-1, "R"), (1, "L")):
        c.costume.box((s * .73, 0, 2.43), (.48, .72, .22), plate, f"Arm.{side}")
        c.costume.box((s * .73, 0, 1.72), (.44, .66, .16), shine, f"Arm.{side}")
        c.costume.box((s * .254, -.30, .95), (.50, .06, .55), plate, f"Leg.{side}")
        c.costume.box((s * .254, -.10, .25), (.53, .80, .46), plate, f"Leg.{side}")
    c.belt(dark, shine)
    # crystal sword in the right hand, blade forward-down
    bone, x = c.held("Crystal sword", "R")
    hilt = mat("Player / sword grip", "3b2d2a", .1)
    blade = mat("Player / sword blade", "7ff0e6", .06, 0.35, .18)
    c.prop.box((x, -.30, 1.40), (.13, .13, .34), hilt, bone)
    c.prop.box((x, -.30, 1.25), (.13, .50, .10), dark, bone)
    c.prop.box((x, -.30 - 0.06, 1.25 - 0.0), (.10, .10, .10), shine, bone)
    # blade points forward along -Y when the arm is raised; at rest it points down-forward
    c.prop.box((x, -.95, 1.25), (.09, 1.20, .16), blade, bone)
    c.prop.box((x, -1.60, 1.25), (.07, .14, .10), shine, bone)
    c.reach = (-14, -10)
    c.close()
    t = Toon("Player", c.rig, c.group)
    t.st = c.stretch
    return t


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


def build_golem(parent):
    """The village iron golem: riveted plates, long arms, amber eyes, moss on the shoulders."""
    st = (GOLEM_SCALE,) * 3
    group = new_collection(parent, "Golem - Village guardian")
    rig = make_rig(group, "Golem", st, GOLEM_BONES)
    iron = [golem_mat(f"Golem / iron {i}", c, .20) for i, c in enumerate(("aeb0ac", "9fa29f", "bcbcb5"))]
    dark = golem_mat("Golem / iron shadow", "6f716f", .18)
    rivet = golem_mat("Golem / copper rivets", "b07a52", .12, 0, .4)
    moss = golem_mat("Golem / shoulder moss", "6f9a4e", .30, 0, .9)
    vine = golem_mat("Golem / vine", "4f7c3e", .22, 0, .9)
    eye = base.material("Golem / amber eyes", "ffbf5a", 0.02, 3.0, .3)
    brow = golem_mat("Golem / brow", "5d5f5e", .14)
    b = Blocks(st)
    rng = random.Random(7)
    I = lambda: rng.choice(iron)
    # legs
    for s, side in ((1, "L"), (-1, "R")):
        leg = f"Leg.{side}"
        b.box((s * .44, 0, .95), (.66, .66, 1.50), I(), leg)
        b.box((s * .44, -.05, .14), (.74, .80, .28), dark, leg)
        b.box((s * .44, -.34, 1.15), (.40, .04, .36), dark, leg)
    # waist + chest
    b.box((0, 0, 1.95), (1.40, .86, .70), dark, "Torso")
    b.box((0, 0, 3.00), (2.20, 1.12, 1.48), I(), "Torso")
    b.box((0, -.57, 2.98), (1.30, .04, .95), I(), "Torso")
    for x in (-.55, .55):
        for z in (2.62, 3.36):
            b.box((x, -.60, z), (.12, .04, .12), rivet, "Torso")
    b.box((0, -.60, 2.98), (.10, .03, .80), dark, "Torso")
    b.box((0, .57, 3.0), (1.6, .04, 1.1), dark, "Torso")
    # shoulders moss + vines
    for s in (-1, 1):
        b.box((s * .78, .05, 3.78), (.60, .80, .10), moss, "Torso")
        b.box((s * .55, -.58, 3.45), (.14, .05, .55), vine, "Torso")
        b.box((s * .60, -.58, 3.05), (.10, .05, .30), vine, "Torso")
    # head (small, set forward)
    b.box((0, -.10, 4.18), (.98, .92, .96), I(), "Head")
    b.box((0, -.58, 4.42), (1.02, .08, .16), brow, "Head")
    for s in (-1, 1):
        b.box((s * .24, -.565, 4.26), (.20, .04, .12), eye, "Head")
    b.box((0, -.57, 3.92), (.40, .05, .08), dark, "Head")
    b.box((0, -.585, 4.08), (.14, .07, .22), I(), "Head")
    b.box((.30, -.20, 4.68), (.36, .40, .06), moss, "Head")
    # arms: long, hanging near the knees, big fists
    for s, side in ((1, "L"), (-1, "R")):
        arm = f"Arm.{side}"
        b.box((s * 1.36, 0, 3.55), (.78, .86, .52), I(), arm)       # pauldron
        b.box((s * 1.36, 0, 2.35), (.60, .66, 2.10), I(), arm)      # long forearm
        b.box((s * 1.36, 0, 1.70), (.66, .72, .14), dark, arm)
        b.box((s * 1.36, -.02, 1.02), (.80, .82, .80), I(), arm)    # fist
        b.box((s * 1.36, -.43, 1.10), (.62, .05, .14), dark, arm)
        b.box((s * 1.68, 0, 3.55), (.06, .30, .30), rivet, arm)
    body = b.make("Golem | Body", group, rig)
    t = Toon("Golem", rig, group)
    t.parts["body"] = body
    t.eye_mat = eye
    t.st = st
    return t


def golem_crack(t, name, segs, bone, axis="y"):
    """A jagged crack: list of (x,y,z,w,h) in golem raw units on a bone.
    axis: the face normal ('y' front/back face, 'x' side face)."""
    crack = golem_mat("Golem / crack", "2b2a30", .1, 0, .9)
    b = Blocks(t.st)
    for x, y, z, w, h in segs:
        b.box((x, y, z), (w, .05, h) if axis == "y" else (.05, w, h), crack, bone)
    obj = b.make(f"Golem | crack {name}", t.group, t.rig)
    t.parts[f"crack {name}"] = obj
    return obj


# ---------------------------------------------------------------- hand props (bone-parented meshes)
def hand_prop(t, name, builder, bone, side_x, st=None):
    """Build a prop in the character's raw space so it follows a hand bone."""
    b = Blocks(st or t.st)
    builder(b, side_x, bone)
    obj = b.make(f"{t.name} | {name}", t.group, t.rig)
    t.parts[name] = obj
    return obj


POPPY_RED = None


def poppy_mats():
    return (mat("Props / poppy petal", "d8322a", .10, 0.15, .6),
            mat("Props / poppy heart", "2b2224", .1),
            mat("Props / poppy stem", "4f8a3f", .15))


def poppy_blocks(b, center, size=1.0, bone=None, up=(0, 0, 1)):
    petal, heart, stem = poppy_mats()
    x, y, z = center
    s = size
    b.box((x, y, z - .22 * s), (.05 * s, .05 * s, .44 * s), stem, bone)
    b.box((x + .07 * s, y, z - .26 * s), (.11 * s, .04 * s, .04 * s), stem, bone)
    for dx, dy in ((-.075, 0), (.075, 0), (0, -.075), (0, .075)):
        b.box((x + dx * s, y + dy * s, z + .02 * s), (.13 * s, .13 * s, .08 * s), petal, bone)
    b.box((x, y, z + .05 * s), (.07 * s, .07 * s, .05 * s), heart, bone)


def ingot_blocks(b, center, size=1.0, bone=None):
    iron = mat("Props / ingot iron", "d6d8d4", .10, 0, .32)
    edge = mat("Props / ingot shade", "9a9d9a", .1, 0, .4)
    x, y, z = center
    s = size
    b.box((x, y, z), (.34 * s, .16 * s, .10 * s), edge, bone)
    b.box((x, y, z + .04 * s), (.28 * s, .11 * s, .05 * s), iron, bone)


def world_prop(name, builder, coll, location=(0, 0, 0)):
    b = Blocks()
    builder(b)
    obj = b.make(name, coll)
    obj.location = location
    return obj


def set_origin_center(obj):
    """Move object origin to the bounding-box centre (keeps world placement)."""
    me = obj.data
    if not me.vertices:
        return obj
    co = [v.co.copy() for v in me.vertices]
    c = sum(co, Vector()) / len(co)
    for v in me.vertices:
        v.co -= c
    obj.location += c
    return obj
