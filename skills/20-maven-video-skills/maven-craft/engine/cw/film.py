"""Film: one object a project's shots.py talks to.

    def build(film):
        v = film.set("village", light="sunset", extend=True)
        nori = film.cast("Nori")                 # cast.json can recolour / duplicate / define characters
        cw.motion.walk(nori.rig, film.F(1), film.F(4), [(-5, -2), (3, -2)], gait="run", ground="auto")
        film.cut.camera("S1 run", 1, [(1, (-3, -5, 1.3), (-4, -2, 1.1), 32)], handheld=.03)
        film.caption(1.0, 3.5, "THE RELAY", kind="title")
        return film.F(8)                          # last frame

Everything is deterministic: the scripts are the source of truth and every build writes a fresh,
editable .blend per delivery aspect (open it in Blender to look around, scrub, tweak a key and copy the
number back into shots.py).
"""
import json
import os
import sys
from pathlib import Path

import bpy

from . import kitlib, motion, fx, cast as castlib, sets as setlib, camera as camlib


class Film:
    def __init__(self, project, aspect=None, quality="final"):
        self.dir = Path(project).resolve()
        self.cfg = json.loads((self.dir / "film.json").read_text(encoding="utf-8"))
        cfg = self.cfg
        self.slug = cfg.get("slug", self.dir.name)
        self.title = cfg.get("title", self.slug)
        self.fps = int(cfg.get("fps", 24))
        aspects = cfg.get("aspects") or [cfg.get("aspect", "9:16")]
        self.aspect = aspect or aspects[0]
        self.ref_aspect = cfg.get("ref_aspect", aspects[0])
        self.mode = cfg.get("mode", "silent")            # silent | narrated
        self.quality = quality
        rd = cfg.get("render_dir") or os.environ.get("COPPERWILD_RENDER") and str(Path(os.environ["COPPERWILD_RENDER"]) / self.slug)
        self.render_root = Path(os.path.expandvars(rd)) if rd else self.dir / "render"
        self.tag = camlib.tag(self.aspect)
        self.out = self.dir / "out"
        self.sets, self.current, self.toons = {}, None, {}
        self.cut = camlib.Cut(self)
        self.state, self.captions = {}, []
        self.cast_specs = {}
        p = self.dir / "cast.json"
        if p.exists():
            self.cast_specs = {k: v for k, v in json.loads(p.read_text(encoding="utf-8")).items() if not k.startswith("_")}
        self.vo_lines = []
        lines = self.dir / cfg.get("vo", {}).get("lines", "out/vo_lines.json")
        if lines.exists():
            self.vo_lines = json.loads(lines.read_text(encoding="utf-8"))

    # ------------------------------------------------------------ time
    def F(self, sec):
        return int(round(sec * self.fps)) + 1

    def line(self, i):
        """(start, end) seconds of voice-over line i (narrated films; from tools/copperwild.py vo)."""
        ln = self.vo_lines[i]
        return ln["t0"], ln["t1"]

    def cue(self, frame, kind, id_, weight=1.0, variant=None, pan=0.0, dur=None):
        return motion.cue(frame, kind, id_, weight, variant, pan, dur)

    def caption(self, t0, t1, text, kind="line", **style):
        """kind: title | line | end | label. Times in seconds. Extra style keys go to the ASS writer."""
        self.captions.append({"t0": t0, "t1": t1, "kind": kind, "text": text, **style})

    # ------------------------------------------------------------ setup
    def setup(self):
        bpy.ops.wm.read_factory_settings(use_empty=True)
        kitlib.reset()
        motion.CUES.clear()
        motion.CTX.update(fps=self.fps, scene=None, ground=set())
        fx.FLASH.clear()
        return self

    def render_settings(self, scene):
        r = scene.render
        r.resolution_x, r.resolution_y = camlib.resolution(self.aspect)
        r.resolution_percentage = 100
        r.fps = self.fps
        r.use_persistent_data = True
        r.image_settings.file_format = "PNG"
        r.image_settings.color_mode = "RGB"
        r.use_overwrite, r.use_placeholder = False, True
        scene.view_settings.view_transform = "AgX"
        scene.view_settings.look = self.cfg.get("look", "AgX - Medium High Contrast")
        eng = self.cfg.get("engine", "cycles")
        if eng == "eevee":
            r.engine = "BLENDER_EEVEE"
            scene.eevee.taa_render_samples = int(self.cfg.get("samples", 16))
            r.use_motion_blur = True
            r.motion_blur_shutter = .28                      # The Relay's look
        else:
            r.engine = "CYCLES"
            scene.cycles.samples = int(self.cfg.get("samples", 32))
            scene.cycles.use_denoising = True
            scene.cycles.denoiser = "OPENIMAGEDENOISE"
            scene.cycles.denoising_use_gpu = True             # 32 spp + GPU OIDN: ~1.3 s/frame at 1080p (Poppy)
            r.use_motion_blur = bool(self.cfg.get("motion_blur", False))
            kitlib.select_device(scene)

    # ------------------------------------------------------------ sets
    def set(self, key, light=None, keep_floor=True, extend=False, builder=None):
        """Build (once) and switch to a set. Returns the sets.Set."""
        if key in self.sets:
            return self.use(key)
        if builder:
            mod, fn = builder.rsplit(".", 1)
            if str(self.dir) not in sys.path:
                sys.path.insert(0, str(self.dir))
            scene = getattr(__import__(mod, fromlist=[fn]), fn)(self)
            st = setlib.Set(key, scene, scene.collection.children[0] if scene.collection.children else None)
        else:
            st = setlib.build(key, light=light or self.cfg.get("light", "kit"), keep_floor=keep_floor, extend=extend)
        scene = st.scene
        scene.name = f"{len(self.sets) + 1:02d} {st.title}"
        self.render_settings(scene)
        st.cast_coll = kitlib.new_collection(scene.collection, f"{st.title} | Cast")
        st.fx = kitlib.new_collection(scene.collection, f"{st.title} | Props and effects")
        st.cams = kitlib.new_collection(scene.collection, f"{st.title} | Shot cameras")
        self.sets[key] = st
        return self.use(key)

    def use(self, key):
        st = self.sets[key]
        self.current = key
        bpy.context.window.scene = st.scene
        motion.CTX.update(scene=st.scene, ground=st.ground_names())
        return st

    @property
    def here(self):
        return self.sets[self.current]

    @property
    def fx(self):
        """Collection for props and effects in the current set."""
        return self.here.fx

    def camera_collection(self, st):
        return st.cams

    # ------------------------------------------------------------ cast
    def cast(self, name, spec=None, at=None, yaw=0):
        """Build a character (once) into the current set. spec overrides cast.json[name].
        at=(x, y[, z]) places it (unkeyed) and yaw faces it. Use appear() to use it in another set too."""
        if name in self.toons:
            self.appear(name, self.current)
            return self.toons[name]
        sp = {**self.cast_specs.get(name, {}), **(spec or {})}
        t = castlib.build(self.here.cast_coll, name, sp, project_dir=self.dir)
        t.sets = {self.current}
        self.toons[name] = t
        if at is not None:
            t.rig.location = (*at[:2], at[2] if len(at) > 2 else motion.ground_z(at[0], at[1]))
            t.rig.rotation_euler.z = __import__("math").radians(yaw)
        return t

    def appear(self, name, set_key):
        t = self.toons[name]
        st = self.sets[set_key]
        if t.group.name not in st.cast_coll.children:
            st.cast_coll.children.link(t.group)
        t.sets.add(set_key)
        return t

    def offstage(self, t, until, keep=()):
        """Hidden from frame 1 until `until` (a character keyed later would otherwise stand at its first
        key from frame 1)."""
        motion.hide_toon(t, 1, True, keep)
        motion.hide_toon(t, until, False, keep)

    # ------------------------------------------------------------ finish
    def finish(self, end):
        shots = self.cut.finish(end)
        by_set = {}
        for s in shots:
            by_set.setdefault(s.set, []).append(s)
        for key, ss in by_set.items():
            sc = self.sets[key].scene
            sc.frame_start, sc.frame_end = min(s.f0 for s in ss), max(s.f1 for s in ss)
        self.out.mkdir(parents=True, exist_ok=True)
        rdir = self.render_root / self.tag
        rdir.mkdir(parents=True, exist_ok=True)
        blend = self.render_root / f"{self.slug}_{self.tag}.blend"
        info = {"title": self.title, "slug": self.slug, "aspect": self.aspect, "fps": self.fps, "end": end,
                "resolution": camlib.resolution(self.aspect), "blend": str(blend), "frames": str(rdir / "frames"),
                "shots": [{"name": s.name, "set": s.set, "scene": self.sets[s.set].scene.name, "f0": s.f0, "f1": s.f1,
                           "camera": s.cam.name} for s in shots]}
        (self.out / f"shots_{self.tag}.json").write_text(json.dumps(info, indent=1), encoding="utf-8")
        ev = sorted(({**e, "f": e["f"] - 1} for e in motion.CUES), key=lambda e: e["f"])   # 0-based: t = f / fps
        (self.out / "cues.json").write_text(json.dumps({"fps": self.fps, "total": end, "events": ev}, indent=0), encoding="utf-8")
        caps = list(self.captions)
        p = self.dir / self.cfg.get("captions", "captions.json")
        if p.exists():
            caps += [c for c in json.loads(p.read_text(encoding="utf-8")) if isinstance(c, dict)]
        (self.out / "captions.json").write_text(json.dumps(sorted(caps, key=lambda c: c["t0"]), indent=1, ensure_ascii=False), encoding="utf-8")
        self._edit_scene(shots, end)
        return info

    def _edit_scene(self, shots, end):
        """'00 Edit': the cut as scene strips (+ the soundtrack / voice for scrubbing), like The Relay's file."""
        try:
            ed_scene = bpy.data.scenes.new("00 Edit")
            self.render_settings(ed_scene)
            ed_scene.frame_start, ed_scene.frame_end = 1, end
            ed = ed_scene.sequence_editor_create()
            for s in shots:
                sc = self.sets[s.set].scene
                st = ed.strips.new_scene(s.name, sc, 2, sc.frame_start)
                st.scene_camera = s.cam
                st.frame_final_start, st.frame_final_end = s.f0, s.f1 + 1
            for i, rel in enumerate((self.cfg.get("vo", {}).get("file"), self.cfg.get("soundtrack"))):
                if rel and (self.dir / rel).exists():
                    ed.strips.new_sound(Path(rel).stem, str(self.dir / rel), 1 + i, 1)
            bpy.context.window.scene = ed_scene
        except Exception as e:      # convenience only: never break a build over it
            print("edit scene skipped:", e)

    def save(self, path=None):
        path = Path(path or (self.render_root / f"{self.slug}_{self.tag}.blend"))
        path.parent.mkdir(parents=True, exist_ok=True)
        bpy.context.preferences.filepaths.save_version = 0
        bpy.ops.wm.save_as_mainfile(filepath=str(path), compress=True)
        return path
