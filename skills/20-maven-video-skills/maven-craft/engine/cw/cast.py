"""Characters: build any kit character, duplicate it under a new name with its own rig,
recolour it, add costume pieces, or define a brand-new character from data.

Spec (one entry of a film's cast.json, or a dict passed to film.cast(name, spec)):

    {}                                         the roster character itself (name = roster name)
    {"from": "Vale"}                           a roster character under a new name (independent rig)
    {"from": "Vale", "recolor": {"jacket": "a33c3c", "trim": "f2d27a"},
     "scale": 1.1, "pieces": [...], "hide": ["Hand prop"], "role": "Ridge courier"}
    {"from": "custom", "role": "...", "colors": {...}, "dims": [w, d, h], ...}   (see custom())
    {"from": "extra:golem"}                    The Last Poppy cast: extra:lia, extra:player, extra:golem
    {"from": "python:my_cast.build_smith"}     your own builder in the project folder:
                                               def build_smith(parent, name, spec) -> Toon

Pieces are voxel boxes in the character's raw units (the kit's unscaled body: feet at z=0,
head top ~3.6, front face at y=-0.54, +x = the character's left):
    {"at": [x, y, z], "size": [w, d, h], "mat": "jacket" | "hex:7a5c3e" | "<material name>", "bone": "Torso"}
"""
import importlib
import math

import bpy

from .kitlib import base, exp, mon, Blocks, mat, CAST_SCALE

FOUNDERS = {s[0]: s for s in base.CAST}
EXPANDED = {s[0]: s for s in (*exp.EXPEDITION, *exp.ARTISANS)}
VILLAINS = {s[0]: s for s in exp.VILLAINS}
MONSTERS = {s[0]: (s, build, desc) for s, (build, desc) in zip(mon.ROSTER, mon.DESIGNS)}
EXTRAS = ("lia", "player", "golem")
COLOR_KEYS = ("skin", "hair", "jacket", "trim", "trousers", "boots")


def roster():
    """Every buildable name, grouped."""
    return {"founders": list(FOUNDERS), "expedition+artisans": list(EXPANDED),
            "villains": list(VILLAINS), "monsters": list(MONSTERS),
            "extras (The Last Poppy)": [f"extra:{e}" for e in EXTRAS]}


class Toon:
    """A built character: its rig, collection, stretch (raw->world scale) and named parts."""

    def __init__(self, name, rig, group, st=(CAST_SCALE,) * 3, kind="human"):
        self.name, self.rig, self.group, self.st, self.kind = name, rig, group, tuple(st), kind
        self.parts = {o.name.split(" | ", 1)[-1]: o for o in group.objects if o.type == "MESH"}
        self.rest = {pb.name: tuple(round(math.degrees(a), 2) for a in pb.rotation_euler)
                     for pb in rig.pose.bones}
        self.bones = [pb.name for pb in rig.pose.bones]

    @property
    def scale(self):
        return self.rig.scale[0]

    def raw_to_world_z(self, z):
        return z * self.st[2] * self.scale

    @property
    def eye_z(self):
        """Approximate eye height above the feet in world units (for camera targets)."""
        b = self.rig.data.bones.get("Head")
        if b is None:
            return 1.6 * self.scale
        return (b.head_local.z * .35 + b.tail_local.z * .65) * self.scale

    def __repr__(self):
        return f"<Toon {self.name} ({self.kind}) bones={self.bones}>"


# ---------------------------------------------------------------- builders
def _rig_in(group):
    return next(o for o in group.all_objects if o.type == "ARMATURE")


def _rename(group, rig, old, new, role=None):
    """Rename a freshly built character so a second copy never collides with the first."""
    if old == new and role is None:
        return
    role = role or group.name.split(" - ", 1)[-1]
    group.name = f"{new} - {role}"
    for o in list(group.objects):
        if o.name.startswith(old + " |") or o.name.split(".")[0].startswith(old + " |"):
            o.name = new + o.name[len(old):].split(".00")[0]
    rig.data.name = f"{new} skeleton"
    if rig.get("Role") is not None and role:
        rig["Role"] = role


def _roster(parent, name):
    if name in FOUNDERS:
        group = base.make_character(parent, FOUNDERS[name], 0, 0)
        return group, _rig_in(group), (CAST_SCALE * (1.15 if name == "Pip" else 1),
                                       CAST_SCALE * (1.12 if name == "Pip" else 1),
                                       CAST_SCALE * (.82 if name == "Pip" else 1)), "founder"
    if name in EXPANDED or name in VILLAINS:
        villain = name in VILLAINS
        c = exp.Character((EXPANDED.get(name) or VILLAINS[name]), parent, 0, 0, villain)
        exp.COSTUMES[name](c)
        c.close()
        return c.group, c.rig, c.stretch, "villain" if villain else "human"
    if name in MONSTERS:
        spec, build, desc = MONSTERS[name]
        c = mon.Creature(base, parent, spec, desc)
        build(c)
        rig = _rig_in(c.collection)          # never look up by name: a second copy is "Ironmaw | Rig.001"
        rig.location = (0, 0, 0)
        rig.rotation_euler = (0, 0, 0)
        c.collection.instance_offset = (0, 0, 0)
        return c.collection, rig, (1, 1, 1), "monster"
    raise KeyError(f"{name!r} is not in the Copperwild roster: {roster()}")


def build(parent, name, spec=None, project_dir=None):
    """Build a character into collection `parent` and return a Toon."""
    spec = dict(spec or {})
    src = spec.get("from", name)
    if src == "custom":
        t = custom(parent, name, spec)
    elif src.startswith("extra:"):
        from . import extras
        t = getattr(extras, f"build_{src.split(':', 1)[1]}")(parent, name)
    elif src.startswith("python:"):
        mod, fn = src.split(":", 1)[1].rsplit(".", 1)
        if project_dir and str(project_dir) not in __import__("sys").path:
            __import__("sys").path.insert(0, str(project_dir))
        t = getattr(importlib.import_module(mod), fn)(parent, name, spec)
    else:
        group, rig, st, kind = _roster(parent, src)
        _rename(group, rig, src, name, spec.get("role"))
        rig.location = (0, 0, 0)
        rig.rotation_euler = (0, 0, 0)
        group.instance_offset = (0, 0, 0)
        t = Toon(name, rig, group, st, kind)
    if spec.get("scale"):
        t.rig.scale = (spec["scale"],) * 3
    if spec.get("pieces"):                    # before recolor, so pieces in "trim" follow a recoloured trim
        add_pieces(t, spec["pieces"], label=spec.get("pieces_name", "Costume extra"))
    if spec.get("recolor"):
        recolor(t, spec["recolor"])
    for part in spec.get("hide", []):
        hide_part(t, part)
    t.rest = {pb.name: tuple(round(math.degrees(a), 2) for a in pb.rotation_euler) for pb in t.rig.pose.bones}
    return t


def custom(parent, name, spec):
    """A new humanoid from data, on the expansion's Character body.

    keys: role, colors {skin hair jacket trim trousers boots: hex}, dims [w, d, h] (1 = kit size),
          mouth (0.13), brow (0), eyes (hex for plain glowing eyes instead of whites/pupils),
          hair {"bangs": [[x, z, width], ...], "back": true}, collar "trim", belt ["boots", "trim"],
          pack ["trim", "boots"], pieces [...], held {"name", "side": "R", "pieces": [...]}, reach [L, R] degrees
    """
    cols = spec.get("colors", {})
    default = dict(zip(COLOR_KEYS, ("c98f6e", "4a3328", "4f7a9a", "e8d6a8", "4d5563", "5b3f30")))
    codes = " ".join(cols.get(k, default[k]).lstrip("#") for k in COLOR_KEYS)
    c = exp.Character((name, spec.get("role", "Character"), codes, tuple(spec.get("dims", (1, 1, 1)))),
                      parent, 0, 0, bool(spec.get("villain")))
    eyes = spec.get("eyes")
    c.uniform(mouth=spec.get("mouth", .13), brow=spec.get("brow", 0),
              skin_detail=eyes is None, eyes=mat(f"Cast / {name} / eyes", eyes, 0, 2.5) if eyes else None)
    named = {"skin": c.skin, "hair": c.hair, "jacket": c.coat, "coat": c.coat, "trim": c.accent,
             "trousers": c.pants, "pants": c.pants, "boots": c.shoes}
    if "hair" in spec:
        h = spec["hair"]
        c.hairline([tuple(b) for b in h.get("bangs", [])], back=h.get("back", True))
    if spec.get("collar"):
        c.collar(named.get(spec["collar"], c.accent))
    if spec.get("belt"):
        a, b = spec["belt"]
        c.belt(named.get(a, c.shoes), named.get(b, c.accent))
    if spec.get("pack"):
        a, b = spec["pack"]
        c.pack(named.get(a, c.accent), named.get(b, c.shoes))
    for p in spec.get("pieces", []):
        c.costume.box(tuple(p["at"]), tuple(p["size"]), _piece_mat(name, p.get("mat", "trim"), named), p.get("bone", "Torso"))
    held = spec.get("held")
    if held:
        bone, x = c.held(held.get("name", "Hand prop"), held.get("side", "R"))
        for p in held.get("pieces", []):
            at = list(p["at"])
            if p.get("relative_to_hand", True):
                at[0] += x
            c.prop.box(tuple(at), tuple(p["size"]), _piece_mat(name, p.get("mat", "trim"), named), bone)
    if spec.get("reach"):
        c.reach = tuple(spec["reach"])
    c.close()
    t = Toon(name, c.rig, c.group, c.stretch, "custom")
    return t


def _piece_mat(owner, key, named=None, pool=()):
    """'jacket'-style colour key, 'hex:rrggbb' / '#rrggbb', an exact material name, or any word that
    appears in one of the character's material names ('trim', 'boots', 'helmet')."""
    named = named or {}
    if key in named:
        return named[key]
    if key.startswith("hex:") or key.startswith("#"):
        code = key.split(":", 1)[-1].lstrip("#")
        return mat(f"Cast / {owner} / {code}", code, .18)
    m = bpy.data.materials.get(key)
    if m:
        return m
    for m in pool:
        if key.lower() in m.name.lower():
            return m
    raise KeyError(f"piece material {key!r}: use a colour key, 'hex:rrggbb' or a word from {[m.name for m in pool]}")


def add_pieces(t, pieces, label="Costume extra"):
    """Extra voxel boxes (hats, armour, sashes, packs...) skinned to the toon's bones."""
    pool = [m for o in t.group.objects if o.type == "MESH" for m in o.data.materials if m]
    b = Blocks(t.st)
    for p in pieces:
        b.box(tuple(p["at"]), tuple(p["size"]), _piece_mat(t.name, p.get("mat", "hex:888888"), pool=pool), p.get("bone", "Torso"))
    o = b.make(f"{t.name} | {label}", t.group, t.rig)
    t.parts[label] = o
    return o


def hide_part(t, suffix):
    """Remove a part from renders for good (e.g. a roster character's hand prop)."""
    for o in t.group.objects:
        if o.type == "MESH" and o.name.split(" | ", 1)[-1].startswith(suffix):
            o.hide_render = True
            o.hide_viewport = True


def materials(t):
    """Material names on this character (what recolor keys match against)."""
    out = []
    for o in t.group.objects:
        if o.type == "MESH":
            out += [m.name for m in o.data.materials if m and m.name not in out]
    return out


def _set_color(m, code):
    rgb = base.rgb(code.lstrip("#"))
    nt = m.node_tree
    bsdf = nt.nodes.get("Principled BSDF")
    old = tuple(bsdf.inputs["Base Color"].default_value)[:3]
    bsdf.inputs["Base Color"].default_value = (*rgb, 1)
    m.diffuse_color = (*rgb, 1)
    if bsdf.inputs["Emission Strength"].default_value > 0:
        bsdf.inputs["Emission Color"].default_value = (*rgb, 1)
    for n in nt.nodes:
        if n.type == "VALTORGB":
            for e in n.color_ramp.elements:
                gain = (e.color[0] / old[0]) if old[0] > 1e-4 else 1.0
                e.color = (*[c * gain for c in rgb], 1)


def recolor(t, mapping):
    """mapping {key: hex}: every material on the toon whose name contains `key` (case-insensitive)
    gets its own copy in the new colour, so other characters keep theirs."""
    done = {}
    for o in t.group.objects:
        if o.type != "MESH":
            continue
        me = o.data
        for i, m in enumerate(me.materials):
            if not m:
                continue
            for key, code in mapping.items():
                if key.lower() in m.name.lower():
                    if m.name not in done:
                        nm = m.copy()
                        nm.name = f"{t.name} / {m.name.split('/')[-1].strip()} ({code.lstrip('#')})"
                        _set_color(nm, code)
                        done[m.name] = nm
                    me.materials[i] = done[m.name]
                    break
    return list(done)


def make_rig(group, name, stretch, bones):
    """A custom armature (for creatures that are not the 7-bone humanoid).
    bones: [(name, head_xyz, tail_xyz, parent_or_None), ...] in raw units; scaled by stretch."""
    data = bpy.data.armatures.new(f"{name} skeleton")
    rig = bpy.data.objects.new(f"{name} | Rig", data)
    group.objects.link(rig)
    data.display_type = "STICK"
    rig.show_in_front = True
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


STD_BONES = (
    ("Root", (0, 0, 0.03), (0, 0, 0.37), None),
    ("Torso", (0, 0, 1.54), (0, 0, 2.53), "Root"),
    ("Head", (0, 0, 2.55), (0, 0, 3.38), "Torso"),
    ("Arm.L", (0.69, 0, 2.43), (0.69, 0, 1.56), "Torso"),
    ("Arm.R", (-0.69, 0, 2.43), (-0.69, 0, 1.56), "Torso"),
    ("Leg.L", (0.25, 0, 1.48), (0.25, 0, 0.26), "Root"),
    ("Leg.R", (-0.25, 0, 1.48), (-0.25, 0, 0.26), "Root"),
)
