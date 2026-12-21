"""The film's sets: Copperbank Village (from the kit) widened into a full valley, a sunset
sky with a square voxel sun, and the player's stone vault."""
import math
import random

import bpy
from mathutils import Vector

from kit import base, exp, Blocks, mat, new_collection

FILM = "The Last Poppy"


def centerline(y):
    return round(1.35 * math.sin((y + 2) * 0.37) + 0.13 * y)


def in_diorama(x, y):
    return -10 <= x <= 10 and -8 <= y <= 9 and abs(x) + abs(y - 1) <= 17


def sky_world(scene):
    w = bpy.data.worlds.new("Sunset sky")
    w.use_nodes = True
    nt = w.node_tree
    for n in list(nt.nodes):
        nt.nodes.remove(n)
    out = nt.nodes.new("ShaderNodeOutputWorld")
    bg = nt.nodes.new("ShaderNodeBackground")
    tc = nt.nodes.new("ShaderNodeTexCoord")
    sep = nt.nodes.new("ShaderNodeSeparateXYZ")
    ramp = nt.nodes.new("ShaderNodeValToRGB")
    mr = nt.nodes.new("ShaderNodeMapRange")
    mr.inputs["From Min"].default_value = -1.0
    mr.inputs["From Max"].default_value = 1.0
    nt.links.new(tc.outputs["Generated"], sep.inputs[0])
    nt.links.new(sep.outputs["Z"], mr.inputs["Value"])
    nt.links.new(mr.outputs["Result"], ramp.inputs["Fac"])
    nt.links.new(ramp.outputs["Color"], bg.inputs["Color"])
    nt.links.new(bg.outputs[0], out.inputs[0])
    els = ramp.color_ramp.elements
    els[0].position, els[1].position = 0.0, 1.0
    stops = [(0.0, "2c2638"), (0.46, "f2a35e"), (0.53, "f08a5a"), (0.64, "b0688a"), (0.85, "4b4a7a"), (1.0, "2b3158")]
    els[0].color = (*base.rgb(stops[0][1]), 1)
    els[1].color = (*base.rgb(stops[-1][1]), 1)
    for pos, col in stops[1:-1]:
        e = els.new(pos)
        e.color = (*base.rgb(col), 1)
    bg.inputs["Strength"].default_value = 0.9
    scene.world = w
    w["ramp"] = ramp.name
    w["bg"] = bg.name
    return w, ramp, bg


def extend_valley(asset):
    """Grass blocks around the diorama so wide shots never see the cutaway."""
    rng = random.Random(41)
    grass = base.swatch("Village / grass", "779847 8ca653 658a47 9ca653 769b58", 0.25)
    clay = base.swatch("Village / loam", "8a6145 9b7051 755944 90684e", 0.30)
    gravel = base.swatch("Village / path", "b08e63 bd9c6b b29c70 a88662", 0.24)
    water = base.swatch("Village / river", "3e9ba3 4fa9ae 489da6 56b1b7 4b9ea8 478f9b", 0.12)
    ripple = mat("Village / bright shallows", "83c6bc", 0.11, 0, .33)
    reeds = base.swatch("Village / reeds", "a7a34f 627b43 7c984c", 0.18)
    blossoms = base.swatch("Village / blossoms", "f5c978 eaa08a f4d8a5 9d8bd0", 0.1)
    pine_colors = base.swatch("Village / canopy", "4b7450 668b54 7a9a56 91a85c", 0.26)
    bark = mat("Village / tree bark", "75513b", 0.32)
    terrain, stream, plants = Blocks(), Blocks(), Blocks()
    heights = {}
    for y in range(-34, 46):
        cl = centerline(y)
        for x in range(-46, 47):
            if in_diorama(x, y):
                continue
            away = abs(x - cl)
            if away <= 1:
                base.earth_column(terrain, x, y, -0.52, rng.choice(gravel), ((0.6, rng.choice(clay)),), bottom=-1.3)
                stream.span(x - .5, x + .5, y - .5, y + .5, -0.52, -0.295, rng.choice(water))
                if rng.random() < .5:
                    stream.box((x + rng.uniform(-.2, .2), y + rng.uniform(-.2, .2), -.289),
                               (rng.uniform(.18, .5), .079, .012), ripple)
                continue
            d = max(abs(x), abs(y - 4) * 0.9)
            # rolling hills further out, kept low near the village
            top = 0
            if d > 13:
                n = (math.sin(x * .31) + math.cos(y * .27) + math.sin((x + y) * .17)) * .5 + (d - 13) * .09
                top = 0.35 * max(0, min(9, round(n * 2.2 + rng.random() * .6)))
            path = (abs(y + 2) <= 1 and 10 < abs(x) <= 30)
            if path:
                top = 0
            heights[x, y] = top
            surf = rng.choice(gravel if path else grass)
            base.earth_column(terrain, x, y, top, surf, ((0.6, rng.choice(clay)), (1.2, rng.choice(clay))),
                              bottom=min(-1.3, top - 1.8))
            if not path and rng.random() < 0.10 and d < 30:
                px, py = x + rng.uniform(-.35, .35), y + rng.uniform(-.35, .35)
                base.flower(plants, px, py, top, rng.uniform(.2, .38), rng.choice(reeds), rng.choice(blossoms))
    # tree belt
    for _ in range(170):
        x, y = rng.randint(-44, 44), rng.randint(-30, 44)
        if in_diorama(x, y) or abs(x - centerline(y)) <= 2 or (abs(y + 2) <= 2 and abs(x) <= 32):
            continue
        if max(abs(x), abs(y - 4)) < 12:
            continue
        base.pine(plants, x, y, heights.get((x, y), 0), rng.uniform(3.6, 5.6), pine_colors, bark, rng)
    terrain.make("Valley | grass blocks", asset)
    stream.make("Valley | river", asset)
    plants.make("Valley | pines and flowers", asset)
    return heights


def extra_cottages(asset):
    rng = random.Random(77)
    roofs = (base.swatch("Village / russet shingles", "a84d3f 97463b ba5e49 c56e52 a15142", 0.24),
             base.swatch("Village / jade shingles", "487f76 5a9983 42776d 6a9e88 4d8879", 0.24),
             base.swatch("Village / slate shingles", "5d6274 535868 6a6e80 4d5262", 0.24))
    # (x, y, w, depth, roof) - doors face -Y
    for i, (x, y, w, d) in enumerate(((13.5, 2.5, 4.2, 3.9), (19.5, 3.0, 4.0, 3.6),
                                       (-13.5, 3.5, 4.0, 3.8), (14.5, -8.0, 3.8, 3.6))):
        base.cottage(asset, f"Valley cottage {i + 1}", x, y, 0, w, d, roofs[i % 3], rng)


SUN_POS = (-210.0, 121.0, 60.0)


def lighting(scene, coll):
    sun = bpy.data.lights.new("Sunset sun", "SUN")
    sun.energy = 3.2
    sun.color = (1.0, 0.62, 0.36)
    sun.angle = math.radians(3)
    so = bpy.data.objects.new("Sunset sun", sun)
    coll.objects.link(so)
    so.location = SUN_POS
    base.aim(so, (0, 0, 0))   # low, from the west-north-west, matching the voxel sun
    fill = bpy.data.lights.new("Sky fill", "SUN")
    fill.energy = 0.55
    fill.color = (0.55, 0.62, 1.0)
    fill.angle = math.radians(40)
    fo = bpy.data.objects.new("Sky fill", fill)
    coll.objects.link(fo)
    fo.rotation_euler = (math.radians(35), 0, math.radians(140))
    return so, fo


def voxel_sun(coll):
    m = base.material("Sky / voxel sun", "ff9a3c", 0, 1.5, .5)
    halo = base.material("Sky / sun halo", "ffb067", 0, 3.5, .5)
    b = Blocks()
    b.box((0, 0, 0), (15, 15, 15), m)
    obj = b.make("Sky | voxel sun", coll)
    obj.visible_shadow = False
    obj.location = SUN_POS
    obj.rotation_euler = (math.radians(20), math.radians(15), 0)
    obj.visible_diffuse = False
    return obj


def vault(coll, origin=Vector((200, 0, 0))):
    """The player's stone vault: torchlit, rows of chests, one open by the far wall."""
    rng = random.Random(5)
    stone = base.swatch("Vault / cobble", "5a5a60 66666b 4e4e55 727277 55555c", .3)
    floor = base.swatch("Vault / floor", "4a4648 57514f 453f41", .28)
    plank = base.swatch("Vault / chest oak", "8a5a34 9b6a3e 7d5230", .22)
    band = mat("Vault / chest iron band", "3a3536", .12, 0, .5)
    latch = mat("Vault / chest latch", "c9c9c0", .1, 0, .35)
    torch_wood = mat("Vault / torch stick", "6b4a2d", .2)
    flame = base.material("Vault / torch flame", "ffb347", 0, 18, .5)
    b = Blocks()
    ox, oy, oz = origin
    W, D, H = 9, 7, 5
    for x in range(-W, W + 1):
        for y in range(-D, D + 1):
            b.span(ox + x - .5, ox + x + .5, oy + y - .5, oy + y + .5, -1, 0, rng.choice(floor))
            b.span(ox + x - .5, ox + x + .5, oy + y - .5, oy + y + .5, H, H + 1, rng.choice(stone))
    for z in range(H):
        for x in range(-W, W + 1):
            for y in (-D - 1, D + 1):
                b.span(ox + x - .5, ox + x + .5, oy + y - .5, oy + y + .5, z, z + 1, rng.choice(stone))
        for y in range(-D, D + 1):
            for x in (-W - 1, W + 1):
                b.span(ox + x - .5, ox + x + .5, oy + y - .5, oy + y + .5, z, z + 1, rng.choice(stone))
    chests = []
    # rows of closed chests along the back and side walls (stacked two high)
    slots = [(x, D - .55, z) for x in range(-W + 1, W, 1) for z in (0, 1)]
    slots += [(W - .55, y, z) for y in range(-D + 2, D - 1, 1) for z in (0, 1)]
    for (x, y, z) in slots:
        cx, cy = ox + x, oy + y
        b.span(cx - .45, cx + .45, cy - .44, cy + .44, z, z + .62, rng.choice(plank))
        b.span(cx - .46, cx + .46, cy - .45, cy + .45, z + .62, z + .9, rng.choice(plank))
        b.span(cx - .46, cx + .46, cy - .45, cy + .45, z + .6, z + .64, band)
        fx = -1 if x != W - .55 else 0
        if y == D - .55:
            b.box((cx, cy - .46, z + .62), (.12, .04, .18), latch)
        else:
            b.box((cx - .46, cy, z + .62), (.04, .12, .18), latch)
    # torches on the walls
    lights = []
    for (x, y) in ((-6, D + .45), (0, D + .45), (6, D + .45), (-W - .45, 0), (W + .45, -3)):
        b.box((ox + x, oy + y - (.25 if abs(y) > D else 0), 2.6), (.12, .12, .55), torch_wood)
        b.box((ox + x, oy + y - (.25 if abs(y) > D else 0), 2.95), (.16, .16, .18), flame)
        L = bpy.data.lights.new(f"Vault torch {x},{y}", "POINT")
        L.energy = 420
        L.color = (1.0, 0.58, 0.25)
        L.shadow_soft_size = .3
        lo = bpy.data.objects.new(L.name, L)
        coll.objects.link(lo)
        lo.location = (ox + x, oy + y - (.6 if abs(y) > D else 0) * (1 if y > 0 else -1), 3.1)
        lights.append(lo)
    obj = b.make("Vault | stone room and chests", coll)
    return obj, lights


def hero_chest(coll, at):
    """The open chest: body, hinged lid, overflowing iron."""
    plank = base.swatch("Vault / chest oak", "8a5a34 9b6a3e 7d5230", .22)
    band = mat("Vault / chest iron band", "3a3536", .12, 0, .5)
    latch = mat("Vault / chest latch", "c9c9c0", .1, 0, .35)
    iron = mat("Props / ingot iron", "d6d8d4", .10, 0, .32)
    edge = mat("Props / ingot shade", "9a9d9a", .1, 0, .4)
    x, y, z = at
    body = Blocks()
    body.span(-.5, .5, -.48, .48, 0, .66, plank[0])
    body.span(-.5, .5, -.48, .48, .3, .34, band)
    body.span(-.42, .42, -.40, .40, .63, .67, mat("Vault / chest inside", "3a2417", .2))
    bo = body.make("Vault | hero chest", coll)
    bo.location = at
    lid = Blocks()
    lid.span(-.51, .51, -.97, -.01, 0, .3, plank[1])   # hinge at local y=0 (back edge)
    lid.span(-.51, .51, -.98, -.02, -.02, .02, band)
    lid.box((0, -.99, .06), (.14, .05, .2), latch)
    lo = lid.make("Vault | hero chest lid", coll)
    lo.location = (x, y + .49, z + .66)
    # overflowing iron heap (inside + spilling over the front)
    rng = random.Random(3)
    heap = Blocks()
    for i in range(70):
        u, v = rng.uniform(-.38, .38), rng.uniform(-.36, .36)
        h = .62 + .32 * (1 - (abs(u) / .4) ** 2) * (1 - (abs(v) / .4) ** 2) + rng.uniform(-.03, .06)
        heap.box((u, v, h), (.30, .14, .09), rng.choice((iron, edge, iron)))
    for i in range(14):
        heap.box((rng.uniform(-.6, .6), rng.uniform(-.85, -.5), rng.uniform(.03, .09)), (.30, .14, .09), iron)
    ho = heap.make("Vault | iron heap", coll)
    ho.location = at
    return bo, lo, ho


def night_system(scene, coll, ramp, bg):
    """Second (night) sky ramp blended in by a keyed factor, a moon light and a star dome."""
    nt = scene.world.node_tree
    night = nt.nodes.new("ShaderNodeValToRGB")
    night.label = "night ramp"
    mr = next(n for n in nt.nodes if n.type == "MAP_RANGE")
    nt.links.new(mr.outputs["Result"], night.inputs["Fac"])
    els = night.color_ramp.elements
    stops = [(0.0, "0b0b14"), (0.48, "1b2340"), (0.55, "23305a"), (0.7, "141c3a"), (1.0, "080a18")]
    els[0].position, els[0].color = 0.0, (*base.rgb(stops[0][1]), 1)
    els[1].position, els[1].color = 1.0, (*base.rgb(stops[-1][1]), 1)
    for p, c in stops[1:-1]:
        e = els.new(p)
        e.color = (*base.rgb(c), 1)
    mix = nt.nodes.new("ShaderNodeMix")
    mix.data_type = "RGBA"
    nt.links.new(ramp.outputs["Color"], mix.inputs["A"])
    nt.links.new(night.outputs["Color"], mix.inputs["B"])
    nt.links.new(mix.outputs["Result"], bg.inputs["Color"])
    moon = bpy.data.lights.new("Moonlight", "SUN")
    moon.energy = 0.0
    moon.color = (0.55, 0.68, 1.0)
    moon.angle = math.radians(2)
    mo = bpy.data.objects.new("Moonlight", moon)
    coll.objects.link(mo)
    mo.rotation_euler = (math.radians(40), 0, math.radians(150))
    rng = random.Random(99)
    star = base.material("Sky / stars", "f4f1ff", 0, 0.0, .5)
    b = Blocks()
    for i in range(420):
        az = rng.uniform(0, math.tau)
        el = math.radians(rng.uniform(12, 85))
        r = 240
        s = rng.uniform(.25, .7)
        b.box((r * math.cos(el) * math.cos(az), r * math.cos(el) * math.sin(az), r * math.sin(el)), (s, s, s), star)
    stars = b.make("Sky | stars", coll)
    stars.visible_shadow = False
    stars.visible_diffuse = False
    return mix, moon, star


def key_sky(frame, mix, bg, sun, fill, moon, star, vsun, night, sun_e, sky_s, moon_e, star_e, sun_z):
    s = mix.inputs["Factor"]
    s.default_value = night
    s.keyframe_insert("default_value", frame=frame)
    bg.inputs["Strength"].default_value = sky_s
    bg.inputs["Strength"].keyframe_insert("default_value", frame=frame)
    sun.data.energy = sun_e
    sun.data.keyframe_insert("energy", frame=frame)
    fill.data.energy = 0.55 * (1 - night) + 0.15 * night
    fill.data.keyframe_insert("energy", frame=frame)
    moon.energy = moon_e
    moon.keyframe_insert("energy", frame=frame)
    sock = star.node_tree.nodes.get("Principled BSDF").inputs["Emission Strength"]
    sock.default_value = star_e
    sock.keyframe_insert("default_value", frame=frame)
    vsun.location.z = sun_z
    vsun.keyframe_insert("location", frame=frame)
