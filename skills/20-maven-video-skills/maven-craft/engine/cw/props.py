"""Props: voxel builders, hand attachment, hand-offs, throws, placeable blocks.

Two ways to hold a prop:
  attach(t, name, builder, bone, loc, rot, size)  a SEPARATE object parented to a bone (bone space:
       X = side, Y = down the arm toward the hand, Z = back). Easy to aim: rot (180,0,0) = upright in a
       hanging hand; (148..160, 0, 0) tips it toward the camera when the arm reaches forward.
  costume-style: boxes in the character's raw space skinned to the arm (kit 'Hand prop' meshes).

Interaction = a visibility SWAP on one frame (motion.hide) between the copy in one hand and the copy in
the other hand / on the ground, timed to the pose where the hands meet, plus a sound cue on that frame.
"""
import math
import random

import bpy
from mathutils import Vector

from .kitlib import base, Blocks, mat
from . import motion


# ---------------------------------------------------------------- builders: fn(blocks, size) with the base at the origin
def poppy(b, s=1.0):
    petal, heart, stem = (mat("Props / poppy petal", "d8322a", .10, 0.15, .6), mat("Props / poppy heart", "2b2224", .1),
                          mat("Props / poppy stem", "4f8a3f", .15))
    z = .44 * s
    b.box((0, 0, z - .22 * s), (.05 * s, .05 * s, .44 * s), stem)
    b.box((.07 * s, 0, z - .26 * s), (.11 * s, .04 * s, .04 * s), stem)
    for dx, dy in ((-.075, 0), (.075, 0), (0, -.075), (0, .075)):
        b.box((dx * s, dy * s, z + .02 * s), (.13 * s, .13 * s, .08 * s), petal)
    b.box((0, 0, z + .05 * s), (.07 * s, .07 * s, .05 * s), heart)


def ingot(b, s=1.0):
    iron, edge = mat("Props / ingot iron", "d6d8d4", .10, 0, .32), mat("Props / ingot shade", "9a9d9a", .1, 0, .4)
    b.box((0, 0, .05 * s), (.34 * s, .16 * s, .10 * s), edge)
    b.box((0, 0, .09 * s), (.28 * s, .11 * s, .05 * s), iron)


def lantern(b, s=1.0):
    """The kit's amber lantern (Kade's), base at the origin."""
    base.lantern(b, (0, 0, .38 * s), .6 * s)


def relay_signal(b, s=1.0):
    """The Relay's soft-gold signal: a glowing core in a copper rib cage."""
    core = mat("Relay / soft-gold signal", "ffd9a0", .05, 6.0, .4)
    rib = mat("Props / signal copper ribs", "b06b3e", .15, 0, .45)
    c = .5 * s
    b.box((0, 0, c), (.42 * s, .42 * s, .42 * s), core)
    for dx in (-.24, .24):
        for dy in (-.24, .24):
            b.box((dx * s, dy * s, c), (.07 * s, .07 * s, .56 * s), rib)
    for dz in (-.25, .25):
        b.box((0, 0, c + dz * s), (.56 * s, .56 * s, .06 * s), rib)


def sword(b, s=1.0, blade="7ff0e6", grip="3b2d2a"):
    g, bl = mat(f"Props / sword grip {grip}", grip, .1), mat(f"Props / sword blade {blade}", blade, .06, 0.35, .18)
    b.box((0, 0, .17 * s), (.13 * s, .13 * s, .34 * s), g)
    b.box((0, 0, .36 * s), (.50 * s, .13 * s, .10 * s), g)
    b.box((0, 0, .98 * s), (.16 * s, .09 * s, 1.20 * s), bl)


def map_scroll(b, s=1.0):
    paper, ink = mat("Props / parchment", "f1d799", .15), mat("Props / map ink", "8a4a3a", .1)
    b.box((0, 0, .02 * s), (.5 * s, .36 * s, .03 * s), paper)
    for i in range(3):
        b.box(((-.12 + i * .11) * s, (-.05 + i * .04) * s, .04 * s), (.08 * s, .03 * s, .01 * s), ink)


def seedling(b, s=1.0):
    pot, soil, leaf = mat("Props / clay pot", "b0643e", .2), mat("Props / soil", "4a3226", .3), mat("Props / leaf", "5f9a4a", .2)
    b.box((0, 0, .12 * s), (.26 * s, .26 * s, .24 * s), pot)
    b.box((0, 0, .245 * s), (.22 * s, .22 * s, .02 * s), soil)
    b.box((0, 0, .34 * s), (.04 * s, .04 * s, .18 * s), leaf)
    b.box((.06 * s, 0, .42 * s), (.12 * s, .05 * s, .06 * s), leaf)
    b.box((-.06 * s, 0, .38 * s), (.12 * s, .05 * s, .06 * s), leaf)


def from_voxels(spec):
    """A builder from data: [{"at": [x,y,z], "size": [w,d,h], "color": "hex", "glow": 0, "rough": .8}, ...]."""
    def builder(b, s=1.0):
        for v in spec:
            m = mat(f"Props / {v['color']}" + (f" glow {v['glow']}" if v.get("glow") else ""), v["color"],
                    v.get("shade", .15), v.get("glow", 0), v.get("rough", .76))
            b.box(tuple(c * s for c in v["at"]), tuple(c * s for c in v["size"]), m)
    return builder


LIBRARY = {"poppy": poppy, "ingot": ingot, "lantern": lantern, "relay_signal": relay_signal, "sword": sword,
           "map": map_scroll, "seedling": seedling}


def builder_of(kind):
    if callable(kind):
        return kind
    if isinstance(kind, list):
        return from_voxels(kind)
    return LIBRARY[kind]


# ---------------------------------------------------------------- placement
def attach(t, name, kind, bone, loc=(0, .02, -.1), rot=(180, 0, 0), size=1.0, visible=True):
    """A prop held by a bone of toon t (see module doc for bone space). Returns the object."""
    b = Blocks()
    builder_of(kind)(b, size)
    o = b.make(f"{t.name} | {name}", t.group)
    o.parent, o.parent_type, o.parent_bone = t.rig, "BONE", bone
    o.matrix_parent_inverse.identity()
    o.location = loc
    o.rotation_euler = tuple(math.radians(a) for a in rot)
    t.parts[name] = o
    if not visible:
        motion.hide(o, 1, True)
    return o


def world(coll, name, kind, location=(0, 0, 0), size=1.0, yaw=0):
    """A free prop in the set (on a table, on the ground, flying through the air)."""
    b = Blocks()
    builder_of(kind)(b, size)
    o = b.make(f"Prop | {name}", coll)
    o.location = location
    o.rotation_euler.z = math.radians(yaw)
    return o


def bone_point(rig, bone, raw, st, frame):
    """World position at `frame` of a point given in the character's raw rest space (e.g. the crack
    on the golem's arm), for aiming cameras and effects at a moving body part."""
    scene = bpy.context.scene
    scene.frame_set(frame)
    pb = rig.pose.bones[bone]
    rest = Vector(tuple(r * s for r, s in zip(raw, st)))
    return rig.matrix_world @ pb.matrix @ rig.data.bones[bone].matrix_local.inverted() @ rest


def hand_point(t, side="R", frame=1):
    """World position of a humanoid's hand (end of Arm.L/R) at `frame`."""
    scene = bpy.context.scene
    scene.frame_set(frame)
    pb = t.rig.pose.bones[f"Arm.{side}"]
    return t.rig.matrix_world @ pb.tail


def handoff(giver_obj, taker_obj, frame, cue_kind="rustle", cue_id=None, weight=.8):
    """Pass a prop: the giver's copy disappears and the taker's copy appears on the same frame.
    Key the poses so both hands meet at `frame` (giver OFFER, taker REACH)."""
    motion.hide(giver_obj, frame, True)
    motion.hide(taker_obj, frame, False)
    if cue_kind:
        motion.cue(frame, cue_kind, cue_id or f"handoff:{taker_obj.name}:{frame}", weight)


def toss(obj, f0, start, end, frames=16, height=1.0, spin=(540, 400), settle=True):
    """Throw / knock an object along an arc from `start` to `end` (world xyz), tumbling, with a small
    bounce on landing. Returns the landing frame (put a clink/thud cue there)."""
    s, e = Vector(start), Vector(end)
    for i in range(frames + 1):
        u = i / frames
        p = s.lerp(e, u)
        p.z += height * 4 * u * (1 - u) if u < 1 else 0
        p.z = max(p.z, e.z)
        motion.key_place(obj, f0 + i, tuple(p), yaw=u * spin[0], pitch=u * spin[1])
    if settle:
        motion.key_place(obj, f0 + frames + 3, (e.x, e.y, e.z + .07), yaw=spin[0] + 20, pitch=spin[1] - 40)
        motion.key_place(obj, f0 + frames + 6, tuple(e), yaw=spin[0] + 30, pitch=round(spin[1] / 90) * 90)
    return f0 + frames


def block(coll, name, kind, at, f_in, f_out=None, size=1.0, color=None):
    """A placeable voxel block (dirt, cobble, pumpkin, plank, or kind='color' with color=hex) that pops in
    at f_in with a 12% overshoot. Pair with a 'putblock' cue (variant = kind)."""
    rng = random.Random(hash(name) & 0xffff)
    b = Blocks()
    s, n = size, 4
    shell = lambda cols: [(i, j, k) for i in range(n) for j in range(n) for k in range(n)
                          if not (0 < i < n - 1 and 0 < j < n - 1 and 0 < k < n - 1)]
    pal = {"dirt": "7d5639 8a6043 6f4c33 93694a", "cobble": "7a7a7e 8b8b8f 66666b 949498",
           "plank": "a57550 ac8058 b98e63 956c4e", "pumpkin": "d9822b e08f34 c8751f"}
    cols = base.swatch(f"Props / {kind}", pal.get(kind, color or "888888"), .3 if kind != "pumpkin" else .18)
    for i, j, k in shell(None):
        c = (-.5 + (i + .5) / n, -.5 + (j + .5) / n, (k + .5) / n)
        b.box(tuple(v * s for v in c), (s / n * 1.001,) * 3, cols[(i + k) % len(cols)] if kind == "pumpkin" else rng.choice(cols))
    if kind == "pumpkin":
        face = base.material("Props / pumpkin face", "2a1a10", .1)
        for ex in (-.2, .2):
            b.box((ex * s, -.505 * s, .64 * s), (.16 * s, .02 * s, .14 * s), face)
        b.box((0, -.505 * s, .32 * s), (.46 * s, .02 * s, .1 * s), face)
        for ex in (-.15, .15):
            b.box((ex * s, -.505 * s, .38 * s), (.08 * s, .02 * s, .06 * s), face)
        b.box((0, 0, 1.06 * s), (.12 * s, .12 * s, .14 * s), mat("Props / pumpkin stem", "5b6b2f", .2))
    o = b.make(f"Block | {name}", coll)
    o.location = at
    o.scale = (0, 0, 0)
    o.keyframe_insert("scale", frame=1)
    o.keyframe_insert("scale", frame=f_in - 1)
    o.scale = (1.12,) * 3
    o.keyframe_insert("scale", frame=f_in + 1)
    o.scale = (1, 1, 1)
    o.keyframe_insert("scale", frame=f_in + 3)
    if f_out:
        o.keyframe_insert("scale", frame=f_out - 1)
        o.scale = (0, 0, 0)
        o.keyframe_insert("scale", frame=f_out)
    return o


def hinge(obj, f0, f1, angle, axis=0, kind="BEZIER"):
    """Rotate a lid / door / lever about its origin from its current angle to `angle` degrees."""
    r = list(obj.rotation_euler)
    obj.keyframe_insert("rotation_euler", frame=f0)
    r[axis] = math.radians(angle)
    obj.rotation_euler = r
    obj.keyframe_insert("rotation_euler", frame=f1)
