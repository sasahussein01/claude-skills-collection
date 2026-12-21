"""Load the Copperwild kit builders bundled with this skill (<skill>/kit).

Everything the films build (blocks, materials, rigs, sets) goes through the kit's own
procedural builders, so new work matches the kit's look. One shared module instance:
`base` is the build_kit.py module that build_expansion.py loaded, so the material cache
(base.PALETTES) is shared by everything.
"""
import importlib.util
import sys
from pathlib import Path

import bpy

SKILL = Path(__file__).resolve().parents[2]
KIT = SKILL / "kit"
sys.dont_write_bytecode = True


def _load(name, path):
    spec = importlib.util.spec_from_file_location(name, path)
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    return mod


exp = _load("copperwild_expansion", KIT / "expanded" / "build_expansion.py")
base = exp.base                       # build_kit.py, loaded once by the expansion
mon = _load("copperwild_monsters", KIT / "expanded" / "monster_villains.py")
Blocks = base.Blocks
CAST_SCALE = base.CAST_SCALE          # 0.52: the kit's human scale (a person is ~1.8 units tall)


def reset():
    """Call after bpy.ops.wm.read_factory_settings: drop cached (now dead) materials and
    recreate the shared face materials the expansion's Character class needs."""
    base.PALETTES.clear()
    exp.INK = mat("Cast / soot ink", "282635", .08)
    exp.IVORY = mat("Cast / clean highlights", "eee9d7", .03)
    exp.METAL = mat("Cast / forged brass", "bc8b52", .18, 0, .46)


def mat(name, color, shade=0.2, glow=0.0, rough=0.76):
    """A kit material: hex colour, per-voxel shade variation, emission, roughness (cached by name)."""
    return base.material(name, color, shade, glow, rough)


def swatch(name, colors, shade=0.19):
    return base.swatch(name, colors, shade)


def new_collection(parent, name):
    c = bpy.data.collections.new(name)
    parent.children.link(c)
    return c


def select_device(scene):
    """OPTIX -> CUDA -> CPU, the kit's own device picker."""
    scene.cycles.device = exp.select_preview_device()
    return scene.cycles.device
