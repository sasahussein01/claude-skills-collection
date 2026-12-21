"""Copperwild film engine (Maven). Inside Blender:  import cw; from cw import motion as M, poses as P, props, fx"""
try:
    import bpy  # noqa: F401
except ImportError:          # outside Blender only the pure helpers (cw.aspect) are usable
    bpy = None
if bpy is not None:
    from . import kitlib, cast, motion, poses, props, fx, sets, camera, film  # noqa: F401
    from .film import Film  # noqa: F401
