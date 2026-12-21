"""Part 4 (1:50-2:30): the vault of iron; Lia builds a friend out of dirt and waits."""
import math
from mathutils import Vector

import bpy
import anim
import kit
import world
from anim import F, key_pose, key_place, key_lift, walk, yaw_to, hide
import props
from shots_p1 import G, golem_vectors, REST_L
from shots_p2 import P, STAND_P

V = Vector((200.0, 0.0, 0.0))
CHEST = Vector((200.0, 2.0, 0.0))


def part4(scene, T, cut, fx, state):
    pl, lia = T["Player"], T["Lia"]
    pr, lr = pl.rig, lia.rig
    vault = T["_vault"]

    # ---------- the vault
    body, lid, heap = world.hero_chest(vault, tuple(CHEST))
    lid.rotation_mode = "XYZ"
    f_open0, f_open1 = F(114.5), F(115.3)
    f_shut = F(119.9)
    for f, a in ((1, 0), (f_open0, 0), (f_open1, -108), (f_shut - 6, -108), (f_shut, 0), (f_shut + 2, 3), (f_shut + 4, 0)):
        lid.rotation_euler.x = math.radians(a)
        lid.keyframe_insert("rotation_euler", index=0, frame=f)
    anim.cue(f_open0 + 2, "creak", "chest:open", 1.0, "chest")
    anim.cue(f_shut, "thud", "chest:shut", 1.2, "chest")
    start = (200.0, -5.6)
    stop = (200.0, 1.0)
    key_place(pr, F(110.0) - 1, (*start, 0), yaw=180)
    key_pose(pr, F(110.0) - 1, STAND_P)
    key_lift(pr, F(110.0) - 1, 0)
    walk(pr, F(110.0), F(113.8), [start, stop], gait="walk", ground=0.0, ease=(False, True), stride_scale=1.2,
         head=(10, 0, 0))
    key_place(pr, F(114.0), (*stop, 0), yaw=180)
    reach_lid = {**STAND_P, "Torso": (22, 0, 0), "Head": (30, 0, 0), "Arm.L": (-70, 0, 4), "Arm.R": (-20, 0, -6)}
    key_pose(pr, F(114.3), reach_lid)
    lift_lid = {**reach_lid, "Arm.L": (-120, 0, 4), "Torso": (10, 0, 0)}
    key_pose(pr, f_open1, lift_lid)
    look_in = {**STAND_P, "Torso": (18, 0, 0), "Head": (34, 0, 0), "Arm.L": (-30, 0, 6)}
    key_pose(pr, F(116.0), look_in)
    key_pose(pr, F(117.8), look_in)
    drop = {**look_in, "Arm.L": (-80, 0, -6)}
    key_pose(pr, F(118.4), drop)
    key_pose(pr, F(119.0), drop)
    shut = {**reach_lid, "Arm.L": (-100, 0, 4)}
    key_pose(pr, f_shut - 6, shut)
    key_pose(pr, f_shut, {**reach_lid, "Arm.L": (-50, 0, 4), "Torso": (26, 0, 0)})
    key_pose(pr, f_shut + 8, STAND_P)
    # four new ingots fall onto the heap
    for i in range(4):
        o = kit.world_prop(f"New ingot {i}", lambda b: kit.ingot_blocks(b, (0, 0, 0), .9), vault)
        hide(o, 1, True)
        f0 = F(118.5) + i * 3
        hide(o, f0, False)
        anim.cue(f0 + 6, "clink", f"vault:ingot:{i}", .9, "pile")
        p0 = Vector((200.0 + (i - 1.5) * .12, 1.45, 1.55))
        p1 = Vector((200.0 + (i - 1.5) * .18, 2.0 + (i % 2) * .12 - .06, 1.0 + .03 * i))
        key_place(o, f0, tuple(p0), yaw=i * 30)
        for k in range(1, 7):
            u = k / 6
            key_place(o, f0 + k, tuple(p0.lerp(p1, u * u)), yaw=i * 30 + 40 * u, pitch=10 * u)
        key_place(o, f0 + 8, tuple(p1), yaw=i * 30 + 40, pitch=0)
    props.dust_ring(fx, "lid shut", (200.0, 1.45, .66), f_shut, count=10, seed=33, radius=.7)
    # he walks away into the dark
    key_place(pr, f_shut + 10, (*stop, 0), yaw=180)
    walk(pr, f_shut + 10, F(121.5), [stop, (201.5, -1.0), (203, -4)], gait="walk", ground=0.0,
         ease=(True, False), stride_scale=1.2)
    # off-stage for the rest
    key_place(pr, F(121.6), (60, 30, -20), yaw=0)

    # ---------- Lia builds
    f_y, l_y = golem_vectors(-30)
    LS = Vector(G) + f_y * 1.45
    face = yaw_to(LS, G)
    poppy = lia.parts["poppy"]
    gp, gp_land = state["ground_poppy"]
    hide(gp, F(120.5), True)
    hide(poppy, F(120.5), False)
    stand_p = {**REST_L, "Arm.R": (-30, 0, -10), "Head": (-8, 0, 0)}
    key_place(lr, F(120.5), (*LS, 0), yaw=face)
    key_pose(lr, F(120.5), stand_p)
    key_lift(lr, F(120.5), 0)
    S = 0.85
    yaw_d = -30
    pieces = []
    places = [(Vector(G), 0.0, F(122.0)), (Vector(G), S, F(123.2)), (Vector(G) + l_y * S, S, F(124.4)),
              (Vector(G) - l_y * S, S, F(125.6))]
    for i, (p, z, fp) in enumerate(places):
        b = props.block(fx, f"dirt {i}", "dirt", (p.x, p.y, z), fp, size=S)
        anim.cue(fp, "putblock", f"dirt:block:{i}", .8, "dirt")
        key_place(b, 1, None, yaw=yaw_d)
        pieces.append(b)
        swing0 = {**stand_p, "Arm.L": (-110, 0, 8), "Head": (-14 - 10 * (z > 0), 18 if i == 3 else (-18 if i == 2 else 0), 0)}
        swing1 = {**stand_p, "Arm.L": (-62, 0, 8), "Head": (-14 - 10 * (z > 0), 18 if i == 3 else (-18 if i == 2 else 0), 0),
                  "Torso": (8, 0, 0)}
        key_pose(lr, fp - 6, swing0)
        key_pose(lr, fp, swing1)
        key_pose(lr, fp + 8, {**stand_p, "Head": (-20, 0, 0)})
    # the pumpkin: lifted over her head, a hop, set on top
    pump_held = props.bone_item(lia, "pumpkin", "Torso", lambda b, s: _pumpkin(b, s), (0, .42, 0), (-90, 0, 0), .7)
    hide(pump_held, 1, True)
    f_lift, f_hop = F(126.3), F(127.6)
    hide(pump_held, f_lift, False)
    anim.cue(f_lift, "rustle", "lia:lifts-pumpkin", .5)
    overhead = {**REST_L, "Arm.L": (-172, 0, -12), "Arm.R": (-172, 0, 12), "Head": (-20, 0, 0)}
    key_pose(lr, f_lift - 4, stand_p)
    key_pose(lr, f_lift + 6, overhead)
    hide(poppy, f_lift, True)                     # tucked away while she lifts
    key_place(lr, f_hop - 2, (*LS, 0), yaw=face)
    near = Vector(G) + f_y * .95
    anim.jump(lr, f_hop, 14, (LS.x, LS.y), (near.x, near.y), 0, 0, apex=.45, yaw=face)
    key_pose(lr, f_hop + 6, {**overhead, "Arm.L": (-150, 0, -10), "Arm.R": (-150, 0, 10)})
    f_set = f_hop + 7
    hide(pump_held, f_set, True)
    pk = props.block(fx, "pumpkin head", "pumpkin", (G[0], G[1], 2 * S), f_set, size=S)
    anim.cue(f_hop, "jump", "lia:hop-pumpkin", .4)
    anim.cue(f_set, "putblock", "pumpkin:set", 1.0, "pumpkin")
    anim.cue(f_hop + 14, "step", "lia:lands", .6, "lia-hop-grass")
    key_place(pk, 1, None, yaw=yaw_d)
    key_pose(lr, f_hop + 14, {**REST_L, "Head": (-34, 0, 0), "Arm.L": (-40, 0, 6), "Arm.R": (-40, 0, -6)})
    key_lift(lr, f_hop + 14, 0)
    # the poppy goes into his hand (on the left arm block)
    f_give = F(130.0)
    hide(poppy, f_hop + 16, False)
    key_pose(lr, f_give - 10, {**REST_L, "Head": (-26, -20, 0), "Arm.R": (-40, 0, -10)})
    key_pose(lr, f_give, {**REST_L, "Head": (-20, -24, 0), "Arm.R": (-100, 0, 10), "Torso": (6, 0, 0)})
    hide(poppy, f_give + 1, True)
    anim.cue(f_give, "rustle", "poppy:placed", .5)
    arm_top = Vector(G) + l_y * S
    placed = kit.world_prop("Poppy on the dirt arm", lambda b: kit.poppy_blocks(b, (0, 0, .22), .9), fx)
    placed.location = (arm_top.x + f_y.x * .15, arm_top.y + f_y.y * .15, 2 * S)
    hide(placed, 1, True)
    hide(placed, f_give + 1, False)
    # steps back and holds out her hand, waiting
    key_place(lr, f_give + 8, (*near, 0), yaw=face)
    walk(lr, f_give + 8, F(131.6), [tuple(near), tuple(LS)], gait="walk", ground=0.0, stride_scale=.55,
         face=face, head=(-24, 0, 0))
    wait = {**REST_L, "Head": (-26, 0, 0), "Arm.L": (-76, 0, -4), "Arm.R": (-6, 0, -8)}
    key_place(lr, F(131.8), (*LS, 0), yaw=face)
    key_pose(lr, F(132.4), wait)
    key_lift(lr, F(132.4), 0)
    key_pose(lr, F(140.0), {**wait, "Head": (-24, 2, 0)})
    key_pose(lr, F(146.0), {**wait, "Head": (-18, 0, 0), "Arm.L": (-72, 0, -4)})
    key_pose(lr, F(152.0), {**wait, "Head": (-16, 0, 0), "Arm.L": (-71, 0, -4)})

    # fireflies at night
    fireflies(fx, Vector(G), F(136.0))

    # ---------- cameras
    cut.camera("P4 S29 the vault", F(110.0), [
        (F(110.0), (205.5, -5.2, 3.2), (200.0, 0.0, 1.0), 24),
        (F(114.0), (204.4, -3.6, 2.6), (200.0, 1.4, 1.0), 26)], dof=True, fstop=8)
    cut.camera("P4 S30 the chest", F(114.0), [
        (F(114.0), (201.7, 1.1, 1.75), (200.0, 2.0, 0.85), 30),
        (F(118.0), (201.5, 1.3, 1.65), (200.0, 2.0, 0.85), 34)], dof=True, fstop=4)
    cut.camera("P4 S31 one more", F(118.0), [
        (F(118.0), (198.5, 2.7, 1.7), (200.0, 1.5, 1.0), 28),
        (F(121.0), (198.6, 2.6, 1.7), (200.3, 0.5, 1.3), 28)], dof=True, fstop=5.6)
    mid = (Vector(G) + LS) / 2
    c1 = mid - l_y * 3.6 + f_y * .9
    cut.camera("P4 S32 she builds", F(121.0), [
        (F(121.0), (c1.x, c1.y, 1.25), (mid.x, mid.y, 1.0), 30),
        (F(127.0), (c1.x + l_y.x * .5, c1.y + l_y.y * .5, 1.3), (mid.x, mid.y, 1.2), 32)], dof=True, fstop=5.6)
    c2 = Vector(G) + f_y * 2.2 - l_y * 1.6
    cut.camera("P4 S33 a pumpkin head", F(127.0), [
        (F(127.0), (c2.x, c2.y, 0.6), (G[0], G[1], 1.7), 26),
        (F(131.0), (c2.x, c2.y, 0.65), (mid.x, mid.y, 1.4), 28)], dof=True, fstop=5.6)
    c3 = LS + f_y * 2.6 + l_y * 0.6
    cut.camera("P4 S34 her hand out", F(131.0), [
        (F(131.0), (c3.x, c3.y, 1.0), (G[0], G[1], 1.3), 32),
        (F(136.0), (c3.x - f_y.x * .5, c3.y - f_y.y * .5, 1.0), (G[0], G[1], 1.35), 34)], dof=True, fstop=4)
    c4 = mid - l_y * 4.2 + f_y * 0.8
    cut.camera("P4 S35 night falls", F(136.0), [
        (F(136.0), (c4.x, c4.y, 1.8), (mid.x, mid.y, 1.2), 28),
        (F(143.0), (c4.x + l_y.x * .8, c4.y + l_y.y * .8, 1.6), (mid.x, mid.y, 1.2), 31)], dof=True, fstop=8)
    c5 = mid - l_y * 3.8 + f_y * 0.4
    cut.camera("P4 S36 still waiting", F(143.0), [
        (F(143.0), (c5.x, c5.y, 0.6), (mid.x, mid.y, 1.25), 36),
        (F(152.0), (c5.x + l_y.x * .5, c5.y + l_y.y * .5, 0.6), (mid.x, mid.y, 1.25), 38)], dof=True, fstop=4)
    moon = bpy.data.objects["Moonlight"]
    moon.location = (mid.x - l_y.x * 10, mid.y - l_y.y * 10, 8)
    from kit import base as _b
    _b.aim(moon, (mid.x, mid.y, 0))
    return F(150.0)


def _pumpkin(b, s):
    from props import block  # noqa: F401  (pumpkin built inline)
    from kit import base, mat
    rind = base.swatch("Props / pumpkin", "d9822b e08f34 c8751f", .18)
    face = base.material("Props / pumpkin face", "2a1a10", .1)
    stem = mat("Props / pumpkin stem", "5b6b2f", .2)
    n = 4
    for i in range(n):
        for j in range(n):
            for k in range(n):
                if 0 < i < n - 1 and 0 < j < n - 1 and 0 < k < n - 1:
                    continue
                c = (-.5 + (i + .5) / n, -.5 + (j + .5) / n, (k + .5) / n)
                b.box(tuple(v * s for v in c), (s / n,) * 3, rind[(i + k) % 3])
    for ex in (-.2, .2):
        b.box((ex * s, -.505 * s, .64 * s), (.16 * s, .02 * s, .14 * s), face)
    b.box((0, -.505 * s, .32 * s), (.46 * s, .02 * s, .1 * s), face)
    b.box((0, 0, 1.06 * s), (.12 * s, .12 * s, .14 * s), stem)


def fireflies(coll, center, f0, n=14):
    import random
    from kit import base, Blocks
    rng = random.Random(61)
    m = base.material("FX / firefly", "e8ff9a", 0, 14, .5)
    for i in range(n):
        b = Blocks()
        b.box((0, 0, 0), (.045, .045, .045), m)
        o = b.make(f"FX | firefly {i}", coll)
        o.visible_shadow = False
        c = center + Vector((rng.uniform(-4, 4), rng.uniform(-4, 3)))
        ph = rng.uniform(0, 6)
        o.scale = (0, 0, 0)
        o.keyframe_insert("scale", frame=1)
        o.keyframe_insert("scale", frame=f0 + i * 6)
        for f in range(f0 + i * 6, f0 + 400, 8):
            t = f * .03 + ph
            o.location = (c.x + math.sin(t) * .9, c.y + math.cos(t * .8) * .9, 1.0 + .5 * math.sin(t * 1.3))
            o.keyframe_insert("location", frame=f)
            k = .6 + .6 * max(0, math.sin(t * 2.1))
            o.scale = (k, k, k)
            o.keyframe_insert("scale", frame=f)
