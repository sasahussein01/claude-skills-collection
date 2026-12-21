import math
import random
import sys
from pathlib import Path

import bpy
from mathutils import Vector


ROOT = Path(__file__).resolve().parent
PREVIEWS = ROOT / "previews"
PALETTES = {}
CORNERS = ((-1, -1, -1), (1, -1, -1), (1, 1, -1), (-1, 1, -1),
           (-1, -1, 1), (1, -1, 1), (1, 1, 1), (-1, 1, 1))
FACES = ((0, 3, 2, 1), (4, 5, 6, 7), (0, 1, 5, 4),
         (1, 2, 6, 5), (2, 3, 7, 6), (3, 0, 4, 7))


def rgb(code):
    channels = [int(code[i:i + 2], 16) / 255 for i in (0, 2, 4)]
    return tuple(c / 12.92 if c <= 0.04045 else ((c + 0.055) / 1.055) ** 2.4
                 for c in channels)


def material(name, color, variation=0, emission=0, roughness=0.82):
    if name in PALETTES:
        return PALETTES[name]
    base = rgb(color)
    mat = bpy.data.materials.new(name)
    mat.diffuse_color = (*base, 1)
    mat.use_nodes = True
    nodes = mat.node_tree.nodes
    links = mat.node_tree.links
    shader = nodes.get("Principled BSDF")
    shader.inputs["Base Color"].default_value = (*base, 1)
    shader.inputs["Roughness"].default_value = roughness
    if emission:
        shader.inputs["Emission Color"].default_value = (*base, 1)
        shader.inputs["Emission Strength"].default_value = emission
    if variation:
        uv = nodes.new("ShaderNodeTexCoord")
        uv.location = (-730, 100)
        scale = nodes.new("ShaderNodeVectorMath")
        scale.operation = "SCALE"
        scale.inputs["Scale"].default_value = 10
        scale.location = (-550, 100)
        quantize = nodes.new("ShaderNodeVectorMath")
        quantize.operation = "FLOOR"
        quantize.location = (-360, 100)
        pixel = nodes.new("ShaderNodeTexWhiteNoise")
        pixel.noise_dimensions = "2D"
        pixel.location = (-175, 100)
        # The 2D white noise socket ignores Z. The UVs keep this pattern fixed to the mesh.
        ramp = nodes.new("ShaderNodeValToRGB")
        ramp.location = (10, 140)
        for point, gain in zip(ramp.color_ramp.elements, (1 - variation, 1 + variation)):
            point.color = (*[c * gain for c in base], 1)
        shader.location = (285, 100)
        nodes.get("Material Output").location = (570, 100)
        links.new(uv.outputs["UV"], scale.inputs[0])
        links.new(scale.outputs["Vector"], quantize.inputs[0])
        links.new(quantize.outputs["Vector"], pixel.inputs["Vector"])
        links.new(pixel.outputs["Value"], ramp.inputs["Fac"])
        links.new(ramp.outputs["Color"], shader.inputs["Base Color"])
    PALETTES[name] = mat
    return mat


def swatch(name, colors, variation=0.19):
    return [material(f"{name} / {i + 1}", code, variation) for i, code in enumerate(colors.split())]


class Blocks:
    def __init__(self, stretch=(1, 1, 1)):
        self.stretch = stretch
        self.vertices = []
        self.faces = []
        self.face_materials = []
        self.uv = []
        self.bones = {}

    def box(self, center, size, mat, bone=None):
        first = len(self.vertices)
        corners = [
            tuple((c + offset * width / 2) * scale
                  for c, offset, width, scale in zip(center, corner, size, self.stretch))
            for corner in CORNERS
        ]
        self.vertices.extend(corners)
        for face, (u, v) in zip(FACES, ((0, 1), (0, 1), (0, 2), (1, 2), (0, 2), (1, 2))):
            self.faces.append(tuple(first + corner for corner in face))
            self.face_materials.append(mat)
            self.uv.extend((corners[corner][u], corners[corner][v]) for corner in face)
        if bone:
            self.bones.setdefault(bone, []).extend(range(first, first + 8))

    def span(self, x0, x1, y0, y1, z0, z1, mat, bone=None):
        self.box(((x0 + x1) / 2, (y0 + y1) / 2, (z0 + z1) / 2),
                 (x1 - x0, y1 - y0, z1 - z0), mat, bone)

    def make(self, name, collection, rig=None):
        mesh = bpy.data.meshes.new(name)
        mesh.from_pydata(self.vertices, [], self.faces)
        mesh.update()
        uv = mesh.uv_layers.new(name="Block UV")
        uv.uv.foreach_set("vector", [component for point in self.uv for component in point])
        slots = {}
        for mat in self.face_materials:
            if mat not in slots:
                slots[mat] = len(mesh.materials)
                mesh.materials.append(mat)
        mesh.polygons.foreach_set("material_index", [slots[mat] for mat in self.face_materials])
        obj = bpy.data.objects.new(name, mesh)
        collection.objects.link(obj)
        if rig:
            obj.parent = rig
            skin = obj.modifiers.new("Rigid voxel weights", "ARMATURE")
            skin.object = rig
            for bone, vertices in self.bones.items():
                group = obj.vertex_groups.new(name=bone)
                group.add(vertices, 1, "REPLACE")
        return obj


def collection(parent, name, description=None):
    result = bpy.data.collections.new(name)
    parent.children.link(result)
    if description:
        result.asset_mark()
        result.asset_data.description = description
        result.asset_data.author = "Copperwild"
    return result


def aim(obj, target):
    obj.rotation_euler = (Vector(target) - obj.location).to_track_quat("-Z", "Y").to_euler()


def camera(scene, group, name, position, target, lens=45, ortho=None):
    data = bpy.data.cameras.new(name)
    data.lens = lens
    data.clip_end = 350
    if ortho:
        data.type = "ORTHO"
        data.ortho_scale = ortho
    obj = bpy.data.objects.new(name, data)
    group.objects.link(obj)
    obj.location = position
    aim(obj, target)
    if scene.camera is None:
        scene.camera = obj
    return obj


def light(group, name, kind, pos, target, color, power, size=5):
    data = bpy.data.lights.new(name, kind)
    data.energy = power
    data.color = color
    if kind == "AREA":
        data.shape = "DISK"
        data.size = size
    elif kind == "SUN":
        data.angle = math.radians(size)
    elif kind == "POINT":
        data.shadow_soft_size = size
    obj = bpy.data.objects.new(name, data)
    group.objects.link(obj)
    obj.location = pos
    if kind != "POINT":
        aim(obj, target)


def setup_scene(scene, backdrop, ambient, width, height):
    scene.render.engine = "CYCLES"
    scene.cycles.samples = 48
    scene.cycles.use_denoising = True
    scene.cycles.max_bounces = 6
    scene.cycles.diffuse_bounces = 3
    scene.render.resolution_x = width
    scene.render.resolution_y = height
    scene.render.resolution_percentage = 100
    scene.render.fps = 24
    scene.render.image_settings.file_format = "PNG"
    scene.render.image_settings.color_mode = "RGB"
    scene.view_settings.view_transform = "AgX"
    scene.view_settings.look = "AgX - Medium High Contrast"
    world = bpy.data.worlds.new(scene.name)
    world.use_nodes = True
    background = world.node_tree.nodes.get("Background")
    background.inputs["Color"].default_value = (*rgb(backdrop), 1)
    background.inputs["Strength"].default_value = ambient
    scene.world = world
    scene.render.filepath = f"//previews/{scene.name.lower().replace(' ', '-')}.png"


def stage(group, color, z):
    blocks = Blocks()
    blocks.box((0, 0, z - 0.09), (180, 180, 0.18), material(f"Stage / {color}", color))
    blocks.make("Cyclorama floor", group)


CAST = (
    ("Nori", "Mapmaker", "bd825c", "352b30", "dbad48", "517451", "534759", "694735"),
    ("Brin", "Builder", "d69e80", "833f2d", "3b6385", "bf623f", "38485d", "69433e"),
    ("Iona", "Herbalist", "8c523c", "512b2f", "638b69", "e2cf9a", "515849", "4b3a32"),
    ("Kade", "Lantern keeper", "b57a68", "262434", "52476e", "956c9e", "383248", "342839"),
    ("Pip", "Moss golem", "688e79", "40574f", "536e61", "aac675", "4b6258", "3a5148"),
)
CAST_SCALE = 0.52


def make_rig(group, name, stretch):
    data = bpy.data.armatures.new(f"{name} skeleton")
    rig = bpy.data.objects.new(f"{name} | Rig", data)
    group.objects.link(rig)
    rig.show_in_front = True
    data.display_type = "STICK"
    bpy.context.view_layer.objects.active = rig
    rig.select_set(True)
    bpy.ops.object.mode_set(mode="EDIT")
    bones = (
        ("Root", (0, 0, 0.03), (0, 0, 0.37), None),
        ("Torso", (0, 0, 1.54), (0, 0, 2.53), "Root"),
        ("Head", (0, 0, 2.55), (0, 0, 3.38), "Torso"),
        ("Arm.L", (0.69, 0, 2.43), (0.69, 0, 1.56), "Torso"),
        ("Arm.R", (-0.69, 0, 2.43), (-0.69, 0, 1.56), "Torso"),
        ("Leg.L", (0.25, 0, 1.48), (0.25, 0, 0.26), "Root"),
        ("Leg.R", (-0.25, 0, 1.48), (-0.25, 0, 0.26), "Root"),
    )
    for bone_name, head, tail, parent in bones:
        bone = data.edit_bones.new(bone_name)
        bone.head = tuple(v * s for v, s in zip(head, stretch))
        bone.tail = tuple(v * s for v, s in zip(tail, stretch))
        if parent:
            bone.parent = data.edit_bones[parent]
    bpy.ops.object.mode_set(mode="OBJECT")
    rig.select_set(False)
    for bone in rig.pose.bones:
        bone.rotation_mode = "XYZ"
    return rig


def make_character(parent, spec, x, yaw):
    name, role, skin_code, hair_code, coat_code, trim_code, trousers_code, boot_code = spec
    stone = name == "Pip"
    prefix = f"Cast / {name}"
    group = collection(parent, f"{name} - {role}", f"Poseable voxel character · {role}")
    group.asset_data.tags.new("Character")
    stretch = tuple(factor * CAST_SCALE for factor in ((1.15, 1.12, 0.82) if stone else (1, 1, 1)))
    rig = make_rig(group, name, stretch)
    rig["Role"] = role
    rig["Controls"] = "Pose Mode: Root, Torso, Head, Arms, Legs"
    rig.location.x = x
    rig.rotation_euler.z = math.radians(yaw)
    group.instance_offset = (x, 0, 0)
    skin = material(f"{prefix} skin", skin_code, 0.28 if stone else 0.13)
    hair = material(f"{prefix} hair", hair_code, 0.22)
    coat = material(f"{prefix} coat", coat_code, 0.2)
    trim = material(f"{prefix} trim", trim_code, 0.23)
    trousers = material(f"{prefix} trousers", trousers_code, 0.23)
    boots = material(f"{prefix} boots", boot_code, 0.19)
    ink = material("Cast / eye ink", "282536")
    whites = material("Cast / eye white", "eff2df")
    brass = material("Cast / antique brass", "be8741", 0.15, roughness=0.42)
    paper = material("Cast / parchment", "f1d799", 0.15)
    dark = material("Cast / charcoal trim", "373240", 0.13)
    body = Blocks(stretch)
    body.box((0, 0, 2.02), (1.02, 0.65, 1.05), coat, "Torso")
    body.box((0, 0, 1.50), (1.01, 0.65, 0.16), trousers, "Torso")
    body.box((0, 0, 2.56), (0.45, 0.43, 0.17), skin, "Head")
    body.box((0, -0.025, 3.09), (1.12, 0.99, 1.02), skin, "Head")
    for side, sign in (("L", 1), ("R", -1)):
        arm, leg = f"Arm.{side}", f"Leg.{side}"
        body.box((sign * 0.719, 0, 2.04), (0.375, 0.61, 0.92), coat, arm)
        body.box((sign * 0.719, 0, 1.69), (0.389, 0.62, 0.16), trim, arm)
        body.box((sign * 0.719, -0.018, 1.49), (0.364, 0.57, 0.273), skin, arm)
        body.box((sign * 0.254, 0, 0.865), (0.477, 0.57, 1.17), trousers, leg)
        body.box((sign * 0.254, -0.095, 0.21), (0.486, 0.77, 0.40), boots, leg)
        body.box((sign * 0.254, -0.105, 0.045), (0.49, 0.79, 0.09), dark, leg)
        body.box((sign * 0.57, -0.01, 3.00), (0.17, 0.28, 0.25), skin, "Head")
        body.box((sign * 0.225, -0.53, 3.15), (0.218, 0.021, 0.118), whites, "Head")
        body.box((sign * 0.210 + 0.025, -0.543, 3.15), (0.092, 0.016, 0.118),
                 material("Cast / mosslight eyes", "c8ef97", emission=0.6) if stone else ink, "Head")
        body.box((sign * 0.235, -0.529, 3.277), (0.248, 0.018, 0.052), hair, "Head")
        body.box((sign * 0.394, -0.526, 3.025), (0.106, 0.014, 0.060), trim, "Head")
    body.box((0, -0.57, 3.043), (0.12, 0.115, 0.104), skin, "Head")
    mouth_width = {"Nori": 0.19, "Brin": 0.24, "Iona": 0.19, "Kade": 0.147, "Pip": 0.12}
    mouth_height = 0.07 if name == "Brin" else 0.042
    body.box((0.018, -0.528, 2.924), (mouth_width[name], 0.018, mouth_height), ink, "Head")
    if name in ("Nori", "Brin", "Iona"):
        body.box((0.113, -0.529, 2.95), (0.05, 0.022, 0.044), ink, "Head")
    if name == "Brin":
        body.box((0.01, -0.54, 2.942), (0.17, 0.012, 0.024), whites, "Head")
    if stone:
        body.box((0.077, -0.529, 2.95), (0.04, 0.022, 0.045), ink, "Head")

    props = Blocks(stretch)
    if name == "Nori":
        body.box((0, 0.075, 3.56), (1.17, 1.02, 0.30), hair, "Head")
        body.box((0, 0.43, 3.22), (1.13, 0.33, 0.61), hair, "Head")
        for a, z, width in ((-0.44, 3.40, 0.22), (-0.22, 3.49, 0.26),
                            (0.04, 3.56, 0.24), (0.30, 3.49, 0.27), (0.48, 3.34, 0.16)):
            body.box((a, -0.434, z), (width, 0.28, 0.22), hair, "Head")
        body.box((-0.22, 0.00, 3.76), (0.43, 0.69, 0.14), hair, "Head")
        body.box((0, 0, 2.50), (0.71, 0.73, 0.20), trim, "Torso")
        body.box((0.20, -0.354, 2.27), (0.25, 0.11, 0.40), trim, "Torso")
        for i in range(7):
            body.box((-0.38 + i * 0.117, -0.353, 2.36 - i * 0.101),
                     (0.13, 0.055, 0.123), boots, "Torso")
        body.box((0.49, -0.11, 1.71), (0.36, 0.53, 0.46), boots, "Torso")
        body.box((0.48, -0.381, 1.80), (0.32, 0.035, 0.18), coat, "Torso")
        body.box((0.48, -0.407, 1.75), (0.083, 0.04, 0.077), brass, "Torso")
        props.box((-0.77, -0.271, 1.38), (0.48, 0.081, 0.45), paper, "Arm.R")
        for px, pz, mat in ((-0.91, 1.46, trim), (-0.86, 1.41, trim), (-0.80, 1.36, trim),
                           (-0.74, 1.36, trim), (-0.68, 1.30, trim), (-0.66, 1.49, coat)):
            props.box((px, -0.316, pz), (0.071, 0.012, 0.061), mat, "Arm.R")
    elif name == "Brin":
        helmet = material("Cast / builder helmet", "e19b4b", 0.16)
        body.box((0, 0.052, 3.40), (1.15, 1.0, 0.46), hair, "Head")
        body.box((0, 0.015, 3.593), (1.25, 1.09, 0.27), helmet, "Head")
        body.box((0, -0.065, 3.46), (1.33, 1.25, 0.095), helmet, "Head")
        body.box((0, 0.012, 3.76), (0.29, 1.00, 0.12), coat, "Head")
        body.box((0, -0.586, 3.36), (0.74, 0.07, 0.07), dark, "Head")
        lens = material("Cast / goggle glass", "83b5bb", 0.11, roughness=0.21)
        for px in (-0.26, 0.26):
            body.box((px, -0.60, 3.365), (0.32, 0.12, 0.20), brass, "Head")
            body.box((px, -0.667, 3.365), (0.22, 0.027, 0.117), lens, "Head")
            body.box((px - 0.058, -0.683, 3.39), (0.051, 0.012, 0.037), whites, "Head")
        for px in (-0.34, 0.34):
            body.box((px, -0.348, 2.18), (0.15, 0.07, 0.69), trim, "Torso")
            body.box((px, -0.395, 1.98), (0.12, 0.045, 0.14), brass, "Torso")
        body.box((0, -0.35, 1.94), (0.64, 0.08, 0.44), coat, "Torso")
        body.box((0, -0.402, 1.91), (0.33, 0.035, 0.19), trousers, "Torso")
        props.box((0.73, -0.14, 1.27), (0.127, 0.15, 0.65), boots, "Arm.L")
        props.box((0.73, -0.14, 0.97), (0.48, 0.28, 0.24), dark, "Arm.L")
        props.box((0.91, -0.14, 0.97), (0.17, 0.30, 0.27), brass, "Arm.L")
    elif name == "Iona":
        body.box((0, 0.05, 3.54), (1.17, 1.05, 0.26), hair, "Head")
        body.box((0, 0.45, 3.15), (1.10, 0.28, 0.71), hair, "Head")
        body.box((0.48, -0.458, 3.33), (0.18, 0.23, 0.45), hair, "Head")
        body.box((-0.29, -0.446, 3.48), (0.54, 0.23, 0.16), hair, "Head")
        body.box((0, 0.52, 3.61), (0.50, 0.43, 0.36), hair, "Head")
        for i in range(5):
            body.box((-0.48 - (i % 2) * 0.065, 0.016, 3.32 - i * 0.163),
                     (0.22, 0.31, 0.18), hair if i < 4 else trim, "Head")
        leaf = material("Cast / fresh leaves", "83ad55", 0.14)
        bloom = material("Cast / coral flower", "e0887c", 0.08)
        for dx, dz in ((-0.06, 0), (0.06, 0), (0, 0.06), (0, -0.06)):
            body.box((0.44 + dx, -0.594, 3.47 + dz), (0.079, 0.045, 0.079), bloom, "Head")
        body.box((0.44, -0.625, 3.47), (0.068, 0.04, 0.068), paper, "Head")
        body.box((0, -0.367, 1.91), (0.75, 0.10, 0.78), trim, "Torso")
        body.box((0, -0.41, 1.85), (0.50, 0.037, 0.24), coat, "Torso")
        body.box((0, -0.436, 1.85), (0.059, 0.021, 0.19), trim, "Torso")
        props.box((-0.74, -0.405, 1.55), (0.32, 0.33, 0.22), boots, "Arm.R")
        props.box((-0.74, -0.405, 1.67), (0.40, 0.4, 0.10), brass, "Arm.R")
        props.box((-0.74, -0.405, 1.80), (0.073, 0.07, 0.25), leaf, "Arm.R")
        props.box((-0.83, -0.405, 1.87), (0.17, 0.12, 0.088), leaf, "Arm.R")
        props.box((-0.64, -0.405, 1.94), (0.17, 0.14, 0.092), leaf, "Arm.R")
    elif name == "Kade":
        body.box((0, 0.035, 3.62), (1.22, 1.12, 0.22), coat, "Head")
        body.box((0, 0.075, 3.77), (0.94, 0.89, 0.11), coat, "Head")
        body.box((0, 0.46, 3.18), (1.15, 0.30, 0.88), coat, "Head")
        for px in (-0.552, 0.552):
            body.box((px, -0.049, 3.19), (0.181, 0.99, 0.87), coat, "Head")
            body.box((px, -0.557, 3.27), (0.119, 0.07, 0.57), trim, "Head")
        body.box((0, -0.562, 3.555), (1.04, 0.11, 0.10), trim, "Head")
        body.box((0, 0.42, 1.80), (1.08, 0.20, 1.52), trousers, "Torso")
        body.box((0, -0.34, 2.42), (0.83, 0.08, 0.173), trim, "Torso")
        body.box((0.10, -0.41, 2.37), (0.187, 0.085, 0.19), brass, "Torso")
        body.box((0.10, -0.452, 2.37), (0.075, 0.024, 0.076), paper, "Torso")
        body.box((0, -0.347, 1.68), (1.02, 0.08, 0.13), boots, "Torso")
        lantern(props, (0.75, -0.21, 1.16), 0.39, "Arm.L")
    else:
        body.box((0, 0.1, 3.585), (1.18, 1.08, 0.24), hair, "Head")
        moss = material("Cast / golem moss", "799953", 0.31)
        body.box((-0.23, 0.01, 3.706), (0.70, 0.93, 0.09), moss, "Head")
        body.box((-0.23, -0.52, 3.552), (0.35, 0.093, 0.22), moss, "Head")
        body.box((-0.45, -0.531, 3.427), (0.16, 0.093, 0.155), moss, "Head")
        body.box((0.48, 0.05, 2.436), (0.22, 0.49, 0.18), moss, "Torso")
        body.box((0.76, -0.03, 2.495), (0.41, 0.57, 0.16), moss, "Arm.L")
        body.box((-0.38, -0.365, 1.82), (0.23, 0.072, 0.24), moss, "Torso")
        glow = material("Cast / moss heart", "acf2b0", emission=1.3)
        body.box((0.05, -0.358, 2.11), (0.34, 0.10, 0.35), dark, "Torso")
        body.box((0.05, -0.416, 2.11), (0.155, 0.034, 0.24), glow, "Torso")
        body.box((0.05, -0.418, 2.11), (0.24, 0.038, 0.145), glow, "Torso")
        for px, pz in ((0.39, 3.39), (0.46, 3.34), (0.47, 2.84), (-0.22, 2.77)):
            body.box((px, -0.53, pz), (0.096, 0.026, 0.06), hair, "Head")
        flower_stem = material("Cast / golem flower stem", "598f54", 0.11)
        flower = material("Cast / golem flower", "efd483", 0.1)
        body.box((0.20, 0.05, 3.83), (0.086, 0.084, 0.28), flower_stem, "Head")
        body.box((0.20, 0.018, 3.966), (0.29, 0.15, 0.11), flower, "Head")
        body.box((0.20, 0.018, 3.966), (0.111, 0.15, 0.29), flower, "Head")
        body.box((0.20, -0.069, 3.966), (0.096, 0.034, 0.096), brass, "Head")

    body.make(f"{name} | Character", group, rig)
    if props.faces:
        props.make(f"{name} | Hand prop", group, rig)
    rig.pose.bones["Arm.L"].rotation_euler.x = math.radians(
        {"Nori": -10, "Brin": -19, "Iona": -8, "Kade": -26, "Pip": -9}[name])
    rig.pose.bones["Arm.R"].rotation_euler.x = math.radians(
        {"Nori": -26, "Brin": 5, "Iona": -29, "Kade": 4, "Pip": -9}[name])
    rig.pose.bones["Arm.L"].rotation_euler.z = math.radians(8)
    rig.pose.bones["Arm.R"].rotation_euler.z = math.radians(-8)
    return group


def lantern(blocks, center, size, bone=None):
    x, y, z = center
    metal = material("Props / dark patinated bronze", "5a4546", 0.16, roughness=0.47)
    glass = material("Props / amber lantern glass", "ffb550", emission=3.4)
    blocks.box((x, y, z), (size * 0.77, size * 0.77, size), glass, bone)
    for dz in (-0.54, 0.54):
        blocks.box((x, y, z + size * dz), (size, size, size * 0.16), metal, bone)
    for dx in (-0.40, 0.40):
        for dy in (-0.40, 0.40):
            blocks.box((x + dx * size, y + dy * size, z), (size * 0.15, size * 0.15, size),
                       metal, bone)
    blocks.box((x, y, z + size * 0.76), (size * 0.33, size * 0.23, size * 0.36), metal, bone)


def cast_scene():
    scene = bpy.context.scene
    scene.name = "00 Cast"
    setup_scene(scene, "a9b7f1", 0.36, 1760, 690)
    cast = collection(scene.collection, "Characters")
    studio = collection(scene.collection, "Lineup studio")
    stage(studio, "222c48", -0.265 * CAST_SCALE)
    platforms = Blocks((CAST_SCALE,) * 3)
    for spec, x, yaw in zip(CAST, (-5.25, -2.65, 0, 2.65, 5.25), (-13, -10, -4, 10, 12)):
        make_character(cast, spec, x * CAST_SCALE, yaw)
        platforms.box((x, 0, -0.124), (2.06, 1.87, 0.247),
                      material(f"Studio / {spec[0]}", spec[4], roughness=0.68))
        platforms.box((x, 0, -0.23), (2.15, 1.96, 0.073), material("Studio / platform edge", "1c2134"))
    platforms.make("Cast platforms", studio)
    camera(scene, studio, "CAM | Cast lineup", (0.5, -20, 7.9), (0, 0, 1.75), ortho=14.3)
    light(studio, "Key", "AREA", (-6, -8, 11), (0, 0, 1.7), (1, 0.85, 0.68), 2400, 8)
    light(studio, "Fill", "AREA", (7, -4, 6), (0, 0, 1.5), (0.62, 0.75, 1), 1000, 8)
    light(studio, "Edge", "AREA", (1, 6, 8), (0, 0, 2), (0.73, 0.83, 1), 2100, 8)
    for obj in studio.objects:
        if obj.type == "CAMERA":
            obj.location *= CAST_SCALE
            obj.data.ortho_scale *= CAST_SCALE
        if obj.type == "LIGHT":
            obj.location *= CAST_SCALE
            obj.data.size *= CAST_SCALE
            obj.data.energy *= CAST_SCALE ** 2
    return scene


def earth_column(blocks, x, y, top, cap, layers, bottom=-2.25):
    upper = top - 0.14
    for depth, mat in layers:
        lower = max(bottom, upper - depth)
        if lower < upper:
            blocks.span(x - 0.5, x + 0.5, y - 0.5, y + 0.5, lower, upper, mat)
        upper = lower
    blocks.span(x - 0.5, x + 0.5, y - 0.5, y + 0.5, top - 0.14, top, cap)


def pine(blocks, x, y, ground, height, colors, trunk, rng):
    blocks.box((x, y, ground + height * 0.44), (0.37, 0.39, height * 0.88), trunk)
    for i in range(5):
        level = ground + (0.31 + i * 0.135) * height
        width = (1.00 - i * 0.16) * height * 0.68
        blocks.box((x, y, level), (width, width * 0.84, height * 0.15), rng.choice(colors))
        if i in (0, 2):
            blocks.box((x + width * 0.44, y + 0.20, level - 0.04),
                       (0.38, width * 0.52, height * 0.14), rng.choice(colors))
    blocks.box((x, y, ground + height * 0.95), (0.42, 0.38, height * 0.20), colors[-1])


def flower(blocks, x, y, z, height, stem, bloom):
    blocks.box((x, y, z + height / 2), (0.062, 0.063, height), stem)
    blocks.box((x + 0.068, y, z + height * 0.51), (0.12, 0.057, 0.057), stem)
    blocks.box((x, y, z + height), (0.16, 0.14, 0.10), bloom)
    blocks.box((x, y, z + height + 0.039), (0.080, 0.083, 0.057), bloom)


def hatch(blocks, x, y, z, w, h, frame, glass):
    blocks.box((x, y, z), (w, 0.11, h), frame)
    blocks.box((x, y - 0.07, z), (w - 0.17, 0.035, h - 0.16), glass)
    blocks.box((x, y - 0.092, z), (0.063, 0.026, h - 0.14), frame)
    blocks.box((x, y - 0.095, z), (w - 0.14, 0.032, 0.068), frame)
    blocks.box((x, y - 0.079, z - h / 2), (w + 0.15, 0.29, 0.10), frame)


def cottage(group, name, x, y, ground, w, depth, roof_colors, rng):
    blocks = Blocks()
    wood = material("Village / toasted oak", "694634", 0.24)
    plaster = material("Village / cream plaster", "d8ad79", 0.23)
    glass = material("Village / amber windows", "feb76e", emission=0.55)
    stone = swatch("Village / foundation stone", "746b63 655c59 817367 9d876e", 0.24)
    w0, w1 = x - w / 2, x + w / 2
    d0, d1 = y - depth / 2, y + depth / 2
    blocks.span(w0 - 0.10, w1 + 0.10, d0 - 0.13, d1 + 0.10, ground - 0.12, ground + 0.35, stone[1])
    blocks.span(w0, w1, d0, d1, ground + 0.35, ground + 2.63, plaster)
    for px in (w0 + 0.06, w1 - 0.06):
        for py in (d0 - 0.04, d1 + 0.04):
            blocks.box((px, py, ground + 1.61), (0.30, 0.29, 2.63), wood)
    for pz in (ground + 0.47, ground + 2.60):
        blocks.box((x, d0 - 0.022, pz), (w + 0.17, 0.22, 0.20), wood)
        for px in (w0 - 0.026, w1 + 0.026):
            blocks.box((px, y, pz), (0.18, depth, 0.20), wood)
    blocks.box((x, d0 - 0.09, ground + 1.20), (1.0, 0.19, 1.76), wood)
    door = material("Village / cedar door", "a26642", 0.29)
    for i in range(4):
        blocks.box((x - 0.30 + i * 0.20, d0 - 0.197, ground + 1.20),
                   (0.18, 0.080, 1.58), door)
    blocks.box((x + 0.28, d0 - 0.263, ground + 1.16), (0.12, 0.10, 0.09),
               material("Village / latch", "e2b467", roughness=0.37))
    for px in (x - w * 0.31, x + w * 0.31):
        hatch(blocks, px, d0 - 0.08, ground + 1.70, 0.82, 0.81, wood, glass)
    for py in (d0 + depth * 0.30, d0 + depth * 0.72):
        blocks.box((w1 + 0.070, py, ground + 1.73), (0.13, 0.86, 0.87), wood)
        blocks.box((w1 + 0.146, py, ground + 1.73), (0.03, 0.68, 0.68), glass)
        blocks.box((w1 + 0.175, py, ground + 1.73), (0.05, 0.070, 0.75), wood)
        blocks.box((w1 + 0.169, py, ground + 1.73), (0.05, 0.69, 0.067), wood)
    steps = math.ceil((w + 0.65) / 0.65)
    left = x - (w + 0.72) / 2
    pitch = (w + 0.72) / steps
    for i in range(steps):
        px = left + (i + 0.5) * pitch
        rise = ground + 2.69 + 0.41 * min(i, steps - 1 - i)
        if rise > ground + 2.65 and w0 < px < w1:
            blocks.span(px - pitch / 2, px + pitch / 2, d0, d1, ground + 2.59, rise, plaster)
        for row in range(6):
            length = (depth + 0.80) / 6
            py = d0 - 0.40 + (row + 0.5) * length
            blocks.box((px, py, rise), (pitch + 0.011, length - 0.014, 0.26),
                       rng.choice(roof_colors))
        blocks.box((px, d0 - 0.404, rise - 0.055), (pitch + 0.02, 0.10, 0.16), wood)
    hatch(blocks, x, d0 - 0.09, ground + 3.16, 0.49, 0.54, wood, glass)
    for i in range(6):
        blocks.box((x + w * 0.25, d1 - 0.53, ground + 2.88 + i * 0.30),
                   (0.67, 0.58, 0.298), stone[i % len(stone)])
    blocks.box((x + w * 0.25, d1 - 0.53, ground + 4.53), (0.82, 0.72, 0.23), stone[0])
    blocks.box((x, d0 - 0.45, ground + 0.16), (1.4, 0.58, 0.32), stone[2])
    blocks.box((x, d0 - 0.83, ground + 0.09), (1.55, 0.37, 0.18), stone[3])
    lantern(blocks, (x + 0.69, d0 - 0.22, ground + 2.10), 0.28)
    blocks.make(name, group)


def boardwalk(blocks, start, end, width, woods, rails, rng, light_every=0):
    dx, dy = end[0] - start[0], end[1] - start[1]
    length = math.hypot(dx, dy)
    count = math.ceil(length / 0.39)
    # Both ends are grid aligned. Narrow slats follow the walking axis.
    along_x = abs(dx) > abs(dy)
    for i in range(count + 1):
        u = i / count
        x, y, z = (a + (b - a) * u for a, b in zip(start, end))
        cross = (0, 1) if along_x else (1, 0)
        size = (length / count - 0.014, width, 0.15) if along_x else (
            width, length / count - 0.014, 0.15)
        blocks.box((x, y, z), size, rng.choice(woods))
        for sign in (-1, 1):
            px, py = x + sign * cross[0] * (width / 2 - 0.103), y + sign * cross[1] * (width / 2 - 0.103)
            if i % 4 == 0 or i == count:
                blocks.box((px, py, z - 0.24), (0.24, 0.24, 2.01), rails)
                if light_every and (i == 0 or i % light_every == 0):
                    lantern(blocks, (px, py, z + 0.83), 0.23)
            handrail = (length / count + 0.01, 0.11, 0.10) if along_x else (
                0.11, length / count + 0.01, 0.10)
            blocks.box((px, py, z + 0.55), handrail, rails)


def location_scene(label, name, description, color, ambient, floor, hero, target, scale,
                   shot, shot_target, lens=36):
    scene = bpy.data.scenes.new(f"{label} {name}")
    setup_scene(scene, color, ambient, 1440, 990)
    asset = collection(scene.collection, name, description)
    asset.asset_data.tags.new("Location")
    studio = collection(scene.collection, f"{name} | Cameras and lights")
    stage(studio, floor, -2.30)
    camera(scene, studio, f"CAM | {name} overview", hero, target, ortho=scale)
    camera(scene, studio, f"CAM | {name} story", shot, shot_target, lens=lens)
    return scene, asset, studio


def village():
    scene, asset, studio = location_scene(
        "01", "Copperbank Village", "Sunny river village with workshops, garden plots and a timber crossing.",
        "bbd5ef", 0.44, "789c97", (17, -24, 18), (0, 0, 1.1), 30.7,
        (-6.6, -8.1, 2.45), (-2.5, 0.4, 1.5), 31)
    light(studio, "Late-morning sun", "SUN", (-13, -17, 18), (0, 0, 0), (1, 0.91, 0.74), 2.15, 12)
    light(studio, "River bounce", "AREA", (12, -10, 8), (0, 0, 0), (0.65, 0.88, 1), 850, 11)
    rng = random.Random(19)
    grass = swatch("Village / grass", "779847 8ca653 658a47 9ca653 769b58", 0.25)
    clay = swatch("Village / loam", "8a6145 9b7051 755944 90684e", 0.30)
    bedrock = swatch("Village / bedrock", "51564f 5d6058 696458 54584f", 0.28)
    gravel = swatch("Village / path", "b08e63 bd9c6b b29c70 a88662", 0.24)
    water = swatch("Village / river", "3e9ba3 4fa9ae 489da6 56b1b7 4b9ea8 478f9b", 0.12)
    ripple = material("Village / bright shallows", "83c6bc", 0.11, roughness=0.33)
    deep_water = material("Village / exposed water edge", "357f86", 0.21, roughness=0.45)
    reeds = swatch("Village / reeds", "a7a34f 627b43 7c984c", 0.18)
    pine_colors = swatch("Village / canopy", "4b7450 668b54 7a9a56 91a85c", 0.26)
    bark = material("Village / tree bark", "75513b", 0.32)
    blossoms = swatch("Village / blossoms", "f5c978 eaa08a f4d8a5 9d8bd0", 0.1)
    terrain = Blocks()
    stream = Blocks()
    plants = Blocks()
    centerline = {}
    walk_level = {}
    for y in range(-8, 10):
        centerline[y] = round(1.35 * math.sin((y + 2) * 0.37) + 0.13 * y)
        for x in range(-10, 11):
            if abs(x) + abs(y - 1) > 17:
                continue
            away = abs(x - centerline[y])
            if away <= 1:
                bed = -0.52
                earth_column(terrain, x, y, bed, rng.choice(gravel),
                             ((0.54, rng.choice(clay)), (2, rng.choice(bedrock))))
                stream.span(x - 0.5, x + 0.5, y - 0.5, y + 0.5, -0.52, -0.295, rng.choice(water))
                if y in (-8, 9):
                    stream.span(x - 0.5, x + 0.5, y - 0.49, y + 0.49, -1.45, -0.30, deep_water)
                if rng.random() < 0.52:
                    stream.box((x + rng.uniform(-0.21, 0.21), y + rng.uniform(-0.23, 0.23), -0.289),
                               (rng.uniform(0.18, 0.51), 0.079, 0.012), ripple)
                continue
            path = ((abs(y + 2) <= 1 and -8 <= x <= 8) or
                    (abs(x + 6) <= 0 and -5 <= y < 3) or (abs(x - 6) <= 0 and -4 <= y <= 4))
            hill = (abs(x) >= 9 or y >= 7) and away > 2 and not path
            top = 0.35 * rng.choice((1, 1, 2, 3)) if hill else 0
            walk_level[x, y] = top
            surface = rng.choice(gravel if path else grass)
            earth_column(terrain, x, y, top, surface,
                         ((0.57, rng.choice(clay)), (0.50, rng.choice(clay)), (3, rng.choice(bedrock))))
            open_ground = (y < -3 or abs(x) >= 9 or y >= 7) and not path
            if open_ground and rng.random() < 0.42:
                px, py = x + rng.uniform(-0.39, 0.39), y + rng.uniform(-0.33, 0.33)
                if rng.random() < 0.55:
                    flower(plants, px, py, top, rng.uniform(0.23, 0.41),
                           rng.choice(reeds), rng.choice(blossoms))
                else:
                    for i in range(3):
                        height = rng.uniform(0.12, 0.32)
                        plants.box((px + i * 0.095, py, top + height / 2),
                                   (0.071, 0.064, height), rng.choice(reeds))
    terrain.make("Grassy riverbanks and layered cutaway", asset)
    stream.make("River and stepped shallows", asset)
    cottage(asset, "Mapmaker cottage", -5.5, 2.52, 0, 4.36, 4.12,
            swatch("Village / russet shingles", "a84d3f 97463b ba5e49 c56e52 a15142", 0.24), rng)
    cottage(asset, "Riverside workshop", 6.15, 4.16, 0, 4.12, 3.75,
            swatch("Village / jade shingles", "487f76 5a9983 42776d 6a9e88 4d8879", 0.24), rng)
    bridge = Blocks()
    timber = swatch("Village / bridge planks", "a57550 ac8058 b98e63 956c4e", 0.26)
    boardwalk(bridge, (-3.6, -1.86, 0.115), (3.16, -1.86, 0.115), 2.00, timber, bark, rng, 12)
    bridge.make("Timber bridge and lantern posts", asset)
    for x, y, height in ((-9, -5, 4.4), (-9, 4, 4.1), (-8, 7, 4.8), (-5, 8, 3.9),
                         (2, 8, 4.9), (4, 8, 4.0), (9, 5, 4.42), (8, -6, 3.65)):
        pine(plants, x, y, walk_level.get((x, y), 0), height, pine_colors, bark, rng)
    plants.make("Bank wildflowers and stepped pines", asset)
    garden = Blocks()
    mulch = material("Village / garden soil", "674736", 0.31)
    for x, y in ((-6.64, -5.45), (5.65, -5.50)):
        garden.box((x, y, 0.095), (2.42, 2.0, 0.19), mulch)
        for i in range(4):
            px = x - 0.87 + i * 0.58
            garden.box((px, y, 0.207), (0.35, 1.80, 0.16), rng.choice(clay))
            for j in range(5):
                flower(garden, px + rng.uniform(-0.07, 0.07), y - 0.68 + j * 0.34, 0.28,
                       rng.uniform(0.14, 0.25), rng.choice(reeds), blossoms[i])
        for px in (x - 1.30, x + 1.30):
            for py in (y - 1.07, y, y + 1.07):
                garden.box((px, py, 0.38), (0.185, 0.184, 0.75), bark)
            garden.box((px, y, 0.48), (0.095, 2.16, 0.11), bark)
        garden.box((x, y + 1.05, 0.47), (2.59, 0.095, 0.11), bark)
    garden.make("Two raised kitchen gardens", asset)
    return scene


def crystal_column(blocks, x, y, z, height, width, body, tip, rng):
    blocks.box((x, y, z + 0.18 * height), (width * 1.25, width * 1.18, height * 0.36), body)
    blocks.box((x, y, z + 0.56 * height), (width, width * 0.85, height * 0.45), body)
    blocks.box((x + width * 0.12, y, z + height * 0.84),
               (width * 0.70, width * 0.64, height * 0.21), tip)
    blocks.box((x + width * 0.16, y, z + height * 0.969),
               (width * 0.39, width * 0.36, height * 0.071), tip)
    blocks.box((x - width * 0.21, y - width * 0.43, z + height * 0.61),
               (width * 0.16, width * 0.1, height * 0.24), tip)
    for _ in range(2):
        dx = rng.choice((-1, 1)) * rng.uniform(0.45, 0.81) * width
        dy = rng.uniform(0.24, 0.73) * width
        h = height * rng.uniform(0.25, 0.57)
        blocks.box((x + dx, y + dy, z + h / 2), (width * 0.49, width * 0.58, h), body)
        blocks.box((x + dx, y + dy, z + h), (width * 0.30, width * 0.37, height * 0.12), tip)


def cavern():
    scene, asset, studio = location_scene(
        "02", "Glassroot Cavern", "Bioluminescent crystal grotto with an underground pool and a timber boardwalk.",
        "7689ba", 0.21, "282940", (17, -24, 15.5), (0, 0.5, 1.6), 29.0,
        (0.6, -8.9, 2.30), (0.6, 3.9, 1.55), 32)
    light(studio, "Skylight through the grotto", "AREA", (-5.5, -5.0, 12), (0, 0, 0),
          (0.56, 0.74, 1), 2200, 9)
    light(studio, "Violet ceiling bounce", "AREA", (0, 7, 11), (1, 2, 0),
          (0.74, 0.57, 1.0), 1800, 9)
    light(studio, "Pool fill", "AREA", (7, -8, 7), (0, 1, 0), (0.46, 0.87, 1), 730, 10)
    rng = random.Random(88)
    slate = swatch("Cavern / slate", "33394f 3d4260 47455f 3a485d 4a4f69 46425b", 0.35)
    lower = swatch("Cavern / deep stratum", "272c41 31394a 313147 323858 293346", 0.31)
    upper = swatch("Cavern / terraces", "575675 4d5672 555e7c 475168 635d7b", 0.29)
    water = swatch("Cavern / dark pool", "235362 255c71 2b5a75 316980 336277", 0.21)
    skim = material("Cavern / pool highlights", "5b9cab", 0.1, roughness=0.23)
    cyan = material("Cavern / turquoise crystal", "43b4a9", 0.24, emission=0.36, roughness=0.34)
    aqua = material("Cavern / turquoise crystal tip", "81f4d1", 0.14, emission=2.5, roughness=0.30)
    violet = material("Cavern / violet crystal", "9676c6", 0.21, emission=0.36, roughness=0.34)
    lilac = material("Cavern / violet crystal tip", "e2b9ff", 0.12, emission=2.3, roughness=0.32)
    terrain = Blocks()
    stream = Blocks()
    hills = {}
    for x in range(-9, 10):
        for y in range(-7, 9):
            if abs(x) + abs(y) > 14:
                continue
            pool = ((x / 5.95) ** 2 + ((y + 0.9) / 6.5) ** 2 < 1.0 or
                    (x in (-1, 0, 1) and -7 <= y <= -5))
            is_landing = x in (-1, 0, 1, 2) and y == -7
            is_exit = x in (0, 1) and 5 <= y <= 7
            if is_landing or is_exit:
                top = {-7: 0.09, 5: 0.29, 6: 0.60, 7: 0.97}[y]
            elif pool:
                top = -0.85
                stream.span(x - 0.5, x + 0.5, y - 0.5, y + 0.5, -0.83, -0.52, rng.choice(water))
                if rng.random() < 0.54:
                    stream.box((x + rng.uniform(-0.28, 0.28), y + rng.uniform(-0.28, 0.28), -0.512),
                               (rng.uniform(0.12, 0.49), 0.086, 0.014), skim)
            else:
                top = rng.choice((0.0, 0.0, 0.28)) if y < 5 else (y - 4) * 0.40
                if abs(x) > 6:
                    top += (abs(x) - 6) * (0.55 if y < 3 else 0.78)
                if (abs(x) > 6 or y >= 7) and y > 1:
                    top += rng.choice((0, 0.25, 0.50, 0.75))
            hills[x, y] = top
            earth_column(terrain, x, y, top, rng.choice(upper if top > -0.4 else slate),
                         ((0.85, rng.choice(slate)), (0.8, rng.choice(lower)), (5, rng.choice(lower))))
    for x in range(-6, 7):
        top = hills.get((x, 8), 1.9)
        for i in range(rng.randrange(4, 10)):
            terrain.box((x, 8.0 + rng.uniform(-0.23, 0.31), top + (i + 0.5) * 0.53),
                        (1.00, rng.uniform(0.91, 1.42), 0.531), rng.choice(slate))
    for x, y, z, h in ((-6, 6.7, 5.7, 2.1), (-3.3, 7.2, 6.3, 2.8), (1.0, 7.4, 5.9, 2.1),
                       (6.2, 6.2, 6.0, 3.4), (7.4, 5.1, 4.9, 1.5), (-7.0, 4.7, 4.4, 1.8)):
        for i in range(5):
            w = 1.55 - i * 0.25
            terrain.box((x + i * 0.08, y, z - i * h / 5), (w, w * 1.3, h / 5 + 0.02), rng.choice(slate))
    terrain.make("Stacked cavern rock and hanging shelves", asset)
    stream.make("Blue underground pool", asset)
    mineral = Blocks()
    clusters = ((-7, -3, 2.6, 0.89), (-6, 1, 3.3, 1.18), (-4, 4, 2.82, 0.87),
                (-6, 5, 3.55, 0.90), (-2, 7, 3.2, 1.04), (4, 5, 3.18, 0.93),
                (7, 2, 3.56, 1.09), (6, -2, 2.66, 0.88), (4, -5, 1.73, 0.73),
                (-6, -5, 1.8, 0.69), (3, 7, 2.76, 0.82), (5, 1, 1.31, 0.48))
    for i, (x, y, height, width) in enumerate(clusters):
        z = max(hills.get((x, y), 0.0), -0.62)
        body, tip = (violet, lilac) if i in (0, 3, 5, 8, 10) else (cyan, aqua)
        crystal_column(mineral, x, y, z, height, width, body, tip, rng)
    banks = [(x, y) for (x, y), z in hills.items() if z >= 0 and (abs(x) >= 5 or y >= 4)]
    for i in range(70):
        x, y = rng.choice(banks)
        z = hills[x, y]
        dx, dy = rng.uniform(-0.34, 0.34), rng.uniform(-0.34, 0.34)
        height = rng.uniform(0.10, 0.36)
        mineral.box((x + dx, y + dy, z + height / 2), (0.078, 0.078, height), cyan)
        mineral.box((x + dx, y + dy, z + height), (0.15, 0.14, 0.098), aqua if i % 3 else lilac)
    mineral.make("Turquoise and amethyst crystal clusters", asset)
    trail = Blocks()
    wood = swatch("Cavern / boardwalk slats", "806147 977856 725940 8f6b4d", 0.30)
    rails = material("Cavern / support timbers", "5d4b44", 0.26)
    boardwalk(trail, (0.6, -6.65, 0.16), (0.6, 5.15, 0.38), 1.55, wood, rails, rng, 12)
    for i in range(4):
        trail.box((0.60, 5.47 + i * 0.36, 0.375 + i * 0.17), (1.38, 0.365, 0.25), wood[i])
    for x in (-1.2, 2.4):
        crystal_column(trail, x, 5.15, hills[round(x), 5], 1.39, 0.50, cyan, aqua, rng)
    trail.make("Boardwalk, lanterns and landing stairs", asset)
    return scene


def tower(asset, x, y, ground, rng):
    masonry = swatch("Ridge / watchtower ironstone", "444655 57505a 4e4c59 555665 615861", 0.29)
    edges = material("Ridge / dressed stone", "635b64", 0.19)
    trim = material("Ridge / oxidized copper", "63958b", 0.26, roughness=0.48)
    metal = material("Ridge / beacon cage", "554354", 0.18, roughness=0.43)
    lamp = material("Ridge / beacon lens", "ffd47f", emission=5.0)
    cloth = material("Ridge / brick-red pennant", "bc5351", 0.24)
    insignia = material("Ridge / banner embroidery", "e4b27f", 0.13)
    blocks = Blocks()
    blocks.box((x, y, ground + 0.14), (4.05, 3.59, 0.28), edges)
    w, h = 3.62, 5.31
    front_y, back_y = y - 1.55, y + 1.55
    for row in range(13):
        pz = ground + 0.27 + (row + 0.5) * h / 13
        for col in range(8):
            px = x - w / 2 + (col + 0.5) * w / 8
            if (col not in (2, 3, 4, 5) or row >= 5) and not (col in (3, 4) and row in (8, 9)):
                blocks.box((px, front_y, pz), (w / 8 - 0.017, 0.32, h / 13 - 0.016), rng.choice(masonry))
            blocks.box((px, back_y, pz), (w / 8 - 0.016, 0.32, h / 13 - 0.016), rng.choice(masonry))
        for col in range(7):
            py = y - 1.49 + (col + 0.5) * 2.98 / 7
            for sign in (-1, 1):
                if not (col == 3 and row in (8, 9)):
                    blocks.box((x + sign * 1.64, py, pz), (0.37, 2.98 / 7 - 0.016, h / 13 - 0.016),
                               rng.choice(masonry))
    for px in (x - 1.75, x + 1.75):
        for py in (y - 1.49, y + 1.49):
            for row in range(7):
                blocks.box((px, py, ground + 0.65 + row * 0.80), (0.41, 0.42, 0.77), edges)
    for pz in (ground + 2.56, ground + 5.46):
        blocks.box((x, y, pz), (3.75, 3.34, 0.15), edges)
    for i, (width, depth) in enumerate(((4.38, 3.98), (4.11, 3.74), (3.76, 3.40))):
        blocks.box((x, y, ground + 5.62 + i * 0.20), (width, depth, 0.23), trim if i % 2 == 0 else edges)
    crest = ground + 6.16
    blocks.box((x, y, crest), (1.91, 1.62, 0.23), metal)
    blocks.box((x, y, crest + 0.53), (1.28, 1.10, 0.91), lamp)
    for px in (-0.66, 0.66):
        for py in (-0.56, 0.56):
            blocks.box((x + px, y + py, crest + 0.56), (0.15, 0.15, 1.09), metal)
    blocks.box((x, y, crest + 1.10), (1.75, 1.49, 0.22), trim)
    blocks.box((x, y, crest + 1.31), (1.26, 1.11, 0.20), trim)
    blocks.box((x, y, crest + 1.49), (0.71, 0.64, 0.20), trim)
    pole_x = x + 0.93
    blocks.box((pole_x, front_y - 0.28, ground + 4.87), (1.34, 0.12, 0.16), metal)
    blocks.box((pole_x, front_y - 0.33, ground + 3.99), (0.86, 0.067, 1.68), cloth)
    blocks.box((pole_x, front_y - 0.33, ground + 3.11), (0.59, 0.067, 0.20), cloth)
    for dx, dz, width in ((0, 0.29, 0.12), (0, 0.16, 0.28), (0, 0.03, 0.42),
                          (0, -0.10, 0.28), (0, -0.23, 0.12)):
        blocks.box((pole_x + dx, front_y - 0.367, ground + 4.10 + dz), (width, 0.025, 0.122), insignia)
    for px in (x - 0.83, x + 0.83):
        lantern(blocks, (px, front_y - 0.23, ground + 2.22), 0.31)
    blocks.make("Beacon watchtower and stitched pennant", asset)


def ridge():
    scene, asset, studio = location_scene(
        "03", "Cinderwatch Ridge", "Volcanic ridge with an ember channel, stone crossing and copper beacon.",
        "907691", 0.30, "5f4659", (17, -26, 18), (0, 0.7, 2.2), 30.6,
        (-5.9, -6.8, 2.35), (4.9, 4.2, 3.85), 31)
    light(studio, "Late light from the ridge", "SUN", (12, -11, 12), (0, 0, 0), (1, 0.69, 0.50), 2.40, 10)
    light(studio, "Ash sky fill", "AREA", (-8, -11, 10), (0, 0, 1), (0.64, 0.68, 1), 1200, 8)
    light(studio, "Copper edge", "AREA", (0, 8, 10), (0, 0, 2), (1, 0.53, 0.35), 1300, 8)
    rng = random.Random(67)
    rock = swatch("Ridge / red ironstone", "6f4e53 7b5351 875b55 795a5b 92605a", 0.33)
    deep = swatch("Ridge / lower basalt", "3e3544 443b50 4d3d50 46394a 504055", 0.31)
    hot = swatch("Ridge / iron oxide", "8c504d 78454c 9d5950 8a514f", 0.26)
    cap = swatch("Ridge / cooled lava", "665060 635363 69596b 735864 604856", 0.26)
    pavers = swatch("Ridge / worked pavers", "8e706b 887474 a08072 745f64", 0.25)
    magma = [material(f"Ridge / lava {i + 1}", color, 0.12, emission=power)
             for i, (color, power) in enumerate((("e55332", 1.4), ("ec802f", 2.0),
                                                 ("ed622b", 1.9), ("d94133", 1.6)))]
    bright_magma = material("Ridge / lava streaks", "ffb650", emission=3.50)
    ore = material("Ridge / glowing embers", "f08a59", emission=0.85)
    terrain = Blocks()
    stream = Blocks()
    cinders = Blocks()
    for y in range(-8, 9):
        center = round(-0.1 * y + math.sin(y * 0.62))
        for x in range(-10, 11):
            if abs(x) + abs(y) > 16:
                continue
            if abs(x - center) <= 1:
                top = -1.27
                earth_column(terrain, x, y, top, rng.choice(hot), ((2, rng.choice(deep)),))
                stream.span(x - 0.5, x + 0.5, y - 0.5, y + 0.5, -1.27, -1.04, rng.choice(magma))
                if y in (-8, 8):
                    stream.span(x - 0.5, x + 0.5, y - 0.49, y + 0.49, -2.21, -1.041, rng.choice(magma))
                for _ in range(rng.randrange(1, 4)):
                    stream.box((x + rng.uniform(-0.3, 0.3), y + rng.uniform(-0.24, 0.24), -1.033),
                               (rng.uniform(0.085, 0.21), rng.uniform(0.123, 0.61), 0.012), bright_magma)
                continue
            front_path = -3 <= y <= -1 and -8 <= x <= 7
            tower_base = (3 <= x <= 8 and 1 <= y <= 7)
            climb = x in (4, 5, 6) and -1 <= y < 2
            if front_path or climb:
                top = 0.0
            elif tower_base:
                top = 1.56
            else:
                top = 0.33 * rng.choice((0, 0, 1, 1, 2, 2, 3))
                if (x < -4 and y >= 2) or (x > 7 and y > 1):
                    top += 0.45 * (min(abs(x) - 3, 5) + min(y - 1, 5))
            surface = rng.choice(pavers if front_path else cap)
            earth_column(terrain, x, y, top, surface,
                         ((0.52, rng.choice(hot)), (0.74, rng.choice(rock)), (8, rng.choice(deep))))
            if not (tower_base or front_path or climb) and rng.random() < 0.52:
                for _ in range(rng.choice((1, 2, 3))):
                    dx, dy = rng.uniform(-0.33, 0.33), rng.uniform(-0.36, 0.36)
                    h = rng.uniform(0.052, 0.23)
                    cinders.box((x + dx, y + dy, top + h / 2), (rng.uniform(0.10, 0.25), 0.16, h),
                                rng.choice(hot + [ore]))
    for x, y, z0, height in ((-8.2, 4.1, 3.9, 2.92), (-7.2, 5.0, 4.2, 3.32),
                              (-6.0, 5.8, 4.0, 1.98), (-5.25, 6.8, 3.95, 2.36), (8.8, 4.1, 3.4, 1.86)):
        for i in range(6):
            width = 1.00 - i * 0.106
            height_step = height / 6
            terrain.box((x, y + 0.055 * i, z0 + (i + 0.5) * height_step),
                        (width, width * 0.91, height_step + 0.015), rng.choice(rock + cap))
    terrain.make("Terraced ironstone gorge", asset)
    stream.make("Glowing lava channel", asset)
    cinders.make("Loose basalt and glowing cinders", asset)
    crossing = Blocks()
    for i in range(14):
        px = -4.37 + i * 0.62
        pz = 0.125 + 0.085 * (1 - abs(i - 6.5) / 6.5)
        crossing.box((px, -2.08, pz), (0.614, 1.98, 0.265), rng.choice(pavers))
        for sign in (-1, 1):
            crossing.box((px, -2.08 + sign * 0.99, pz + 0.28), (0.61, 0.21, 0.33), rng.choice(deep))
            if i % 3 == 0 or i == 13:
                crossing.box((px, -2.08 + sign * 1.03, pz + 0.48), (0.26, 0.37, 0.57), rng.choice(rock))
                if i in (0, 12):
                    lantern(crossing, (px, -2.08 + sign * 1.03, pz + 0.84), 0.25)
    for px in (-2.93, 2.19):
        crossing.box((px, -2.08, -0.49), (0.52, 2.10, 1.02), deep[0])
    for i in range(8):
        crossing.box((5.05, -0.77 + i * 0.37, (i + 1) * 0.21 - 0.25), (1.93, 0.38, 0.50),
                     rng.choice(pavers))
    crossing.make("Gorge crossing and watchtower approach", asset)
    tower(asset, 5.05, 4.18, 1.56, rng)
    return scene


def configure_viewport(character_rig):
    bpy.context.view_layer.objects.active = character_rig
    for screen in bpy.data.screens:
        for area in screen.areas:
            if area.type == "VIEW_3D":
                space = area.spaces.active
                space.region_3d.view_perspective = "CAMERA"
                space.region_3d.view_camera_zoom = 9
                space.clip_end = 350
                space.shading.color_type = "MATERIAL"
                space.shading.show_cavity = True
                space.overlay.show_floor = False
                space.overlay.show_axis_x = False
                space.overlay.show_axis_y = False
                space.overlay.show_extras = False


def save_and_render():
    bpy.ops.wm.read_factory_settings(use_empty=True)
    cast = cast_scene()
    scenes = (cast, village(), cavern(), ridge())
    bpy.context.window.scene = cast
    configure_viewport(bpy.data.objects["Nori | Rig"])
    if "--thumbnail-dir" in sys.argv:
        path = Path(sys.argv[sys.argv.index("--thumbnail-dir") + 1])
        for group in bpy.data.collections:
            if group.asset_data:
                thumbnail = path / f"{group.name.split(' - ', 1)[0]}.png"
                with bpy.context.temp_override(id=group):
                    bpy.ops.ed.lib_id_load_custom_preview(filepath=str(thumbnail))
    bpy.context.preferences.filepaths.save_version = 0
    bpy.ops.wm.save_as_mainfile(filepath=str(ROOT / "Copperwild - Voxel Story Kit.blend"), compress=True)
    if "--render" not in sys.argv:
        return
    PREVIEWS.mkdir(exist_ok=True)
    cycles = bpy.context.preferences.addons["cycles"].preferences
    devices = []
    for backend in ("OPTIX", "CUDA"):
        try:
            cycles.compute_device_type = backend
            cycles.refresh_devices()
        except (RuntimeError, TypeError):
            continue
        devices = [device for device in cycles.devices if device.type == backend]
        if devices:
            for device in cycles.devices:
                device.use = device in devices
            break
    print("Preview device:", ", ".join(device.name for device in devices) or "CPU", flush=True)
    for scene in scenes:
        assert scene.camera is not None
        scene.cycles.device = "GPU" if devices else "CPU"
        scene.cycles.samples = 36
        scene.render.filepath = str(PREVIEWS / f"{scene.name.lower().replace(' ', '-')}.png")
        bpy.context.window.scene = scene
        bpy.ops.render.render(write_still=True)


if __name__ == "__main__":
    save_and_render()
