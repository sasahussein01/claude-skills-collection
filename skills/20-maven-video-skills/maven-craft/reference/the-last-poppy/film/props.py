"""Hand props, cracks and little effects for the film."""
import math
import random

import bpy
from mathutils import Vector

import kit
from kit import Blocks, base, mat
import anim


def hand_poppy(t, name, bone, center, size):
    b = Blocks(t.st)
    kit.poppy_blocks(b, center, size, bone)
    o = b.make(f"{t.name} | {name}", t.group, t.rig)
    t.parts[name] = o
    return o


def hand_ingot(t, name, bone, center, size):
    b = Blocks(t.st)
    kit.ingot_blocks(b, center, size, bone)
    o = b.make(f"{t.name} | {name}", t.group, t.rig)
    t.parts[name] = o
    return o


def bone_item(t, name, bone, builder, loc, rot_deg, size=1.0):
    """A held item parented to a bone. Bone space: X = side, Y = down the arm, Z = back.
    The mesh is built at the origin with its 'up' along +Z (stem base at origin)."""
    b = Blocks()
    builder(b, size)
    o = b.make(f"{t.name} | {name}", t.group)
    o.parent = t.rig
    o.parent_type = "BONE"
    o.parent_bone = bone
    o.matrix_parent_inverse.identity()
    o.location = loc
    o.rotation_euler = tuple(math.radians(a) for a in rot_deg)
    t.parts[name] = o
    return o


def poppy_mesh(b, s):
    kit.poppy_blocks(b, (0, 0, .44 * s), s)


def ingot_mesh(b, s):
    kit.ingot_blocks(b, (0, 0, .05 * s), s)


def bone_point(rig, bone, raw, st, frame):
    """World position of a rest-space point (given in the character's raw units) at `frame`."""
    scene = bpy.context.scene
    scene.frame_set(frame)
    pb = rig.pose.bones[bone]
    rest = Vector(tuple(r * s for r, s in zip(raw, st)))
    m = rig.matrix_world @ pb.matrix @ rig.data.bones[bone].matrix_local.inverted()
    return m @ rest


def sparkle_burst(coll, name, at, f0, count=14, color="fff1b8", spread=0.45, rise=0.6, life=14, seed=1, size=.05):
    rng = random.Random(seed)
    m = base.material(f"FX / sparkle {color}", color, 0, 9, .4)
    objs = []
    for i in range(count):
        b = Blocks()
        s = size * rng.uniform(.6, 1.3)
        b.box((0, 0, 0), (s, s, s), m)
        o = b.make(f"FX | {name} {i}", coll)
        d = Vector((rng.uniform(-1, 1), rng.uniform(-1, 1), rng.uniform(-.2, 1))).normalized()
        start = Vector(at)
        end = start + d * spread * rng.uniform(.4, 1) + Vector((0, 0, rise * rng.uniform(.3, 1)))
        delay = rng.randint(0, 3)
        L = life + rng.randint(-3, 4)
        o.location = start
        o.scale = (0, 0, 0)
        o.keyframe_insert("scale", frame=f0 + delay - 1)
        o.keyframe_insert("location", frame=f0 + delay)
        o.scale = (1, 1, 1)
        o.keyframe_insert("scale", frame=f0 + delay + 2)
        o.location = end
        o.rotation_euler = (rng.uniform(0, 3), rng.uniform(0, 3), rng.uniform(0, 3))
        o.keyframe_insert("location", frame=f0 + delay + L)
        o.keyframe_insert("rotation_euler", frame=f0 + delay + L)
        o.scale = (0, 0, 0)
        o.keyframe_insert("scale", frame=f0 + delay + L)
        o.rotation_euler = (0, 0, 0)
        o.keyframe_insert("rotation_euler", frame=f0 + delay)
        objs.append(o)
    return objs


def smoke_puff(coll, name, at, f0, count=22, seed=3, radius=1.2, life=26):
    """Grey voxel smoke cubes that swell and fade (death puff / dust)."""
    rng = random.Random(seed)
    shades = [base.material(f"FX / smoke {c}", c, .1, 0, .9) for c in ("e6e3df", "cfcac6", "b9b4b2")]
    out = []
    for i in range(count):
        b = Blocks()
        b.box((0, 0, 0), (.3, .3, .3), rng.choice(shades))
        o = b.make(f"FX | {name} {i}", coll)
        o.visible_shadow = False
        start = Vector(at) + Vector((rng.uniform(-.5, .5), rng.uniform(-.5, .5), rng.uniform(0, 1.8)))
        end = start + Vector((rng.uniform(-1, 1) * radius * .6, rng.uniform(-1, 1) * radius * .6, rng.uniform(.4, 1.1)))
        d = rng.randint(0, 4)
        L = life + rng.randint(-5, 6)
        o.location = start
        o.scale = (0, 0, 0)
        o.keyframe_insert("scale", frame=f0 + d - 1)
        o.keyframe_insert("location", frame=f0 + d)
        k = rng.uniform(1.0, 2.0)
        o.scale = (k, k, k)
        o.keyframe_insert("scale", frame=f0 + d + 5)
        o.location = end
        o.keyframe_insert("location", frame=f0 + d + L)
        o.scale = (0, 0, 0)
        o.keyframe_insert("scale", frame=f0 + d + L)
        out.append(o)
    return out


def dust_ring(coll, name, at, f0, count=12, seed=9, radius=1.0):
    rng = random.Random(seed)
    shade = base.material("FX / dust", "b89c78", .15, 0, .95)
    for i in range(count):
        b = Blocks()
        b.box((0, 0, 0), (.16, .16, .16), shade)
        o = b.make(f"FX | {name} {i}", coll)
        o.visible_shadow = False
        a = i / count * math.tau + rng.uniform(-.2, .2)
        start = Vector(at) + Vector((math.cos(a) * .3, math.sin(a) * .3, .08))
        end = Vector(at) + Vector((math.cos(a) * radius, math.sin(a) * radius, rng.uniform(.1, .4)))
        o.location = start
        o.scale = (0, 0, 0)
        o.keyframe_insert("scale", frame=f0 - 1)
        o.keyframe_insert("location", frame=f0)
        o.scale = (1.2, 1.2, 1.2)
        o.keyframe_insert("scale", frame=f0 + 3)
        o.location = end
        o.keyframe_insert("location", frame=f0 + 16)
        o.scale = (0, 0, 0)
        o.keyframe_insert("scale", frame=f0 + 18)


def block(coll, name, kind, at, f_in, f_out=None, size=1.0):
    """A placeable voxel block that pops in at f_in."""
    rng = random.Random(hash(name) & 0xffff)
    b = Blocks()
    s = size
    if kind == "dirt":
        cols = base.swatch("Props / dirt", "7d5639 8a6043 6f4c33 93694a", .3)
        n = 4
        for i in range(n):
            for j in range(n):
                for k in range(n):
                    if 0 < i < n - 1 and 0 < j < n - 1 and 0 < k < n - 1:
                        continue
                    c = (-.5 + (i + .5) / n, -.5 + (j + .5) / n, (k + .5) / n)
                    b.box(tuple(v * s for v in c), (s / n, s / n, s / n), rng.choice(cols))
    elif kind == "cobble":
        cols = base.swatch("Props / cobble", "7a7a7e 8b8b8f 66666b 949498", .3)
        n = 4
        for i in range(n):
            for j in range(n):
                for k in range(n):
                    if 0 < i < n - 1 and 0 < j < n - 1 and 0 < k < n - 1:
                        continue
                    c = (-.5 + (i + .5) / n, -.5 + (j + .5) / n, (k + .5) / n)
                    b.box(tuple(v * s for v in c), (s / n, s / n, s / n), rng.choice(cols))
    elif kind == "pumpkin":
        rind = base.swatch("Props / pumpkin", "d9822b e08f34 c8751f", .18)
        face = base.material("Props / pumpkin face", "2a1a10", .1)
        stem = mat("Props / pumpkin stem", "5b6b2f", .2)
        n = 4
        for i in range(n):
            for j in range(n):
                for k in range(n):
                    if 0 < i < n - 1 and 0 < j < n - 1 and 0 < k < n - 1:
                        continue
                    c = (-.5 + (i + .5) / n, -.5 + (j + .5) / n, (k + .5) / n)
                    b.box(tuple(v * s for v in c), (s / n * 1.001, s / n * 1.001, s / n * 1.001), rind[(i + k) % 3])
        # carved face on -Y side: two eyes and a mouth
        for ex in (-.2, .2):
            b.box((ex * s, -.505 * s, .64 * s), (.16 * s, .02 * s, .14 * s), face)
        b.box((0, -.505 * s, .32 * s), (.46 * s, .02 * s, .1 * s), face)
        b.box((-.15 * s, -.505 * s, .38 * s), (.08 * s, .02 * s, .06 * s), face)
        b.box((.15 * s, -.505 * s, .38 * s), (.08 * s, .02 * s, .06 * s), face)
        b.box((0, 0, 1.06 * s), (.12 * s, .12 * s, .14 * s), stem)
    o = b.make(f"Block | {name}", coll)
    o.location = at
    o.scale = (0, 0, 0)
    o.keyframe_insert("scale", frame=1)
    o.keyframe_insert("scale", frame=f_in - 1)
    o.scale = (1.12, 1.12, 1.12)
    o.keyframe_insert("scale", frame=f_in + 1)
    o.scale = (1, 1, 1)
    o.keyframe_insert("scale", frame=f_in + 3)
    if f_out:
        o.keyframe_insert("scale", frame=f_out - 1)
        o.scale = (0, 0, 0)
        o.keyframe_insert("scale", frame=f_out)
    return o
