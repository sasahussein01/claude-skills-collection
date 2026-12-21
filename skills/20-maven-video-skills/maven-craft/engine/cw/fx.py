"""Small visual effects in the kit's voxel language: hit flash, sparkles, smoke, dust,
glow lights that ride a prop, and emission keys (eyes going dark, a beacon igniting)."""
import math
import random

import bpy
from mathutils import Vector

from .kitlib import base, Blocks

FLASH = []        # (material, mix node) pairs that take a red hit flash


def flash_mat(m, color=(0.85, 0.06, 0.04, 1)):
    """Insert a colour mix before Base Color so key_flash() can tint the material."""
    nt = m.node_tree
    bsdf = nt.nodes.get("Principled BSDF")
    if any(n.label == "hit flash" for n in nt.nodes):
        return m
    link = bsdf.inputs["Base Color"].links
    mix = nt.nodes.new("ShaderNodeMix")
    mix.label = "hit flash"
    mix.data_type = "RGBA"
    mix.inputs["Factor"].default_value = 0.0
    mix.inputs["B"].default_value = color
    if link:
        nt.links.new(link[0].from_socket, mix.inputs["A"])
    else:
        mix.inputs["A"].default_value = bsdf.inputs["Base Color"].default_value
    nt.links.new(mix.outputs["Result"], bsdf.inputs["Base Color"])
    FLASH.append((m, mix))
    return m


def key_flash(frame, strength=0.55, length=5, mats=None):
    """Red flash on every flash_mat material (or only `mats`) at `frame`."""
    for m, mix in FLASH:
        if mats and m not in mats:
            continue
        sock = mix.inputs["Factor"]
        for f, v in ((frame - 1, 0.0), (frame, strength), (frame + length, 0.0)):
            sock.default_value = v
            sock.keyframe_insert("default_value", frame=f)


def key_emission(material, keys):
    """keys [(frame, strength), ...] on a material's emission (eyes dimming, beacon igniting)."""
    sock = material.node_tree.nodes.get("Principled BSDF").inputs["Emission Strength"]
    for f, v in keys:
        sock.default_value = v
        sock.keyframe_insert("default_value", frame=f)


def glow_light(coll, name, follow, energy=40, color=(1.0, 0.57, 0.21), radius=.25, offset=(0, 0, 0)):
    """A point light parented to a prop so its glow lands on hands and faces (The Relay's signal light)."""
    L = bpy.data.lights.new(name, "POINT")
    L.energy, L.color, L.shadow_soft_size = energy, color, radius
    o = bpy.data.objects.new(name, L)
    coll.objects.link(o)
    o.parent = follow
    o.location = offset
    return o


def _cube(coll, name, m, s):
    b = Blocks()
    b.box((0, 0, 0), (s, s, s), m)
    o = b.make(name, coll)
    o.visible_shadow = False
    return o


def sparkle_burst(coll, name, at, f0, count=14, color="fff1b8", spread=0.45, rise=0.6, life=14, seed=1, size=.05):
    """Emissive voxel sparks that pop out and fade (heal, hit, magic)."""
    rng = random.Random(seed)
    m = base.material(f"FX / sparkle {color}", color, 0, 9, .4)
    out = []
    for i in range(count):
        o = _cube(coll, f"FX | {name} {i}", m, size * rng.uniform(.6, 1.3))
        d = Vector((rng.uniform(-1, 1), rng.uniform(-1, 1), rng.uniform(-.2, 1))).normalized()
        start = Vector(at)
        end = start + d * spread * rng.uniform(.4, 1) + Vector((0, 0, rise * rng.uniform(.3, 1)))
        delay, L = rng.randint(0, 3), life + rng.randint(-3, 4)
        o.location, o.scale = start, (0, 0, 0)
        o.keyframe_insert("scale", frame=f0 + delay - 1)
        o.keyframe_insert("location", frame=f0 + delay)
        o.rotation_euler = (0, 0, 0)
        o.keyframe_insert("rotation_euler", frame=f0 + delay)
        o.scale = (1, 1, 1)
        o.keyframe_insert("scale", frame=f0 + delay + 2)
        o.location = end
        o.rotation_euler = (rng.uniform(0, 3), rng.uniform(0, 3), rng.uniform(0, 3))
        o.keyframe_insert("location", frame=f0 + delay + L)
        o.keyframe_insert("rotation_euler", frame=f0 + delay + L)
        o.scale = (0, 0, 0)
        o.keyframe_insert("scale", frame=f0 + delay + L)
        out.append(o)
    return out


def smoke_puff(coll, name, at, f0, count=22, seed=3, radius=1.2, life=26):
    """Grey voxel smoke that swells and fades (a creature vanishing, a block breaking)."""
    rng = random.Random(seed)
    shades = [base.material(f"FX / smoke {c}", c, .1, 0, .9) for c in ("e6e3df", "cfcac6", "b9b4b2")]
    out = []
    for i in range(count):
        o = _cube(coll, f"FX | {name} {i}", rng.choice(shades), .3)
        start = Vector(at) + Vector((rng.uniform(-.5, .5), rng.uniform(-.5, .5), rng.uniform(0, 1.8)))
        end = start + Vector((rng.uniform(-1, 1) * radius * .6, rng.uniform(-1, 1) * radius * .6, rng.uniform(.4, 1.1)))
        d, L = rng.randint(0, 4), life + rng.randint(-5, 6)
        o.location, o.scale = start, (0, 0, 0)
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


def dust_ring(coll, name, at, f0, count=12, seed=9, radius=1.0, color="b89c78"):
    """A ring of dust cubes kicked out along the ground (landings, falls, stomps)."""
    rng = random.Random(seed)
    shade = base.material(f"FX / dust {color}", color, .15, 0, .95)
    out = []
    for i in range(count):
        o = _cube(coll, f"FX | {name} {i}", shade, .16)
        a = i / count * math.tau + rng.uniform(-.2, .2)
        start = Vector(at) + Vector((math.cos(a) * .3, math.sin(a) * .3, .08))
        end = Vector(at) + Vector((math.cos(a) * radius, math.sin(a) * radius, rng.uniform(.1, .4)))
        o.location, o.scale = start, (0, 0, 0)
        o.keyframe_insert("scale", frame=f0 - 1)
        o.keyframe_insert("location", frame=f0)
        o.scale = (1.2, 1.2, 1.2)
        o.keyframe_insert("scale", frame=f0 + 3)
        o.location = end
        o.keyframe_insert("location", frame=f0 + 16)
        o.scale = (0, 0, 0)
        o.keyframe_insert("scale", frame=f0 + 18)
        out.append(o)
    return out


def fireflies(coll, center, f0, f1, n=14, seed=21, color="d8ff8a", radius=3.0):
    """Slow drifting emissive specks for night scenes."""
    rng = random.Random(seed)
    m = base.material(f"FX / firefly {color}", color, 0, 12, .5)
    for i in range(n):
        o = _cube(coll, f"FX | firefly {i}", m, .04)
        c = Vector(center) + Vector((rng.uniform(-radius, radius), rng.uniform(-radius, radius), rng.uniform(.4, 2.2)))
        for k, f in enumerate(range(f0, f1 + 1, 24)):
            o.location = c + Vector((math.sin(k * .9 + i) * .35, math.cos(k * .7 + i) * .35, math.sin(k * .5 + i) * .2))
            o.keyframe_insert("location", frame=f)
