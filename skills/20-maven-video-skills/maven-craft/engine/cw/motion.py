"""Keyframe helpers for blocking and character motion (from The Last Poppy's anim.py, generalised).

Rig conventions (every kit humanoid, the golem and custom 7-bone rigs):
  - the rig OBJECT carries travel and facing: key_place(rig, f, (x, y, z), yaw=deg)
    yaw 0 = the character faces -Y (towards a camera at negative y); yaw_to(a, b) aims a at b
  - pose bones rotate in XYZ Euler, degrees in all helpers:
      Head  X- = look up,  X+ = look down,  Y = turn left/right (+ = toward its own left),  Z = tilt
      Arm.L/R  X- = swing forward/up (-90 = straight out in front, -180 = straight up), Z = out to the side
               (Arm.L +Z / Arm.R -Z = away from the body)
      Leg.L/R  X- = lift forward (-86 = seated thigh), X+ = back
      Torso X+ = lean forward / bow, X- = lean back; Y = twist
  - Root bone LOCATION Y lifts the whole body (key_lift): +0.2 = a hop, -0.30 = sitting on the ground
"""
import math

import bpy
from mathutils import Vector

CTX = {"fps": 24, "scene": None, "ground": set(), "ground_skip": ("Turning river mill",)}
CUES = []      # sound events for the real-sound / real-sfx cue list


# ---------------------------------------------------------------- time and sound cues
def F(sec):
    """Seconds -> 1-based frame number (frame 1 = 0.0 s)."""
    return int(round(sec * CTX["fps"])) + 1


def cue(frame, kind, id_, weight=1.0, variant=None, pan=0.0, dur=None):
    """A sound event on an exact frame. kind: step, creak, rustle, clink, clang, swing, crack, thud,
    crash, poof, shimmer, pickup, putblock, whoosh, swish, powerdown, ... (your own words are fine).
    id: 'actor:thing:n' so sound rules can match it with a regex. weight 0..2, pan -1..1."""
    e = {"f": float(frame), "kind": kind, "id": id_, "weight": weight, "pan": pan}
    if variant:
        e["variant"] = variant
    if dur:
        e["dur"] = dur
    CUES.append(e)
    return e


# ---------------------------------------------------------------- keys
def key_pose(rig, frame, pose):
    """pose {bone: (x, y, z) degrees}; bones not listed keep their current keys."""
    for name, ang in pose.items():
        pb = rig.pose.bones[name]
        pb.rotation_euler = tuple(math.radians(a) for a in ang)
        pb.keyframe_insert("rotation_euler", frame=frame, group=name)


def key_lift(rig, frame, lift):
    """Raise (+) or lower (-) the whole body via the Root bone."""
    pb = rig.pose.bones["Root"]
    pb.location = (0, lift, 0)
    pb.keyframe_insert("location", frame=frame, group="Root")


def key_place(obj, frame, loc=None, yaw=None, pitch=None, roll=None):
    """Key an object's (or rig's) position and facing; angles in degrees."""
    if loc is not None:
        obj.location = loc
        obj.keyframe_insert("location", frame=frame)
    if yaw is not None or pitch is not None or roll is not None:
        r = obj.rotation_euler
        obj.rotation_euler = (math.radians(pitch) if pitch is not None else r.x,
                              math.radians(roll) if roll is not None else r.y,
                              math.radians(yaw) if yaw is not None else r.z)
        obj.keyframe_insert("rotation_euler", frame=frame)


def hold(rig, f0, f1, pose=None, place=True):
    """Hold the current pose (and place) from f0 to f1: re-key at f1 what is evaluated at f0."""
    scn = bpy.context.scene
    scn.frame_set(f0)
    pose = pose or {pb.name: tuple(math.degrees(a) for a in pb.rotation_euler) for pb in rig.pose.bones}
    key_pose(rig, f1, pose)
    if place:
        key_place(rig, f1, tuple(rig.location), yaw=math.degrees(rig.rotation_euler.z))


def yaw_to(src, dst):
    dx, dy = dst[0] - src[0], dst[1] - src[1]
    return math.degrees(math.atan2(dx, -dy))


def facing(yaw):
    """(forward, left) unit vectors in the ground plane for a character at `yaw`."""
    t = math.radians(yaw)
    return Vector((math.sin(t), -math.cos(t))), Vector((math.cos(t), math.sin(t)))


def wrap180(a):
    return (a + 180) % 360 - 180


def mirror(pose):
    """Swap left/right bones and flip side-to-side angles (a right-handed wave -> left-handed)."""
    out = {}
    for k, (x, y, z) in pose.items():
        k2 = k.replace(".L", ".~").replace(".R", ".L").replace(".~", ".R")
        out[k2] = (x, -y, -z)
    return out


# ---------------------------------------------------------------- visibility
def fcurves(obj):
    ad = obj.animation_data
    if not ad or not ad.action:
        return []
    a = ad.action
    if hasattr(a, "fcurves") and len(getattr(a, "fcurves", [])):
        return list(a.fcurves)
    out = []
    for layer in getattr(a, "layers", []):
        for strip in layer.strips:
            for bag in strip.channelbags:
                out.extend(bag.fcurves)
    return out


def hide(obj, frame, hidden):
    """Visibility switch as a CONSTANT scale key (0 = hidden). Cheap for Cycles, unlike keying
    hide_render (which stalled renders). The first switch after frame 1 also keys 'visible' at frame 1,
    otherwise the object would be scale 0 from the start (a real bug we hit)."""
    if frame > 1 and not any(fc.data_path == "scale" for fc in fcurves(obj)):
        obj.scale = (1, 1, 1)
        obj.keyframe_insert("scale", frame=1)
    obj.scale = (0, 0, 0) if hidden else (1, 1, 1)
    obj.keyframe_insert("scale", frame=frame)
    for fc in fcurves(obj):
        if fc.data_path == "scale":
            for k in fc.keyframe_points:
                k.interpolation = "CONSTANT"


def show_between(obj, f0, f1=None):
    hide(obj, 1, True)
    hide(obj, f0, False)
    if f1 is not None:
        hide(obj, f1, True)


def hide_toon(t, frame, hidden, keep=()):
    """Hide / show every mesh of a character (hand props listed in `keep` keep their own toggles)."""
    for o in t.group.objects:
        if o.type == "MESH" and o.name.split(" | ", 1)[-1] not in keep:
            hide(o, frame, hidden)


def set_interp(obj, kind, data_path_prefix=None, frames=None):
    for fc in fcurves(obj):
        if data_path_prefix and not fc.data_path.startswith(data_path_prefix):
            continue
        for k in fc.keyframe_points:
            if frames is None or frames[0] <= k.co.x <= frames[1]:
                k.interpolation = kind


def ease(obj, frame, kind="EASE_IN", interp="QUAD", data_path=None):
    """Change the curve shape leaving the key at `frame` (e.g. a fall that accelerates: EASE_IN)."""
    for fc in fcurves(obj):
        if data_path and fc.data_path != data_path:
            continue
        for k in fc.keyframe_points:
            if abs(k.co.x - frame) < .5:
                k.interpolation = interp
                k.easing = kind


# ---------------------------------------------------------------- ground
def ground_hit(x, y, default=0.0):
    """(z, object name) of the set surface under (x, y): ray cast down against the current set's meshes."""
    scene = CTX["scene"] or bpy.context.scene
    dg = bpy.context.evaluated_depsgraph_get()
    origin = Vector((x, y, 60))
    for _ in range(10):
        hit, loc, nrm, idx, obj, mtx = scene.ray_cast(dg, origin, Vector((0, 0, -1)))
        if not hit:
            return default, None
        ok = (not CTX["ground"] or obj.name in CTX["ground"]) and not obj.name.startswith(CTX["ground_skip"])
        if ok:
            return loc.z, obj.name
        origin = loc + Vector((0, 0, -0.001))
    return default, None


def ground_z(x, y, default=0.0):
    return ground_hit(x, y, default)[0]


SURFACES = (("wood", ("bridge", "plank", "board", "deck", "timber", "dock", "pier", "wood", "ladder")),
            ("stone", ("stone", "cobble", "crossing", "paver", "rock", "basalt", "tower", "stair", "causeway",
                       "vault", "masonry", "ridge", "archive", "gallery", "terrace")),
            ("snow", ("snow", "frost", "ice", "chalet")),
            ("water", ("river", "pool", "water", "creek", "shallows")))


def surface_of(obj_name):
    n = (obj_name or "").lower()
    for surf, words in SURFACES:
        if any(w in n for w in words):
            return surf
    return "grass"


# ---------------------------------------------------------------- gaits
GAITS = {   # amplitude (rad), bob, lean (rad), stride length (world units per half cycle)
    "walk": (.42, .039, .047, 1.25), "run": (.80, .08, .15, 2.4), "stomp": (.30, .03, .03, 1.7),
    "trudge": (.30, .02, .12, 1.0), "sneak": (.30, .02, .20, .8), "march": (.55, .03, .0, 1.3),
}


def gait_pose(phase, amp, bob, lean, arms=True, carry=None):
    g = amp * math.sin(phase)
    pose = {"Torso": (math.degrees(lean), math.degrees(g * .15), 0),
            "Leg.L": (math.degrees(g), 0, .8), "Leg.R": (math.degrees(-g), 0, -.8)}
    if arms:
        pose["Arm.L"] = (math.degrees(-g * .91), 0, 7)
        pose["Arm.R"] = (math.degrees(g * .91), 0, -7)
    if carry:
        pose.update(carry)
    return pose, bob * (1 - math.cos(2 * phase)) * .5


def smoothstep(u):
    return u * u * (3 - 2 * u)


def path_point(path, s):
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


def walk(rig, f0, f1, path, gait="walk", ground=0.0, ease=(True, True), carry=None, arms=True,
         head=None, stride_scale=1.0, face=None, phase0=0.0, look=None, look_limit=75, fade_end=None,
         surface=None, steps=True):
    """Walk/run the rig along `path` [(x, y), ...] from f0 to f1, keying every frame.
    ground: a height, or 'auto' (ray cast against the set, smoothed: stairs, bridges, slopes).
    ease: (ease in, ease out) of travel speed. carry: bones to hold (e.g. {"Arm.R": (-60, 0, -8)}).
    head: fixed head angles; look: (x, y) the head stays turned toward (clamped to look_limit).
    face: fixed body yaw (walk backwards / sidestep). stride_scale <1 for short legs (Lia 0.62).
    Emits a 'step' cue on every footfall: variant '<who>-<gait>-<surface>' (surface from the set mesh
    under the foot, or the `surface` you pass). Returns the end phase: pass it as phase0 to chain."""
    amp, bob, lean, stride = GAITS[gait]
    stride *= stride_scale * (rig.scale[0] or 1)
    L = path_length(path)
    n = max(1, f1 - f0)
    heading, samples = None, []
    for i in range(n + 1):
        u = i / n
        w = smoothstep(u) if ease[0] and ease[1] else (1 - math.cos(u * math.pi / 2)) if ease[0] else (
            math.sin(u * math.pi / 2)) if ease[1] else u
        s = L * w
        p = path_point(path, s)
        ahead = path_point(path, min(L, s + 0.25))
        if (ahead - p).length > 1e-4:
            heading = yaw_to(p, ahead)
        elif heading is None:
            heading = yaw_to(path[0], path[-1])
        samples.append((s, p, face if face is not None else heading))
    if ground == "auto":
        hits = [ground_hit(p.x, p.y) for _, p, _ in samples]
        zs = [h[0] for h in hits]
        zs = [sum(zs[max(0, i - 3):i + 4]) / len(zs[max(0, i - 3):i + 4]) for i in range(len(zs))]
        surf = [surface or surface_of(h[1]) for h in hits]
    else:
        zs = [ground] * len(samples)
        surf = [surface or "grass"] * len(samples)
    phase = phase0
    who = rig.name.split(" |")[0]
    last_k = None
    for i, ((s, p, hd), z) in enumerate(zip(samples, zs)):
        phase = phase0 + (s / stride) * math.pi
        k = math.floor((phase - math.pi / 2) / math.pi)
        if steps and last_k is not None and k > last_k and L > .3:
            cue(f0 + i, "step", f"{who}:step:{f0 + i}", 1.0, f"{who.lower()}-{gait}-{surf[i]}")
        last_k = k
        fin = (s / .35) if ease[0] else 1
        fout = ((L - s) / .35) if (ease[1] if fade_end is None else fade_end) else 1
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


def jump(rig, f0, frames, start, end, z0, z1, apex=0.55, yaw=None, crouch=True):
    """Hop from (x, y) start at height z0 to end at z1 over `frames` frames (parabolic arc),
    with an anticipation crouch and a landing squash on the Root lift."""
    for i in range(frames + 1):
        u = i / frames
        x = start[0] + (end[0] - start[0]) * u
        y = start[1] + (end[1] - start[1]) * u
        z = z0 + (z1 - z0) * u + 4 * apex * u * (1 - u)
        key_place(rig, f0 + i, (x, y, z), yaw=yaw)
    if crouch:
        key_lift(rig, f0 - 4, 0)
        key_lift(rig, f0, -.09)
        key_lift(rig, f0 + 2, 0)
        key_lift(rig, f0 + frames, -.07)
        key_lift(rig, f0 + frames + 4, 0)


def idle(rig, f0, f1, base_pose, period=72, amp=1.2):
    """Slow breathing on top of base_pose between f0 and f1 (keys every period/4 frames)."""
    f = f0
    while f <= f1:
        ph = (f - f0) / period * math.tau
        p = {k: tuple(v) for k, v in base_pose.items()}
        tx, ty, tz = p.get("Torso", (0, 0, 0))
        p["Torso"] = (tx + amp * math.sin(ph), ty, tz)
        hx, hy, hz = p.get("Head", (0, 0, 0))
        p["Head"] = (hx - amp * .6 * math.sin(ph), hy, hz)
        key_pose(rig, f, p)
        f += max(1, period // 4)


def turn(rig, f0, f1, yaw0, yaw1, head_lead=6):
    """Turn on the spot: the head leads, the body follows (yaw in degrees)."""
    loc = tuple(rig.location)
    key_place(rig, f0, loc, yaw=yaw0)
    key_place(rig, f1, loc, yaw=yaw1)
    d = wrap180(yaw1 - yaw0)
    key_pose(rig, f0, {"Head": (0, 0, 0)})
    key_pose(rig, f0 + head_lead, {"Head": (0, max(-60, min(60, d * .6)), 0)})
    key_pose(rig, f1 + head_lead, {"Head": (0, 0, 0)})
    fix_yaw_continuity(rig)


def wave(rig, f0, n=2, side="R", period=5):
    """A hand wave: n back-and-forth swings with the arm up."""
    arm, sgn = f"Arm.{side}", (-1 if side == "R" else 1)
    for i in range(n * 2 + 1):
        key_pose(rig, f0 + i * period, {arm: (-150, 0, sgn * (18 if i % 2 else -6))})


def cycle(rig, kind, f0, f1, root_track=True):
    """Bake the kit's in-place motion bank (Idle / Walk / Run / Jump, same formulas as the Expanded
    Kit's 'Copperwild ·' actions) as keys between f0 and f1. For travel, also key the rig's location
    (or use walk(), which does both and follows the ground)."""
    table = {"idle": (73, 0.0, .026, .0), "walk": (29, .42, .039, .047), "run": (17, .77, .078, .15),
             "jump": (25, .0, .61, -.20)}
    length, amplitude, bob, lean = table[kind]
    bones = rig.pose.bones
    for f in range(f0, f1 + 1):
        u = ((f - f0) % (length - 1)) / (length - 1)
        phase = math.tau * u
        gait = amplitude * math.sin(phase)
        vertical = bob * (1 - math.cos(2 * phase)) * .5
        jumpv = 0
        if kind == "jump":
            t = max(0, min(1, (u - .18) / .60))
            jumpv = 4 * t * (1 - t)
            vertical = bob * jumpv - .088 * math.sin(math.pi * min(1, u / .18)) - .067 * math.sin(math.pi * max(0, (u - .78) / .22))
        if kind == "idle":
            vertical = bob * (1 - math.cos(phase)) * .5
        if root_track:
            bones["Root"].location = (0, vertical, 0)
            bones["Root"].keyframe_insert("location", frame=f, group="Root")
        pose = {"Torso": (lean if kind != "jump" else .14 * (1 - jumpv), gait * .15, 0),
                "Head": (-lean * .72 + jumpv * .07, .10 * math.sin(phase) if kind == "idle" else gait * .09, 0),
                "Arm.L": (-gait * .91 - .77 * jumpv, 0, .12 + .25 * jumpv),
                "Arm.R": (gait * .91 - .68 * jumpv, 0, -.12 - .25 * jumpv),
                "Leg.L": (gait + .34 * jumpv, 0, .014), "Leg.R": (-gait - .47 * jumpv, 0, -.014)}
        for name, angles in pose.items():
            if name in bones:
                bones[name].rotation_euler = angles
                bones[name].keyframe_insert("rotation_euler", frame=f, group=name)
