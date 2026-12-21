"""Build The Last Poppy scene. Usage:
blender -b -P build.py -- [--save] [--still name] [--render start end]"""
import sys, math, importlib
from pathlib import Path
HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import bpy
from mathutils import Vector
import kit, world
from kit import base, exp

ARGS = sys.argv[sys.argv.index("--") + 1:] if "--" in sys.argv else []
OUT = Path(__import__("os").environ.get("LAST_POPPY_RENDER", str(HERE.parent / "render")))


def setup():
    bpy.ops.wm.read_factory_settings(use_empty=True)
    kit.init_kit_globals()
    scene = base.village()
    scene.name = "Film"
    bpy.context.window.scene = scene
    exp.waterworks(scene)
    # drop the kit's studio lights, cameras and cyclorama: the film has its own
    studio = scene.collection.children["Copperbank Village | Cameras and lights"]
    for o in list(studio.objects):
        bpy.data.objects.remove(o)
    asset = scene.collection.children["Copperbank Village"]
    world.extend_valley(asset)
    world.extra_cottages(asset)
    fx = kit.new_collection(scene.collection, "Film | lights and sky")
    sun, fill = world.lighting(scene, fx)
    sky, ramp, bg = world.sky_world(scene)
    vsun = world.voxel_sun(fx)
    cast = kit.new_collection(scene.collection, "Film | cast")
    T = {}
    T["Lia"] = kit.build_lia(cast)
    T["Golem"] = kit.build_golem(cast)
    T["Player"] = kit.build_player(cast)
    for n in ("Brin", "Nori", "Fenn", "Cora", "Tavi"):
        T[n] = kit.build_villager(cast, n)
    vault_coll = kit.new_collection(scene.collection, "Film | vault")
    world.vault(vault_coll)
    T["_vault"] = vault_coll
    mix, moon, star = world.night_system(scene, fx, ramp, bg)
    T["_sky"] = dict(mix=mix, bg=bg, sun=sun, fill=fill, moon=moon, star=star, vsun=vsun)
    r = scene.render
    r.resolution_x, r.resolution_y = 1920, 1080
    r.fps = 24
    scene.render.engine = "CYCLES"
    scene.cycles.samples = 32
    scene.cycles.use_denoising = True
    scene.cycles.denoiser = "OPENIMAGEDENOISE"
    scene.cycles.denoising_use_gpu = True
    scene.view_settings.view_transform = "AgX"
    scene.view_settings.look = "AgX - Medium High Contrast"
    prefs = bpy.context.preferences.addons["cycles"].preferences
    prefs.compute_device_type = "OPTIX"
    prefs.refresh_devices()
    for d in prefs.devices:
        d.use = d.type == "OPTIX"
    scene.cycles.device = "GPU"
    return scene, T


def cam(scene, name, pos, target, lens=35, coll=None):
    data = bpy.data.cameras.new(name)
    data.lens = lens
    data.clip_end = 500
    data.sensor_fit = "HORIZONTAL"
    o = bpy.data.objects.new(name, data)
    (coll or scene.collection).objects.link(o)
    o.location = pos
    base.aim(o, target)
    return o


def common(scene, T, fx):
    import anim
    # everyone off-stage by default
    T["Player"].rig.location = (60, -2, 0)
    vill = {"Brin": ((5.2, -3.9), 180), "Nori": ((2.2, -0.3), 200), "Fenn": ((5.4, -5.6), 30),
            "Cora": ((7.6, 0.2), 10), "Tavi": ((7.0, 1.6), 190)}
    for n, (p, yaw) in vill.items():
        anim.key_place(T[n].rig, 1, (*p, anim.ground_z(*p)), yaw=yaw)
    # mill wheel keeps turning
    ctrl = bpy.data.objects["CTRL | Mill wheel"]
    ctrl["Rotation"] = 0.0
    ctrl.keyframe_insert('["Rotation"]', frame=1)
    ctrl["Rotation"] = -3600.0
    ctrl.keyframe_insert('["Rotation"]', frame=3700)
    for fc in anim.fcurves(ctrl):
        for k in fc.keyframe_points:
            k.interpolation = "LINEAR"


def sky_timeline(k):
    import anim
    F = anim.F
    for f, night, sun_e, sky_s, moon_e, star_e, sun_z in (
            (1, 0, 3.2, .9, 0, 0, 66), (F(60), 0, 2.9, .85, 0, 0, 58), (F(110), .08, 2.4, .78, 0, 0, 48),
            (F(121), .30, 1.5, .62, .05, 0, 30), (F(136), .40, 1.1, .55, .08, 0, 22),
            (F(143), .96, 0.0, .5, 2.6, 2.5, -10), (F(152), 1.0, 0.0, .5, 2.8, 3.0, -14)):
        world.key_sky(f, k["mix"], k["bg"], k["sun"], k["fill"], k["moon"], k["star"], k["vsun"],
                      night, sun_e, sky_s, moon_e, star_e, sun_z)


def film(parts):
    scene, T = setup()
    fx = kit.new_collection(scene.collection, "Film | effects")
    cut = __import__("anim").Cut(scene)
    common(scene, T, fx)
    end = 1
    state = {}
    if 1 in parts:
        import shots_p1
        end = shots_p1.part1(scene, T, cut, fx, state)
        # Lia hidden during the establishing shot
        for o in T["Lia"].group.objects:
            if o.type == "MESH" and o.name not in ("Lia | ingot", "Lia | poppy"):
                __import__("anim").hide(o, 1, True)
                __import__("anim").hide(o, __import__("anim").F(5.0) - 1, False)
        # Lia's hand props keep their own toggles
        __import__("anim").hide(T["Lia"].parts["poppy"], 1, True)
    if 2 in parts:
        import shots_p2
        end = shots_p2.part2(scene, T, cut, fx, state)
    if 3 in parts:
        import shots_p3
        end = shots_p3.part3(scene, T, cut, fx, state)
    if 4 in parts:
        import shots_p4
        end = shots_p4.part4(scene, T, cut, fx, state)
    sky_timeline(T["_sky"])
    scene.frame_start, scene.frame_end = 1, end
    scene.render.use_persistent_data = True
    import json, anim as _a
    out = HERE.parent / "out"
    out.mkdir(parents=True, exist_ok=True)
    ev = sorted(_a.CUES, key=lambda e: e["f"])
    for e in ev:
        e["f"] = e["f"] - 1            # 0-based frame: t = f / fps
    (out / "cues.json").write_text(json.dumps({"fps": 24, "total": end, "events": ev}, indent=0))
    return scene, T, end


if __name__ == "__main__":
    if "--part" in ARGS:
        parts = [int(x) for x in ARGS[ARGS.index("--part") + 1].split(",")]
        scene, T, end = film(parts)
        OUT.mkdir(parents=True, exist_ok=True)
        if "--nosave" not in ARGS:
            bpy.ops.wm.save_as_mainfile(filepath=str(OUT / "last-poppy.blend"))
        if "--stills" in ARGS:
            arg = ARGS[ARGS.index("--stills") + 1]
            if arg == "shots":
                ms = sorted(m.frame for m in scene.timeline_markers)
                ms.append(end)
                frames = []
                for a, b in zip(ms, ms[1:]):
                    frames += [a + 6, (a + b) // 2, b - 4]
            else:
                frames = [int(x) for x in arg.split(",")]
            scene.cycles.samples = 24
            for f in frames:
                scene.frame_set(f)
                scene.render.filepath = str(OUT / "stills" / f"f{f:05d}.png")
                bpy.ops.render.render(write_still=True)
        if "--preview" in ARGS:
            scene.render.resolution_percentage = 50
            scene.cycles.samples = 8
            scene.frame_step = 2
            scene.render.image_settings.file_format = "JPEG"
        if "--render" in ARGS:
            a, b = (int(x) for x in ARGS[ARGS.index("--render") + 1].split("-"))
            scene.frame_start, scene.frame_end = a, b
            scene.render.use_overwrite = False
            scene.render.use_placeholder = True
            sub = ARGS[ARGS.index("--out") + 1] if "--out" in ARGS else "frames"
            scene.render.filepath = str(OUT / sub / "f")
            if "--preview" not in ARGS:
                scene.render.image_settings.file_format = "PNG"
            bpy.ops.render.render(animation=True)
    else:
        scene, T = setup()
        if "--test" in ARGS:
            place = {"Lia": (-3.0, -4.0, 0), "Golem": (-1.6, -4.4, 0), "Player": (1.0, -4.2, 0),
                     "Brin": (3.0, -4.0, 0), "Nori": (4.6, -4.0, 0)}
            for n, p in place.items():
                T[n].rig.location = p
            shots = {
                "overview": ((26, -40, 20), (0, 2, 0), 32),
                "cast": ((0.5, -11, 1.6), (0.5, -4, 1.3), 35),
            }
            OUT.mkdir(parents=True, exist_ok=True)
            for name, (p, t, l) in shots.items():
                c = cam(scene, f"CAM test {name}", p, t, l)
                scene.camera = c
                scene.render.filepath = str(OUT / f"test_{name}.png")
                bpy.ops.render.render(write_still=True)
        if "--pose" in ARGS:
            import anim
            G = (-4.3, -2.3)
            L = (-5.3, -3.4)
            T["Golem"].rig.location = (*G, 0)
            T["Golem"].rig.rotation_euler.z = math.radians(anim.yaw_to(G, L))
            T["Lia"].rig.location = (*L, 0)
            T["Lia"].rig.rotation_euler.z = math.radians(anim.yaw_to(L, G))
            anim.key_pose(T["Golem"].rig, 1, {"Arm.L": (-50, 0, 0), "Head": (-20, 20, 0), "Torso": (12, 0, 0)})
            anim.key_pose(T["Lia"].rig, 1, {"Arm.R": (-80, 0, 0), "Head": (25, 0, 0)})
            T["Player"].rig.location = (-1.0, -5.5, 0)
            anim.key_pose(T["Player"].rig, 1, {"Arm.R": (-150, 0, 0), "Head": (0, 40, 0)})
            shots = {"pose_a": ((-0.5, -6.5, 1.4), (-4.6, -2.8, 1.2), 32),
                     "pose_b": ((-8.5, -6.0, 1.0), (-4.6, -2.6, 1.3), 30)}
            OUT.mkdir(parents=True, exist_ok=True)
            for name, (p, t, l) in shots.items():
                c = cam(scene, f"CAM test {name}", p, t, l)
                scene.camera = c
                scene.render.filepath = str(OUT / f"test_{name}.png")
                bpy.ops.render.render(write_still=True)
        if "--save" in ARGS:
            bpy.ops.wm.save_as_mainfile(filepath=str(OUT / "last-poppy.blend"))
