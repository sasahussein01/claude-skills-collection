import os
import sys
import math
from pathlib import Path
import bpy
from mathutils import Vector, Euler

def srgb_to_lin(c: float) -> float:
    if c <= 0.04045:
        return c / 12.92
    return ((c + 0.055) / 1.055) ** 2.4


def hex_to_rgba(h: str, alpha: float = 1.0):
    h = h.lstrip("#")
    r, g, b = int(h[0:2], 16) / 255.0, int(h[2:4], 16) / 255.0, int(h[4:6], 16) / 255.0
    return (srgb_to_lin(r), srgb_to_lin(g), srgb_to_lin(b), alpha)


_MAT_CACHE = {}
_INK_MAT = None


def get_ink_material():
    """Camera-ray-only dark charcoal ink material (#1C2028) for inverted-hull outlines without blocking sun shadows."""
    global _INK_MAT
    if _INK_MAT is not None and _INK_MAT.name in bpy.data.materials:
        return _INK_MAT
    mat = bpy.data.materials.new("Maven_Ink")
    mat.use_nodes = True
    mat.use_backface_culling = True
    if hasattr(mat, "use_backface_culling_shadow"):
        mat.use_backface_culling_shadow = True
    nt = mat.node_tree
    nt.nodes.clear()
    out = nt.nodes.new("ShaderNodeOutputMaterial")
    mix = nt.nodes.new("ShaderNodeMixShader")
    lp = nt.nodes.new("ShaderNodeLightPath")
    trans = nt.nodes.new("ShaderNodeBsdfTransparent")
    emis = nt.nodes.new("ShaderNodeEmission")
    emis.inputs["Color"].default_value = hex_to_rgba("#1C2028")
    emis.inputs["Strength"].default_value = 1.0
    nt.links.new(lp.outputs["Is Camera Ray"], mix.inputs["Fac"])
    nt.links.new(trans.outputs["BSDF"], mix.inputs[1])
    nt.links.new(emis.outputs["Emission"], mix.inputs[2])
    nt.links.new(mix.outputs["Shader"], out.inputs["Surface"])
    _INK_MAT = mat
    return mat


def toon_mat(name: str, hex_col: str, shadow_mult: float = 0.76, cool_shift: float = 0.04, flat_emissive: bool = False):
    """
    2-band constant-stepped cel shader (Diffuse -> ShaderToRGB -> Constant ColorRamp -> Emission)
    with hard shadow boundaries.
    """
    key = (name, hex_col, round(shadow_mult, 3), flat_emissive)
    if key in _MAT_CACHE and _MAT_CACHE[key].name in bpy.data.materials:
        return _MAT_CACHE[key]

    mat = bpy.data.materials.new(name)
    mat.use_nodes = True
    nt = mat.node_tree
    nt.nodes.clear()
    out = nt.nodes.new("ShaderNodeOutputMaterial")
    base = hex_to_rgba(hex_col)
    mat.diffuse_color=base

    if flat_emissive:
        emis = nt.nodes.new("ShaderNodeEmission")
        emis.inputs["Color"].default_value = base
        emis.inputs["Strength"].default_value = 1.0
        nt.links.new(emis.outputs["Emission"], out.inputs["Surface"])
        _MAT_CACHE[key] = mat
        return mat

    diff = nt.nodes.new("ShaderNodeBsdfDiffuse")
    diff.inputs["Color"].default_value = (1.0, 1.0, 1.0, 1.0)
    diff.inputs["Roughness"].default_value = 0.0

    s2r = nt.nodes.new("ShaderNodeShaderToRGB")
    ramp = nt.nodes.new("ShaderNodeValToRGB")
    ramp.color_ramp.interpolation = "CONSTANT"

    sh_r = max(0.0, base[0] * (shadow_mult - cool_shift * 0.5))
    sh_g = max(0.0, base[1] * (shadow_mult - cool_shift * 0.15))
    sh_b = min(1.0, base[2] * (shadow_mult + cool_shift * 0.6))

    ramp.color_ramp.elements[0].position = 0.0
    ramp.color_ramp.elements[0].color = (sh_r, sh_g, sh_b, 1.0)
    ramp.color_ramp.elements[1].position = 0.36
    ramp.color_ramp.elements[1].color = base

    nt.links.new(diff.outputs["BSDF"], s2r.inputs["Shader"])
    nt.links.new(s2r.outputs["Color"], ramp.inputs["Fac"])
    nt.links.new(ramp.outputs["Color"], out.inputs["Surface"])
    _MAT_CACHE[key] = mat
    return mat


def glass_mat(name: str, hex_col: str = "#D8E3EC", alpha: float = 0.24):
    alpha = alpha if alpha >= 0.35 else alpha * 0.35  # v2: near-clear panes like the ref
    key = ("glass", name, hex_col, round(alpha, 3))
    if key in _MAT_CACHE and _MAT_CACHE[key].name in bpy.data.materials:
        return _MAT_CACHE[key]
    mat = bpy.data.materials.new(name)
    mat.use_nodes = True
    if hasattr(mat, "blend_method"):
        mat.blend_method = "BLEND"
    if hasattr(mat, "surface_render_method"):
        mat.surface_render_method = "BLENDED"
    nt = mat.node_tree
    nt.nodes.clear()
    out = nt.nodes.new("ShaderNodeOutputMaterial")
    mix = nt.nodes.new("ShaderNodeMixShader")
    trans = nt.nodes.new("ShaderNodeBsdfTransparent")
    emis = nt.nodes.new("ShaderNodeEmission")
    emis.inputs["Color"].default_value = hex_to_rgba(hex_col)
    emis.inputs["Strength"].default_value = 1.0
    mix.inputs["Fac"].default_value = alpha
    nt.links.new(trans.outputs["BSDF"], mix.inputs[1])
    nt.links.new(emis.outputs["Emission"], mix.inputs[2])
    nt.links.new(mix.outputs["Shader"], out.inputs["Surface"])
    _MAT_CACHE[key] = mat
    return mat


def tile_floor_mat(name: str, tile_hex: str = "#E3DDDC", grout_hex: str = "#C7C1C2", scale: float = 1.45):
    """Procedural subtle hospital floor tile grid (1px faint grey grout, flat cel lit, zero noisy textures)."""
    mat = bpy.data.materials.new(name)
    mat.use_nodes = True
    nt = mat.node_tree
    nt.nodes.clear()
    out = nt.nodes.new("ShaderNodeOutputMaterial")
    tex_coord = nt.nodes.new("ShaderNodeTexCoord")
    brick = nt.nodes.new("ShaderNodeTexBrick")
    brick.offset = 0.0
    brick.inputs["Scale"].default_value = scale
    brick.inputs["Mortar Size"].default_value = 0.012
    brick.inputs["Mortar Smooth"].default_value = 0.0
    brick.inputs["Bias"].default_value = 0.0
    brick.inputs["Brick Width"].default_value = 1.0
    brick.inputs["Row Height"].default_value = 1.0
    brick.inputs["Color1"].default_value = hex_to_rgba(tile_hex)
    brick.inputs["Color2"].default_value = hex_to_rgba(tile_hex)
    brick.inputs["Mortar"].default_value = hex_to_rgba(grout_hex)

    diff = nt.nodes.new("ShaderNodeBsdfDiffuse")
    s2r = nt.nodes.new("ShaderNodeShaderToRGB")
    ramp = nt.nodes.new("ShaderNodeValToRGB")
    ramp.color_ramp.interpolation = "CONSTANT"
    ramp.color_ramp.elements[0].position = 0.0
    ramp.color_ramp.elements[0].color = (0.72, 0.73, 0.78, 1.0)
    ramp.color_ramp.elements[1].position = 0.34
    ramp.color_ramp.elements[1].color = (1.0, 1.0, 1.0, 1.0)

    mult = nt.nodes.new("ShaderNodeMix")
    mult.data_type = "RGBA"
    mult.blend_type = "MULTIPLY"
    mult.inputs["Factor"].default_value = 1.0

    nt.links.new(tex_coord.outputs["Object"], brick.inputs["Vector"])
    nt.links.new(diff.outputs["BSDF"], s2r.inputs["Shader"])
    nt.links.new(s2r.outputs["Color"], ramp.inputs["Fac"])
    nt.links.new(brick.outputs["Color"], mult.inputs[6])
    nt.links.new(ramp.outputs["Color"], mult.inputs[7])
    nt.links.new(mult.outputs[2], out.inputs["Surface"])
    return mat


def add_ink_hull(obj, thickness: float = 0.0065):
    """Adds inverted-hull solidify outline so rounded/organic characters get crisp 3.5-4.0px comic silhouettes."""
    ink = get_ink_material()
    if ink.name not in [m.name for m in obj.data.materials if m]:
        obj.data.materials.append(ink)
    ink_idx = len(obj.data.materials) - 1
    mod = obj.modifiers.new("InkOutline", "SOLIDIFY")
    mod.thickness = thickness
    mod.offset = 1.0
    mod.use_flip_normals = True
    mod.material_offset = ink_idx
    mod.use_rim = False



import bmesh
from mathutils import Matrix
def primitive(name,loc,rot,scale,op,**params):
    mesh=bpy.data.meshes.new(name)
    bm=bmesh.new()
    op(bm,**params)
    bmesh.ops.scale(bm,vec=scale,verts=list(bm.verts))
    bm.to_mesh(mesh)
    bm.free()
    ob=bpy.data.objects.new(name,mesh)
    bpy.context.collection.objects.link(ob)
    ob.location=loc
    ob.rotation_euler=rot
    return ob

def prim_box(name, size, loc=(0, 0, 0), rot=(0, 0, 0), mat=None, parent=None, bevel_w=0.0, ink=0.0):
    ob=primitive(name,loc,rot,size,bmesh.ops.create_cube,size=1.0)
    if bevel_w > 0:
        bev = ob.modifiers.new("Bev", "BEVEL")
        bev.width = bevel_w
        bev.segments = 2
    if mat:
        ob.data.materials.append(mat)
    if ink > 0:
        add_ink_hull(ob, ink)
    if parent:
        ob.parent = parent
    return ob


def prim_cyl(name, r, h, loc=(0, 0, 0), rot=(0, 0, 0), segs=16, mat=None, parent=None, smooth=True, ink=0.0055):
    ob=primitive(name,loc,rot,(1,1,1),bmesh.ops.create_cone,segments=segs,radius1=r,radius2=r,depth=h,cap_ends=True)
    if smooth:
        for p in ob.data.polygons:
            p.use_smooth = True
    if mat:
        ob.data.materials.append(mat)
    if ink > 0:
        add_ink_hull(ob, ink)
    if parent:
        ob.parent = parent
    return ob


def prim_sphere(name, r, loc=(0, 0, 0), scale=(1, 1, 1), segs=18, rings=12, mat=None, parent=None, smooth=True, ink=0.0055):
    ob=primitive(name,loc,(0,0,0),scale,bmesh.ops.create_uvsphere,u_segments=segs,v_segments=rings,radius=r)
    if smooth:
        for p in ob.data.polygons:
            p.use_smooth = True
    if mat:
        ob.data.materials.append(mat)
    if ink > 0:
        add_ink_hull(ob, ink)
    if parent:
        ob.parent = parent
    return ob


def prim_cone(name, r_bot, r_top, h, loc=(0, 0, 0), rot=(0, 0, 0), segs=24, mat=None, parent=None, ink=0.0055, sy=1.0, caps=True):
    """Smooth tapered limb/torso segment (v2: replaces flat 12-sided boxes so bodies read rounded like the ref)."""
    ob=primitive(name,loc,rot,(1,sy,1),bmesh.ops.create_cone,segments=segs,radius1=r_bot,radius2=r_top,depth=h,cap_ends=caps)
    for p in ob.data.polygons:
        p.use_smooth = True
    if mat:
        ob.data.materials.append(mat)
    if ink > 0:
        add_ink_hull(ob, ink)
    if parent:
        ob.parent = parent
    return ob


def prim_tri(name, pts, mat=None, parent=None):
    me = bpy.data.meshes.new(name)
    me.from_pydata(pts, [], [list(range(len(pts)))])
    ob = bpy.data.objects.new(name, me)
    bpy.context.collection.objects.link(ob)
    if mat:
        me.materials.append(mat)
    if parent:
        ob.parent = parent
    return ob


def make_empty(name, loc=(0, 0, 0), parent=None):
    em = bpy.data.objects.new(name, None)
    em.empty_display_size = 0.08
    em.location = loc
    bpy.context.collection.objects.link(em)
    if parent:
        em.parent = parent
    return em


class ToonActor:
    """
    Articulated 7.2-head Maven Cel-Shaded Character Rig.
    Faceted-comic low/mid-poly scrub torso & limbs (12-14 sides so crease lines & crisp silhouettes match Ref #1),
    expressive cartoon face (thick arched brows, sclera + dark pupils, 2-stroke nose bridge, plum/dark mouth),
    and full FK joint pivots (root,pelvis,torso,head,armL,armR,foreL,foreR,legL,legR).
    """
    def __init__(self, name: str, cfg: dict):
        self.name = name
        self.cfg = cfg
        self.root = make_empty(f"{name}_root")
        self.hips = make_empty(f"{name}_hips", loc=(0, 0, 0.90), parent=self.root)
        self.chest = make_empty(f"{name}_chest", loc=(0, 0, 0.22), parent=self.hips)
        self.neck = make_empty(f"{name}_neck", loc=(0, 0, 0.34), parent=self.chest)
        self.head_piv = make_empty(f"{name}_head_piv", loc=(0, 0, 0.06), parent=self.neck)

        sh_x = cfg.get("shoulder_w", 0.184)
        self.armL = make_empty(f"{name}_armL", loc=(-sh_x, 0, 0.265), parent=self.chest)
        self.foreL = make_empty(f"{name}_foreL", loc=(0, 0, -0.27), parent=self.armL)
        self.armR = make_empty(f"{name}_armR", loc=( sh_x, 0, 0.265), parent=self.chest)
        self.foreR = make_empty(f"{name}_foreR", loc=(0, 0, -0.27), parent=self.armR)

        self.legL = make_empty(f"{name}_legL", loc=(-0.10, 0, -0.02), parent=self.hips)
        self.legR = make_empty(f"{name}_legR", loc=( 0.10, 0, -0.02), parent=self.hips)

        self._build_meshes(cfg)

    def _build_meshes(self, cfg):
        m_skin = toon_mat(f"{self.name}_skin", cfg.get("skin", "#E5B293"))
        m_top = toon_mat(f"{self.name}_top", cfg.get("top", "#6C9BB8"))
        m_under = toon_mat(f"{self.name}_under", cfg.get("under", cfg.get("skin", "#E5B293")))
        m_pants = toon_mat(f"{self.name}_pants", cfg.get("pants", "#5B86A4"))
        m_shoe = toon_mat(f"{self.name}_shoe", cfg.get("shoes", "#F2F2F4"))
        m_hair = toon_mat(f"{self.name}_hair", cfg.get("hair", "#C95A2E"))
        m_glove = toon_mat(f"{self.name}_glove", cfg["glove"]) if cfg.get("glove") else m_skin
        m_ink = toon_mat(f"{self.name}_inkf", "#1C2028", flat_emissive=True)
        m_white = toon_mat(f"{self.name}_wht", "#F6F6F8", flat_emissive=True)
        m_lip = toon_mat(f"{self.name}_lip", cfg.get("lip", "#8C303E"))

        sw = cfg.get("shoulder_w", 0.184) / 0.205
        prim_cone(f"{self.name}_pelvis_m", 0.159, 0.143, 0.122, loc=(0, 0, 0.02), mat=m_pants, parent=self.hips, ink=0.006, sy=0.74, caps=False)
        prim_cone(f"{self.name}_hem_m", 0.197, 0.17 * sw, 0.248, loc=(0, 0, 0.092), mat=m_top, parent=self.hips, ink=0.0065, sy=0.72)
        prim_cone(f"{self.name}_torso_m", 0.165 * sw, 0.204 * sw, 0.24, loc=(0, 0, 0.12), mat=m_top, parent=self.chest, ink=0.0065, sy=0.60, caps=False)
        prim_sphere(f"{self.name}_shoulders_m", 0.208 * sw, loc=(0, 0, 0.235), scale=(1.0, 0.58, 0.42), segs=24, rings=14, mat=m_top, parent=self.chest, ink=0.0065)

        if cfg.get("turtleneck"):
            prim_cyl(f"{self.name}_tneck", 0.062, 0.09, loc=(0, -0.005, 0.31), segs=18, mat=m_under, parent=self.chest, ink=0.004)
        else:
            prim_tri(f"{self.name}_vneck", [(-0.055, -0.121, 0.300), (0.055, -0.121, 0.300), (0.0, -0.124, 0.184)], mat=m_skin, parent=self.chest)

        if cfg.get("has_badge"):
            prim_box(f"{self.name}_badge", (0.055, 0.015, 0.075), loc=(0.075, -0.118, 0.17), mat=m_white, parent=self.chest, ink=0.0025)
            prim_box(f"{self.name}_badge_pic", (0.032, 0.018, 0.032), loc=(0.075, -0.121, 0.185), mat=toon_mat(f"{self.name}_bp", "#4E7AB5", flat_emissive=True), parent=self.chest)

        prim_cyl(f"{self.name}_neck_m", 0.056, 0.10, loc=(0, 0, 0.02), segs=14, mat=m_skin, parent=self.neck, ink=0.005)
        prim_sphere(f"{self.name}_head_m", 0.118, loc=(0, 0, 0.115), scale=(0.94, 0.96, 1.15), segs=20, rings=14, mat=m_skin, parent=self.head_piv, ink=0.006)
        prim_sphere(f"{self.name}_earL", 0.026, loc=(-0.105, 0.01, 0.11), scale=(0.5, 0.8, 1.1), mat=m_skin, parent=self.head_piv, ink=0.004)
        prim_sphere(f"{self.name}_earR", 0.026, loc=( 0.105, 0.01, 0.11), scale=(0.5, 0.8, 1.1), mat=m_skin, parent=self.head_piv, ink=0.004)

        for side, sx in [("L", -0.040), ("R", 0.040)]:
            prim_sphere(f"{self.name}_eyeW_{side}", 0.020, loc=(sx, -0.102, 0.128), scale=(1.1, 0.45, 0.82), mat=m_white, parent=self.head_piv, ink=0.002)
            prim_sphere(f"{self.name}_pupil_{side}", 0.011, loc=(sx, -0.109, 0.128), scale=(0.95, 0.45, 0.95), mat=m_ink, parent=self.head_piv, ink=0.0)
            prim_box(f"{self.name}_brow_{side}", (0.040, 0.012, 0.010), loc=(sx, -0.107, 0.158), rot=(0, math.radians(-8 if side=="L" else 8), 0), mat=m_ink, parent=self.head_piv)

        prim_sphere(f"{self.name}_nose", 0.016, loc=(0, -0.116, 0.102), scale=(0.65, 0.85, 1.05), mat=m_skin, parent=self.head_piv, ink=0.003)
        self.mouth = prim_sphere(f"{self.name}_mouth", 0.024, loc=(0, -0.106, 0.066), scale=(1.15, 0.45, 0.30), mat=m_lip, parent=self.head_piv, ink=0.002)

        if cfg.get("glasses"):
            g_mat = toon_mat(f"{self.name}_glf", "#181A22", flat_emissive=True)
            lens_mat = glass_mat(f"{self.name}_gll", cfg.get("lens_hex", "#4A6B82"), alpha=0.38)
            for side, sx in [("L", -0.042), ("R", 0.042)]:
                prim_box(f"{self.name}_gframe_{side}", (0.056, 0.012, 0.034), loc=(sx, -0.114, 0.128), mat=lens_mat, parent=self.head_piv, ink=0.0035)
            prim_box(f"{self.name}_gbridge", (0.024, 0.010, 0.007), loc=(0, -0.116, 0.132), mat=g_mat, parent=self.head_piv)

        hstyle = cfg.get("hair_style", "short")
        if hstyle == "bun":
            prim_sphere(f"{self.name}_hair_cap", 0.123, loc=(0, 0.042, 0.157), scale=(0.95, 1.02, 1.02), mat=m_hair, parent=self.head_piv, ink=0.0055)
            prim_sphere(f"{self.name}_hair_bun", 0.058, loc=(0, 0.105, 0.184), mat=m_hair, parent=self.head_piv, ink=0.005)
        elif hstyle == "bob":
            prim_sphere(f"{self.name}_hair_bob", 0.128, loc=(0, 0.053, 0.136), scale=(1.02, 1.04, 1.08), mat=m_hair, parent=self.head_piv, ink=0.0055)
        else:
            prim_sphere(f"{self.name}_hair_short", 0.122, loc=(0, 0.042, 0.165), scale=(0.94, 1.00, 0.95), mat=m_hair, parent=self.head_piv, ink=0.0055)

        long_under = cfg.get("long_under_sleeves", False)
        for piv_u, piv_f, tag in [(self.armL, self.foreL, "L"), (self.armR, self.foreR, "R")]:
            prim_sphere(f"{self.name}_shcap_{tag}", 0.068, loc=(0, 0, -0.018), scale=(1.0, 1.0, 0.9), mat=m_top, parent=piv_u, ink=0.0055)
            prim_cone(f"{self.name}_sleeve_{tag}", 0.062, 0.069, 0.15, loc=(0, 0, -0.08), mat=m_top, parent=piv_u, ink=0.0055)
            prim_cone(f"{self.name}_uarm_{tag}", 0.036, 0.040, 0.14, loc=(0, 0, -0.20), segs=18, mat=(m_under if long_under else m_skin), parent=piv_u, ink=0.005, caps=False)
            prim_sphere(f"{self.name}_elbow_{tag}", 0.037, loc=(0, 0, 0.0), mat=(m_under if long_under else m_skin), parent=piv_f, ink=0.0)
            prim_cone(f"{self.name}_farm_{tag}", 0.030, 0.036, 0.22, loc=(0, 0, -0.11), segs=18, mat=(m_under if long_under else m_skin), parent=piv_f, ink=0.005, caps=False)
            prim_sphere(f"{self.name}_hand_{tag}", 0.040, loc=(0, 0, -0.245), scale=(0.94, 0.57, 1.15), mat=m_glove, parent=piv_f, ink=0.005)
            prim_sphere(f"{self.name}_thumb_{tag}", 0.016, loc=(0, -0.030, -0.225), scale=(0.8, 1.0, 1.4), mat=m_glove, parent=piv_f, ink=0.003)

        for piv_l, tag in [(self.legL, "L"), (self.legR, "R")]:
            prim_cone(f"{self.name}_thigh_{tag}", 0.078, 0.085, 0.42, loc=(0, 0, -0.20), mat=m_pants, parent=piv_l, ink=0.006, caps=False)
            prim_cone(f"{self.name}_shin_{tag}", 0.078, 0.078, 0.40, loc=(0, 0, -0.60), mat=m_pants, parent=piv_l, ink=0.006, caps=False)
            prim_sphere(f"{self.name}_shoe_{tag}", 0.062, loc=(0, -0.040, -0.835), scale=(0.80, 1.55, 0.62), mat=m_shoe, parent=piv_l, ink=0.0055)

    def reset_pose(self):
        self.root.hide_render = False
        self.root.location = (0, 0, 0)
        self.root.rotation_euler = (0, 0, 0)
        self.hips.location = (0, 0, 0.90)
        self.hips.rotation_euler = (0, 0, 0)
        self.chest.rotation_euler = (0, 0, 0)
        self.head_piv.rotation_euler = (0, 0, 0)
        self.armL.rotation_euler = (0, math.radians(6), 0)
        self.armR.rotation_euler = (0, math.radians(-6), 0)
        self.foreL.rotation_euler = (math.radians(8), 0, 0)
        self.foreR.rotation_euler = (math.radians(8), 0, 0)
        self.legL.rotation_euler = (0, 0, 0)
        self.legR.rotation_euler = (0, 0, 0)

    def walk_pose(self, phase: float, stride_deg: float = 24.0):
        s = math.sin(phase)
        b = abs(math.cos(phase)) * 0.022
        self.hips.location = (0, 0, 0.90 + b)
        self.legL.rotation_euler = (math.radians(s * stride_deg), 0, 0)
        self.legR.rotation_euler = (math.radians(-s * stride_deg), 0, 0)
        self.armL.rotation_euler = (math.radians(-s * stride_deg * 0.7), math.radians(7), 0)
        self.armR.rotation_euler = (math.radians(s * stride_deg * 0.7), math.radians(-7), 0)
        self.foreL.rotation_euler = (math.radians(14), 0, 0)
        self.foreR.rotation_euler = (math.radians(14), 0, 0)



def smoothstep(t: float) -> float:
    t = max(0.0, min(1.0, t))
    return t * t * (3.0 - 2.0 * t)


def ease_in(t: float) -> float:
    t = max(0.0, min(1.0, t))
    return t * t


def ease_out(t: float) -> float:
    t = max(0.0, min(1.0, t))
    return 1.0 - (1.0 - t) ** 2.4


def lerp(a: float, b: float, t: float) -> float:
    return a + (b - a) * t


def lerp_v(v0, v1, t: float):
    return (lerp(v0[0], v1[0], t), lerp(v0[1], v1[1], t), lerp(v0[2], v1[2], t))


class Stage:
    def setup_render_settings(self):
        bpy.ops.wm.read_factory_settings(use_empty=True)
        sc = bpy.context.scene
        for eng in ["BLENDER_EEVEE_NEXT", "BLENDER_EEVEE"]:
            try:
                sc.render.engine = eng
                break
            except Exception:
                pass

        sc.render.resolution_x = 1080
        sc.render.resolution_y = 1920
        sc.render.resolution_percentage = 100
        sc.render.fps = 60
        sc.render.fps_base = 1.0
        sc.render.image_settings.file_format = "JPEG"
        sc.render.image_settings.quality = 94

        sc.view_settings.view_transform = "Standard"
        sc.view_settings.look = "None"
        sc.view_settings.exposure = 0.0
        sc.view_settings.gamma = 1.0

        sc.render.use_freestyle=False
        sc.render.use_persistent_data=True
        if hasattr(sc, "eevee"):
            if hasattr(sc.eevee, "taa_render_samples"):
                sc.eevee.taa_render_samples = 6
            if hasattr(sc.eevee, "use_raytracing"):
                sc.eevee.use_raytracing = False

        world = bpy.data.worlds.new("MavenWorld")
        world.use_nodes = True
        bg = world.node_tree.nodes.get("Background")
        if bg:
            bg.inputs["Color"].default_value = hex_to_rgba("#DCE2EA")
            bg.inputs["Strength"].default_value = 0.42
        sc.world = world

        sun_data = bpy.data.lights.new("MavenSun", type="SUN")
        sun_data.energy = 2.65
        sun_data.angle = math.radians(0.6)  # Razor-crisp shadow edge
        sun_ob = bpy.data.objects.new("MavenSun", sun_data)
        bpy.context.collection.objects.link(sun_ob)
        sun_ob.rotation_euler = (math.radians(46), math.radians(18), math.radians(34))
        self.sun = sun_ob

        cam_data = bpy.data.cameras.new("MainCam")
        cam_data.lens = 42.0
        cam_data.clip_start = 0.08
        cam_data.clip_end = 80.0
        self.cam = bpy.data.objects.new("MainCam", cam_data)
        bpy.context.collection.objects.link(self.cam)
        sc.camera = self.cam

        self.cam_target = make_empty("CamTarget")
        trk = self.cam.constraints.new(type="TRACK_TO")
        trk.target = self.cam_target
        trk.track_axis = "TRACK_NEGATIVE_Z"
        trk.up_axis = "UP_Y"



