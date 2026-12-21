"""Keyframe helpers: poses, walks, jumps, hide toggles, cameras bound to markers."""
import math

import bpy
from mathutils import Vector

FPS = 24
CUES = []   # sound events: dict(f, kind, id, weight, variant)


def cue(frame, kind, id_, weight=1.0, variant=None, pan=0.0):
    e = {"f": float(frame), "kind": kind, "id": id_, "weight": weight, "pan": pan}
    if variant:
        e["variant"] = variant
    CUES.append(e)


def F(sec):
    return int(round(sec * FPS)) + 1


def _fc_interp(obj, kind="BEZIER"):
    pass


def key_pose(rig, frame, pose, interp=None):
    """pose: {bone: (x, y, z) degrees}. Missing axes keep 0."""
    for name, ang in pose.items():
        pb = rig.pose.bones[name]
        if name == "Root" and len(ang) == 4:   # ('lift', value) style handled below
            pass
        pb.rotation_euler = tuple(math.radians(a) for a in ang)
        pb.keyframe_insert("rotation_euler", frame=frame, group=name)


def key_lift(rig, frame, lift):
    """Raise/lower the whole body (Root bone Y = world up for an upright root)."""
    pb = rig.pose.bones["Root"]
    pb.location = (0, lift, 0)
    pb.keyframe_insert("location", frame=frame, group="Root")


def key_place(obj, frame, loc=None, yaw=None, pitch=None, roll=None):
    if loc is not None:
        obj.location = loc
        obj.keyframe_insert("location", frame=frame)
    if yaw is not None or pitch is not None or roll is not None:
        r = obj.rotation_euler
        obj.rotation_euler = (math.radians(pitch) if pitch is not None else r.x,
                              math.radians(roll) if roll is not None else r.y,
                              math.radians(yaw) if yaw is not None else r.z)
        obj.keyframe_insert("rotation_euler", frame=frame)


def yaw_to(src, dst):
    dx, dy = dst[0] - src[0], dst[1] - src[1]
    return math.degrees(math.atan2(dx, -dy))


def hide(obj, frame, hidden):
    """Visibility switch as a constant scale key (0 = hidden). Cheap for Cycles, unlike hide_render."""
    if frame > 1 and not any(fc.data_path == "scale" for fc in fcurves(obj)):
        obj.scale = (1, 1, 1)                      # visible until the first switch
        obj.keyframe_insert("scale", frame=1)
        for fc in fcurves(obj):
            if fc.data_path == "scale":
                fc.keyframe_points[0].interpolation = "CONSTANT"
    obj.scale = (0, 0, 0) if hidden else (1, 1, 1)
    obj.keyframe_insert("scale", frame=frame)
    for fc in fcurves(obj):
        if fc.data_path == "scale":
            for k in fc.keyframe_points:
                if abs(k.co.x - frame) < .01:
                    k.interpolation = "CONSTANT"


def show_between(obj, f0, f1=None):
    hide(obj, 1, True)
    hide(obj, f0, False)
    if f1 is not None:
        hide(obj, f1, True)


def constant(obj):
    ad = obj.animation_data
    if ad and ad.action:
        for fc in _fcurves(ad.action):
            for k in fc.keyframe_points:
                k.interpolation = "CONSTANT"


def _fcurves(action):
    if hasattr(action, "fcurves") and len(getattr(action, "fcurves", [])):
        return list(action.fcurves)
    out = []
    for layer in getattr(action, "layers", []):
        for strip in layer.strips:
            for bag in strip.channelbags:
                out.extend(bag.fcurves)
    return out


def fcurves(obj):
    ad = obj.animation_data
    return _fcurves(ad.action) if ad and ad.action else []


def set_interp(obj, kind, data_path_prefix=None, frames=None):
    for fc in fcurves(obj):
        if data_path_prefix and not fc.data_path.startswith(data_path_prefix):
            continue
        for k in fc.keyframe_points:
            if frames is None or frames[0] <= k.co.x <= frames[1]:
                k.interpolation = kind


def gait_pose(phase, amp, bob, lean, arms=True, carry=None):
    g = amp * math.sin(phase)
    pose = {
        "Torso": (math.degrees(lean), math.degrees(g * .15), 0),
        "Leg.L": (math.degrees(g), 0, .8),
        "Leg.R": (math.degrees(-g), 0, -.8),
    }
    if arms:
        pose["Arm.L"] = (math.degrees(-g * .91), 0, 7)
        pose["Arm.R"] = (math.degrees(g * .91), 0, -7)
    if carry:
        pose.update(carry)
    lift = bob * (1 - math.cos(2 * phase)) * .5
    return pose, lift


GAITS = {"walk": (.42, .039, .047, 1.25), "run": (.80, .08, .15, 2.4), "stomp": (.30, .03, .03, 1.7),
         "trudge": (.30, .02, .12, 1.0)}


def smoothstep(u):
    return u * u * (3 - 2 * u)


def path_point(path, s):
    """Point at arc length s along polyline."""
    acc = 0
    for a, b in zip(path, path[1:]):
        seg = (Vector(b) - Vector(a)).length
        if acc + seg >= s or b is path[-1]:
            t = 0 if seg == 0 else min(1, (s - acc) / seg)
            return Vector(a).lerp(Vector(b), t)
        acc += seg
    return Vector(path[-1])


def path_length(path):
    return sum((Vector(b) - Vector(a)).length for a, b in zip(path, path[1:]))


_GROUND = {"objs": None}


def ground_z(x, y, default=0.0):
    """Height of the set under (x, y) by ray cast against the village + valley meshes."""
    scene = bpy.context.scene
    if _GROUND["objs"] is None:
        names = set()
        for cname in ("Copperbank Village",):
            c = bpy.data.collections.get(cname)
            if c:
                names |= {o.name for o in c.all_objects}
        _GROUND["objs"] = names
    dg = bpy.context.evaluated_depsgraph_get()
    origin = Vector((x, y, 30))
    for _ in range(8):
        hit, loc, nrm, idx, obj, mtx = scene.ray_cast(dg, origin, Vector((0, 0, -1)))
        if not hit:
            return default
        if obj.name in _GROUND["objs"] and not obj.name.startswith("Turning river mill"):
            return loc.z
        origin = loc + Vector((0, 0, -0.001))
    return default


def wrap180(a):
    return (a + 180) % 360 - 180


def walk(rig, f0, f1, path, gait="walk", ground=0.0, ease=(True, True), carry=None, arms=True,
         head=None, stride_scale=1.0, face=None, phase0=0.0, look=None, look_limit=75, fade_end=None):
    """Walk the rig along `path` (list of (x,y)) from frame f0 to f1, keying every frame.
    ground: a number or 'auto' (ray cast). look: (x,y) the head keeps turned toward.
    Returns the gait phase at the end (pass as phase0 to chain segments)."""
    amp, bob, lean, stride = GAITS[gait]
    stride *= stride_scale
    L = path_length(path)
    n = f1 - f0
    heading = None
    samples = []
    for i in range(n + 1):
        u = i / n
        if ease[0] and ease[1]:
            w = smoothstep(u)
        elif ease[0]:
            w = 1 - math.cos(u * math.pi / 2)
        elif ease[1]:
            w = math.sin(u * math.pi / 2)
        else:
            w = u
        s = L * w
        p = path_point(path, s)
        ahead = path_point(path, min(L, s + 0.25))
        if (ahead - p).length > 1e-4:
            heading = yaw_to(p, ahead)
        elif heading is None:
            heading = yaw_to(path[0], path[-1])
        samples.append((s, p, face if face is not None else heading))
    if ground == "auto":
        zs = [ground_z(p.x, p.y) for _, p, _ in samples]
        sm = []
        for i in range(len(zs)):
            win = zs[max(0, i - 3):i + 4]
            sm.append(max(zs[i], sum(win) / len(win)) if False else sum(win) / len(win))
        zs = sm
    else:
        zs = [ground] * len(samples)
    phase = phase0
    who = rig.name.split(" |")[0]
    last_k = None
    for i, ((s, p, hd), z) in enumerate(zip(samples, zs)):
        phase = phase0 + (s / stride) * math.pi
        k = math.floor((phase - math.pi / 2) / math.pi)
        if last_k is not None and k > last_k and L > .3:
            surf = "wood" if z > 0.1 and abs(p.y + 1.86) < 1.0 and -3.6 < p.x < 3.2 else (
                "stone" if p.x > 150 else "grass")
            cue(f0 + i, "step", f"{who}:step:{f0 + i}", 1.0, f"{who.lower()}-{gait}-{surf}")
        last_k = k
        ends = (ease[0], ease[1])
        fin = (s / .35) if ends[0] else 1
        fout = ((L - s) / .35) if (ends[1] if fade_end is None else fade_end) else 1
        fade = max(0, min(1, fin, fout)) if L > .5 else 0
        pose, lift = gait_pose(phase, amp * fade, bob * fade, lean * fade, arms, carry)
        hh = list(head) if head else [0, 0, 0]
        if look is not None:
            hh[1] = max(-look_limit, min(look_limit, wrap180(yaw_to(p, look) - hd)))
        if head or look is not None:
            pose["Head"] = tuple(hh)
        f = f0 + i
        key_place(rig, f, (p.x, p.y, z), yaw=hd)
        key_pose(rig, f, pose)
        key_lift(rig, f, lift)
    fix_yaw_continuity(rig)
    return phase


def fix_yaw_continuity(obj):
    for fc in fcurves(obj):
        if fc.data_path == "rotation_euler" and fc.array_index == 2:
            pts = sorted(fc.keyframe_points, key=lambda k: k.co.x)
            for a, b in zip(pts, pts[1:]):
                while b.co.y - a.co.y > math.pi:
                    b.co.y -= 2 * math.pi
                while b.co.y - a.co.y < -math.pi:
                    b.co.y += 2 * math.pi
            fc.update()


def jump(rig, f0, frames, start, end, z0, z1, apex=0.55, yaw=None, pose_air=None):
    """Hop from start (x,y,z0) to end (x,y,z1) over `frames` frames."""
    for i in range(frames + 1):
        u = i / frames
        x = start[0] + (end[0] - start[0]) * u
        y = start[1] + (end[1] - start[1]) * u
        z = z0 + (z1 - z0) * u + 4 * apex * u * (1 - u)
        key_place(rig, f0 + i, (x, y, z), yaw=yaw)


LENS_K = 0.8   # 16:9 landscape: portrait-planned lenses opened up a little; tuned per shot via `lens_k`


class Cut:
    def __init__(self, scene):
        self.scene = scene
        self.cams = []

    def camera(self, name, f0, keys, lens=35, dof=None, fstop=2.8, coll=None, shake=0.0, lens_k=None):
        """keys: list of (frame, pos, target[, lens]). Binds a marker at f0."""
        k_ = LENS_K if lens_k is None else lens_k
        data = bpy.data.cameras.new(name)
        data.lens = lens * k_
        data.clip_start = 0.05
        data.clip_end = 600
        data.sensor_fit = "HORIZONTAL"
        data.sensor_width = 36
        obj = bpy.data.objects.new(name, data)
        (coll or self.scene.collection).objects.link(obj)
        tgt = bpy.data.objects.new(name + " target", None)
        (coll or self.scene.collection).objects.link(tgt)
        trk = obj.constraints.new("TRACK_TO")
        trk.target = tgt
        trk.track_axis = "TRACK_NEGATIVE_Z"
        trk.up_axis = "UP_Y"
        for k in keys:
            f, pos, target = k[0], k[1], k[2]
            gz = ground_z(pos[0], pos[1], default=-10)
            if pos[2] < gz + 0.3:
                pos = (pos[0], pos[1], gz + 0.3)
            obj.location = pos
            obj.keyframe_insert("location", frame=f)
            tgt.location = target
            tgt.keyframe_insert("location", frame=f)
            if len(k) > 3:
                data.lens = k[3] * k_
                data.keyframe_insert("lens", frame=f)
        if dof is not None:
            data.dof.use_dof = True
            data.dof.aperture_fstop = fstop
            if isinstance(dof, bpy.types.Object):
                data.dof.focus_object = dof
            else:
                data.dof.focus_object = tgt
        if shake:
            for fc in fcurves(obj):
                if fc.data_path == "location":
                    m = fc.modifiers.new("NOISE")
                    m.scale = 18
                    m.strength = shake
                    m.phase = fc.array_index * 7.3
        m = self.scene.timeline_markers.new(name, frame=f0)
        m.camera = obj
        self.cams.append((f0, obj))
        return obj, tgt
