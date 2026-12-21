"""Shots: one camera per shot, bound to a timeline marker (the cut), keyed moves, and per-aspect framing.

Lens convention (both films): focal length in mm on a 36 mm sensor fitted HORIZONTALLY, planned for the
film's `ref_aspect`. When you deliver another aspect, lens_for() converts each shot's lens with `fit`:
  fit 0   keep the HEIGHT the shot showed (a 9:16 cut of a 16:9 plan is a narrow centre slice: tight)
  fit 1   keep the WIDTH (a 9:16 version of a 16:9 plan shows the same width plus much more sky/ground)
  between the two in log-tan space. Defaults: portrait-from-landscape 0.55, landscape-from-portrait 0.8.
Then per-shot overrides fix what the conversion can't (`reframe={"9:16": {...}, "portrait": {...}}`):
  fit, lens_k (multiply the lens), dpos / dtarget (shift every key, world units), keys (replace the
  move completely), shift (lens shift x, y), dof/fstop, skip (drop the shot from that aspect's cut).
"""
import math

import bpy
from mathutils import Vector

from . import motion

from .aspect import ASPECTS, resolution, ratio, kind_of, tag, lens_for  # noqa: F401


class Shot:
    def __init__(self, name, f0, cam, target, set_key):
        self.name, self.f0, self.cam, self.target, self.set = name, f0, cam, target, set_key
        self.f1 = None


class Cut:
    """film.cut.camera(...) creates a shot. Shots are ordered by start frame; a shot ends where the next starts."""

    def __init__(self, film):
        self.film = film
        self.shots = []

    def _over(self, reframe):
        if not reframe:
            return {}
        a = self.film.aspect
        o = {}
        for key in (kind_of(a), a):            # class first, then the exact aspect wins
            o.update(reframe.get(key, {}))
        return o

    def camera(self, name, f0, keys, lens=35, dof=None, fstop=2.8, shake=0.0, handheld=0.0,
               reframe=None, fit=None, set=None, clearance=0.3, focus=None, clip=(0.05, 600)):
        """keys: [(frame, (x, y, z) position, (x, y, z) look-at target[, lens]), ...]
        dof: True = focus on the target, or an object to focus on. shake: noise on the position (impacts,
        handheld). handheld: The Relay's documentary drift (position AND aim, ~0.02-0.05).
        clearance: keep the lens this far above the ground under it (never inside the grass)."""
        film = self.film
        o = self._over(reframe)
        if o.get("skip"):
            self.shots.append(Shot(name, f0, None, None, set or film.current))
            return None, None
        keys = o.get("keys", keys)
        fit = o.get("fit", fit)
        k_ = o.get("lens_k", 1.0)
        dpos, dtgt = Vector(o.get("dpos", (0, 0, 0))), Vector(o.get("dtarget", (0, 0, 0)))
        dof, fstop = o.get("dof", dof), o.get("fstop", fstop)
        st = film.sets[set or film.current]
        coll = film.camera_collection(st)
        conv = lambda L: lens_for(L, film.ref_aspect, film.aspect, fit) * k_
        data = bpy.data.cameras.new(name)
        data.lens = conv(lens)
        data.clip_start, data.clip_end = clip
        data.sensor_fit, data.sensor_width = "HORIZONTAL", 36
        if o.get("shift"):
            data.shift_x, data.shift_y = o["shift"]
        cam = bpy.data.objects.new(name, data)
        coll.objects.link(cam)
        tgt = bpy.data.objects.new(name + " target", None)
        coll.objects.link(tgt)
        trk = cam.constraints.new("TRACK_TO")
        trk.target, trk.track_axis, trk.up_axis = tgt, "TRACK_NEGATIVE_Z", "UP_Y"
        prev = motion.CTX["scene"], motion.CTX["ground"]
        motion.CTX["scene"], motion.CTX["ground"] = st.scene, st.ground_names()
        for k in keys:
            f, pos, target = k[0], Vector(k[1]) + dpos, Vector(k[2]) + dtgt
            if clearance is not None:
                gz = motion.ground_z(pos.x, pos.y, default=-1e9)
                if pos.z < gz + clearance:
                    pos.z = gz + clearance
            cam.location = pos
            cam.keyframe_insert("location", frame=f)
            tgt.location = target
            tgt.keyframe_insert("location", frame=f)
            if len(k) > 3:
                data.lens = conv(k[3])
                data.keyframe_insert("lens", frame=f)
        motion.CTX["scene"], motion.CTX["ground"] = prev
        if dof:
            data.dof.use_dof = True
            data.dof.aperture_fstop = fstop
            data.dof.focus_object = dof if isinstance(dof, bpy.types.Object) else (focus or tgt)
        for amount, objs, scale in ((shake, (cam,), 18), (handheld, (cam, tgt), 40)):
            if amount:
                for ob in objs:
                    for fc in motion.fcurves(ob):
                        if fc.data_path == "location":
                            m = fc.modifiers.new("NOISE")
                            m.scale, m.strength = scale, amount * (1 if ob is cam else .6)
                            m.phase = fc.array_index * 7.3 + (11 if ob is tgt else 0)
        m = st.scene.timeline_markers.new(name, frame=f0)
        m.camera = cam
        if st.scene.camera is None:
            st.scene.camera = cam
        shot = Shot(name, f0, cam, tgt, st.key)
        self.shots.append(shot)
        return cam, tgt

    def follow(self, name, f0, f1, subject, offset, height, lens, look_h=1.35, samples=5, **kw):
        """A tracking shot that rides beside a moving rig: camera = subject position + offset (x, y) at
        `height`, aimed at the subject at `look_h` (Poppy's 'walk past' and 'his eyes' shots)."""
        scene = bpy.context.scene
        keys = []
        for k in range(samples):
            f = round(f0 + (f1 - f0) * k / (samples - 1))
            scene.frame_set(f)
            p = subject.matrix_world.translation.copy()
            off = offset(f) if callable(offset) else offset
            keys.append((f, (p.x + off[0], p.y + off[1], height), (p.x, p.y, p.z + look_h), lens))
        return self.camera(name, f0, keys, lens=lens, **kw)

    def finish(self, end):
        """Order the shots and give each its last frame."""
        self.shots.sort(key=lambda s: s.f0)
        for a, b in zip(self.shots, self.shots[1:]):
            a.f1 = b.f0 - 1
        if self.shots:
            self.shots[-1].f1 = end
        kept = []
        for s in self.shots:                 # a shot skipped for this aspect: the previous shot runs on
            if s.cam is None:
                if kept:
                    kept[-1].f1 = s.f1
                continue
            kept.append(s)
        return kept
