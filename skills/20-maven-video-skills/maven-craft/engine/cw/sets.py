"""Locations from the kit, as film sets, plus the lighting looks the two films used.

Keys: village (Copperbank Village), cavern (Glassroot Cavern), ridge (Cinderwatch Ridge),
      frostbell (Frostbell Station), archive (Sunken Archive), or a custom builder
      (`film.set("vault", builder="my_sets.vault")`: def vault(film) -> scene).

Each set is its own Blender scene (as in The Relay), so a film can cut between locations; one scene can
also hold several sets far apart (as The Last Poppy's vault sat at x=200 in the village scene).

Lighting (`light=`):
  kit     the set's own sun/bounce lights and flat sky (The Relay: late-morning village, violet cavern,
          ash-and-copper ridge)
  sunset  warm low sun from the west, cool sky fill, a gradient sky with a square voxel sun (Poppy)
  night   blue night ramp, moonlight, star dome (Poppy's ending); use key_sky() to go sunset -> night
  none    nothing: bring your own
"""
import math
import random

import bpy
from mathutils import Vector

from .kitlib import base, exp, Blocks, mat, new_collection

SETS = {
    "village": ("Copperbank Village", base.village, exp.waterworks),
    "cavern": ("Glassroot Cavern", base.cavern, exp.cavern_dressing),
    "ridge": ("Cinderwatch Ridge", base.ridge, exp.ridge_dressing),
    "frostbell": ("Frostbell Station", exp.frostbell, None),
    "archive": ("Sunken Archive", exp.archive, None),
}
SUN_POS = (-210.0, 121.0, 60.0)


class Set:
    def __init__(self, key, scene, asset, studio=None):
        self.key, self.scene, self.asset, self.studio = key, scene, asset, studio
        self.title = asset.name if asset else key
        self.marks = {}
        self.sky = None
        self.cast = None          # None = every character is linked; else the names used here

    def mark(self, name):
        """Actor mark position (Entry / Destination from the Expanded Kit)."""
        return self.marks[name]

    def ground_names(self):
        return {o.name for o in self.asset.all_objects} if self.asset else set()


def build(key, light="kit", keep_floor=True, extend=False):
    title, builder, dress = SETS[key]
    scene = builder()
    asset = scene.collection.children[title]
    studio = scene.collection.children.get(f"{title} | Cameras and lights")
    if dress:
        dress(scene)
    s = Set(key, scene, asset, studio)
    for name, pos in zip(("Entry", "Destination"), exp.STAGING.get(title, ())):
        s.marks[name] = Vector(pos)
    if studio:
        for o in list(studio.objects):
            if o.type == "CAMERA":
                bpy.data.objects.remove(o)
            elif o.type == "LIGHT" and light != "kit":
                bpy.data.objects.remove(o)
            elif o.type == "MESH" and not keep_floor:
                bpy.data.objects.remove(o)
    if extend and key == "village":
        village_extend(asset)
    fx = new_collection(scene.collection, f"{title} | film lights")
    if light == "sunset":
        s.sky = sunset(scene, fx)
    elif light == "night":
        s.sky = sunset(scene, fx)
        key_sky(1, s.sky, night=1.0, sun_e=0.0, sky_s=.5, moon_e=2.8, star_e=3.0, sun_z=-14)
    return s


# ---------------------------------------------------------------- sunset / night sky (The Last Poppy)
def sky_world(scene, stops=None, strength=0.9):
    w = bpy.data.worlds.new(f"{scene.name} sky")
    w.use_nodes = True
    nt = w.node_tree
    for n in list(nt.nodes):
        nt.nodes.remove(n)
    out, bg = nt.nodes.new("ShaderNodeOutputWorld"), nt.nodes.new("ShaderNodeBackground")
    tc, sep = nt.nodes.new("ShaderNodeTexCoord"), nt.nodes.new("ShaderNodeSeparateXYZ")
    ramp, mr = nt.nodes.new("ShaderNodeValToRGB"), nt.nodes.new("ShaderNodeMapRange")
    mr.inputs["From Min"].default_value, mr.inputs["From Max"].default_value = -1.0, 1.0
    nt.links.new(tc.outputs["Generated"], sep.inputs[0])
    nt.links.new(sep.outputs["Z"], mr.inputs["Value"])
    nt.links.new(mr.outputs["Result"], ramp.inputs["Fac"])
    nt.links.new(ramp.outputs["Color"], bg.inputs["Color"])
    nt.links.new(bg.outputs[0], out.inputs[0])
    stops = stops or [(0.0, "2c2638"), (0.46, "f2a35e"), (0.53, "f08a5a"), (0.64, "b0688a"), (0.85, "4b4a7a"), (1.0, "2b3158")]
    _ramp(ramp, stops)
    bg.inputs["Strength"].default_value = strength
    scene.world = w
    return w, ramp, bg, mr


def _ramp(ramp, stops):
    els = ramp.color_ramp.elements
    els[0].position, els[0].color = 0.0, (*base.rgb(stops[0][1]), 1)
    els[1].position, els[1].color = 1.0, (*base.rgb(stops[-1][1]), 1)
    for pos, col in stops[1:-1]:
        e = els.new(pos)
        e.color = (*base.rgb(col), 1)


def sunset(scene, coll):
    """Poppy's look: low warm sun from the west-north-west matching a square voxel sun, a cool sky fill,
    a gradient sky, plus a night ramp / moon / star dome ready to blend in with key_sky()."""
    sun = bpy.data.lights.new("Sunset sun", "SUN")
    sun.energy, sun.color, sun.angle = 3.2, (1.0, 0.62, 0.36), math.radians(3)
    so = bpy.data.objects.new("Sunset sun", sun)
    coll.objects.link(so)
    so.location = SUN_POS
    base.aim(so, (0, 0, 0))
    fill = bpy.data.lights.new("Sky fill", "SUN")
    fill.energy, fill.color, fill.angle = 0.55, (0.55, 0.62, 1.0), math.radians(40)
    fo = bpy.data.objects.new("Sky fill", fill)
    coll.objects.link(fo)
    fo.rotation_euler = (math.radians(35), 0, math.radians(140))
    w, ramp, bg, mr = sky_world(scene)
    # the voxel sun (not seen by diffuse rays, casts no shadow)
    b = Blocks()
    b.box((0, 0, 0), (15, 15, 15), base.material("Sky / voxel sun", "ff9a3c", 0, 1.5, .5))
    vsun = b.make("Sky | voxel sun", coll)
    vsun.visible_shadow = vsun.visible_diffuse = False
    vsun.location = SUN_POS
    vsun.rotation_euler = (math.radians(20), math.radians(15), 0)
    # night: second ramp mixed in by a keyed factor, moonlight, star dome
    nt = w.node_tree
    night = nt.nodes.new("ShaderNodeValToRGB")
    nt.links.new(mr.outputs["Result"], night.inputs["Fac"])
    _ramp(night, [(0.0, "0b0b14"), (0.48, "1b2340"), (0.55, "23305a"), (0.7, "141c3a"), (1.0, "080a18")])
    mix = nt.nodes.new("ShaderNodeMix")
    mix.data_type = "RGBA"
    nt.links.new(ramp.outputs["Color"], mix.inputs["A"])
    nt.links.new(night.outputs["Color"], mix.inputs["B"])
    nt.links.new(mix.outputs["Result"], bg.inputs["Color"])
    moon = bpy.data.lights.new("Moonlight", "SUN")
    moon.energy, moon.color, moon.angle = 0.0, (0.55, 0.68, 1.0), math.radians(2)
    mo = bpy.data.objects.new("Moonlight", moon)
    coll.objects.link(mo)
    mo.rotation_euler = (math.radians(40), 0, math.radians(150))
    rng = random.Random(99)
    star = base.material("Sky / stars", "f4f1ff", 0, 0.0, .5)
    sb = Blocks()
    for _ in range(420):
        az, el, s = rng.uniform(0, math.tau), math.radians(rng.uniform(12, 85)), rng.uniform(.25, .7)
        sb.box((240 * math.cos(el) * math.cos(az), 240 * math.cos(el) * math.sin(az), 240 * math.sin(el)), (s, s, s), star)
    stars = sb.make("Sky | stars", coll)
    stars.visible_shadow = stars.visible_diffuse = False
    return dict(mix=mix, bg=bg, sun=sun, fill=fill, moon=moon, star=star, vsun=vsun)


def key_sky(frame, k, night, sun_e, sky_s, moon_e, star_e, sun_z):
    """One key of the day->night timeline. Poppy's ramp (frames at 24 fps):
    0 s (0, 3.2, .9, 0, 0, 66) -> 60 s (0, 2.9, .85, 0, 0, 58) -> 110 s (.08, 2.4, .78, 0, 0, 48)
    -> 121 s (.30, 1.5, .62, .05, 0, 30) -> 136 s (.40, 1.1, .55, .08, 0, 22) -> 143 s (.96, 0, .5, 2.6, 2.5, -10)
    -> 152 s (1, 0, .5, 2.8, 3.0, -14).  The sun SETS: its voxel cube sinks (sun_z) as the light drops."""
    s = k["mix"].inputs["Factor"]
    s.default_value = night
    s.keyframe_insert("default_value", frame=frame)
    k["bg"].inputs["Strength"].default_value = sky_s
    k["bg"].inputs["Strength"].keyframe_insert("default_value", frame=frame)
    k["sun"].energy = sun_e
    k["sun"].keyframe_insert("energy", frame=frame)
    k["fill"].energy = 0.55 * (1 - night) + 0.15 * night
    k["fill"].keyframe_insert("energy", frame=frame)
    k["moon"].energy = moon_e
    k["moon"].keyframe_insert("energy", frame=frame)
    sock = k["star"].node_tree.nodes.get("Principled BSDF").inputs["Emission Strength"]
    sock.default_value = star_e
    sock.keyframe_insert("default_value", frame=frame)
    k["vsun"].location.z = sun_z
    k["vsun"].keyframe_insert("location", frame=frame)


def torch(coll, name, pos, energy=420, color=(1.0, 0.58, 0.25), radius=.3):
    """A warm point light for interiors (Poppy's vault used five at 420 W)."""
    L = bpy.data.lights.new(name, "POINT")
    L.energy, L.color, L.shadow_soft_size = energy, color, radius
    o = bpy.data.objects.new(name, L)
    coll.objects.link(o)
    o.location = pos
    return o


# ---------------------------------------------------------------- village valley (wide shots)
def _centerline(y):
    return round(1.35 * math.sin((y + 2) * 0.37) + 0.13 * y)


def _in_diorama(x, y):
    return -10 <= x <= 10 and -8 <= y <= 9 and abs(x) + abs(y - 1) <= 17


def village_extend(asset, cottages=True):
    """Grass blocks, river, rolling hills and a pine belt around Copperbank Village so wide shots never
    see the diorama's cutaway edge (Poppy's establishing and travel shots), plus four more cottages."""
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
        cl = _centerline(y)
        for x in range(-46, 47):
            if _in_diorama(x, y):
                continue
            if abs(x - cl) <= 1:
                base.earth_column(terrain, x, y, -0.52, rng.choice(gravel), ((0.6, rng.choice(clay)),), bottom=-1.3)
                stream.span(x - .5, x + .5, y - .5, y + .5, -0.52, -0.295, rng.choice(water))
                if rng.random() < .5:
                    stream.box((x + rng.uniform(-.2, .2), y + rng.uniform(-.2, .2), -.289),
                               (rng.uniform(.18, .5), .079, .012), ripple)
                continue
            d = max(abs(x), abs(y - 4) * 0.9)
            top = 0
            if d > 13:
                n = (math.sin(x * .31) + math.cos(y * .27) + math.sin((x + y) * .17)) * .5 + (d - 13) * .09
                top = 0.35 * max(0, min(9, round(n * 2.2 + rng.random() * .6)))
            path = (abs(y + 2) <= 1 and 10 < abs(x) <= 30)
            if path:
                top = 0
            heights[x, y] = top
            base.earth_column(terrain, x, y, top, rng.choice(gravel if path else grass),
                              ((0.6, rng.choice(clay)), (1.2, rng.choice(clay))), bottom=min(-1.3, top - 1.8))
            if not path and rng.random() < 0.10 and d < 30:
                base.flower(plants, x + rng.uniform(-.35, .35), y + rng.uniform(-.35, .35), top,
                            rng.uniform(.2, .38), rng.choice(reeds), rng.choice(blossoms))
    for _ in range(170):
        x, y = rng.randint(-44, 44), rng.randint(-30, 44)
        if _in_diorama(x, y) or abs(x - _centerline(y)) <= 2 or (abs(y + 2) <= 2 and abs(x) <= 32):
            continue
        if max(abs(x), abs(y - 4)) < 12:
            continue
        base.pine(plants, x, y, heights.get((x, y), 0), rng.uniform(3.6, 5.6), pine_colors, bark, rng)
    terrain.make("Valley | grass blocks", asset)
    stream.make("Valley | river", asset)
    plants.make("Valley | pines and flowers", asset)
    if cottages:
        roofs = (base.swatch("Village / russet shingles", "a84d3f 97463b ba5e49 c56e52 a15142", 0.24),
                 base.swatch("Village / jade shingles", "487f76 5a9983 42776d 6a9e88 4d8879", 0.24),
                 base.swatch("Village / slate shingles", "5d6274 535868 6a6e80 4d5262", 0.24))
        for i, (x, y, w, d) in enumerate(((13.5, 2.5, 4.2, 3.9), (19.5, 3.0, 4.0, 3.6),
                                           (-13.5, 3.5, 4.0, 3.8), (14.5, -8.0, 3.8, 3.6))):
            base.cottage(asset, f"Valley cottage {i + 1}", x, y, 0, w, d, roofs[i % 3], rng)
    return heights
