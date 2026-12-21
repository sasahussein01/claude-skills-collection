"""Part 2 (0:30-1:00): the player arrives, ignores everyone, pillars up beside the golem."""
import math
from mathutils import Vector

import anim
from anim import F, key_pose, key_place, key_lift, walk, yaw_to, hide, ground_z
import props
from shots_p1 import G, G_YAW_LIA, golem_vectors, golem_idle, REST_G, REST_L

P = Vector((-4.0, -4.0))           # pillar cell
G_YAW_P = yaw_to(G, P)
SPEED = 1.5
BLOCKS = 3
PLAYER_PATH = [(20.7, -2.0), (3.4, -1.9), (-3.4, -1.9), (-3.8, -3.2), tuple(P)]
STAND_P = {"Torso": (0, 0, 0), "Head": (0, 0, 0), "Arm.L": (-10, 0, 7), "Arm.R": (-14, 0, -7),
           "Leg.L": (0, 0, 0), "Leg.R": (0, 0, 0)}


def player_x_at(t):
    """Arc position along PLAYER_PATH at film second t (for camera planning)."""
    s = SPEED * (t - 30.0)
    return anim.path_point(PLAYER_PATH, s)


def part2(scene, T, cut, fx, state):
    pl, gol, lia = T["Player"], T["Golem"], T["Lia"]
    pr, gr, lr = pl.rig, gol.rig, lia.rig
    gst = gol.st
    T0 = 30.0
    L = anim.path_length(PLAYER_PATH)
    t_arrive = T0 + L / SPEED                 # ~47.6
    f_arr = F(t_arrive)

    # ---------- the walk in (eyes fixed on the golem once he can see him)
    key_place(pr, 1, (60, -2, 0), yaw=-90)
    key_place(pr, F(T0) - 1, (60, -2, 0), yaw=-90)
    key_pose(pr, F(T0) - 1, STAND_P)
    walk(pr, F(T0), f_arr, PLAYER_PATH, gait="walk", ground="auto", ease=(False, False), fade_end=True, stride_scale=1.25,
         look=G, look_limit=60, head=(-4, 0, 0), carry={"Arm.R": (-14, 0, -7)} if False else None)
    pz = ground_z(*P)
    key_place(pr, f_arr + 3, (P.x, P.y, pz), yaw=yaw_to(P, G))
    key_pose(pr, f_arr + 3, {**STAND_P, "Head": (-8, 0, 0)})
    key_lift(pr, f_arr + 3, 0)

    # ---------- pillar up: jump, place a block underfoot at the apex, land on it
    blocks = []
    jumps = [F(48.7), F(50.6), F(52.0)]
    z = pz
    for n, fj in enumerate(jumps):
        crouch = {**STAND_P, "Head": (28, 0, 0), "Torso": (14, 0, 0), "Leg.L": (-20, 0, 0), "Leg.R": (-20, 0, 0)}
        key_pose(pr, fj - 6, {**STAND_P, "Head": (10, 0, 0)})
        key_pose(pr, fj - 2, crouch)
        key_lift(pr, fj - 6, 0)
        key_lift(pr, fj - 2, -.08)
        key_lift(pr, fj, 0)
        anim.jump(pr, fj, 14, (P.x, P.y), (P.x, P.y), z, z + 1.0, apex=0.28, yaw=yaw_to(P, G))
        place = {**STAND_P, "Head": (40, 0, 0), "Torso": (18, 0, 0), "Arm.R": (-55, 0, -5),
                 "Leg.L": (-12, 0, 0), "Leg.R": (-12, 0, 0)}
        key_pose(pr, fj + 6, place)
        b = props.block(fx, f"pillar {n + 1}", "cobble", (P.x, P.y, z), fj + 8)
        anim.cue(fj, "jump", f"player:jump:{n}", .6)
        anim.cue(fj + 8, "putblock", f"pillar:block:{n}", 1.0, "stone")
        anim.cue(fj + 14, "step", f"player:land:{n}", .8, "player-land-stone")
        blocks.append((b, fj + 8))
        z += 1.0
        key_pose(pr, fj + 14, {**STAND_P, "Head": (14, 0, 0), "Leg.L": (-10, 0, 0), "Leg.R": (-10, 0, 0)})
        key_pose(pr, fj + 18, {**STAND_P, "Head": (10, 0, 0)})
    top = z
    state["pillar_top"] = top
    state["pillar_blocks"] = blocks
    # looks down at the golem from the top
    look_down = {**STAND_P, "Head": (32, 0, 0), "Torso": (8, 0, 0), "Arm.R": (-24, 0, -6)}
    key_pose(pr, F(53.2), look_down)
    key_pose(pr, F(60.5), {**look_down, "Head": (30, -4, 0)})
    key_place(pr, F(60.5), (P.x, P.y, top), yaw=yaw_to(P, G))

    # ---------- villagers react; he never turns
    cora, brin, nori, fenn, tavi = (T[n].rig for n in ("Cora", "Brin", "Nori", "Fenn", "Tavi"))
    rest_v = {"Torso": (0, 0, 0), "Head": (0, 0, 0), "Arm.L": (-10, 0, 7), "Arm.R": (-10, 0, -7)}
    wave = lambda r, f0, n=4, side="R": _wave(r, f0, n, side)
    # Cora on the far side of the path: turns, waves
    key_pose(cora, F(34.0), rest_v)
    key_pose(cora, F(35.4), {**rest_v, "Head": (0, -30, 0)})
    wave(cora, F(35.6), 4)
    key_pose(cora, F(38.6), {**rest_v, "Head": (0, 40, 0), "Arm.R": (-14, 0, -7)})
    # Brin by the garden: waves as he passes, lowers the hand when ignored
    key_pose(brin, F(37.6), rest_v)
    wave(brin, F(38.4), 3, "L")
    key_pose(brin, F(40.6), {**rest_v, "Head": (6, -50, 0), "Arm.L": (-40, 0, 6)})
    key_pose(brin, F(42.0), {**rest_v, "Head": (10, -60, 0), "Arm.L": (-10, 0, 7)})
    # Nori watches him cross the bridge
    key_pose(nori, F(40.0), rest_v)
    key_pose(nori, F(43.0), {**rest_v, "Head": (0, 50, 0)})

    # ---------- golem: notices the stranger, turns to face the pillar, tries to reach
    calm = {**REST_G, "Head": (14, 0, 0), "Arm.L": (-8, 0, 2)}
    golem_idle(gr, F(31.0), F(44.0), calm, amp=.8)
    key_pose(gr, F(44.4), {**calm, "Head": (6, 48, 0)})
    key_place(gr, F(46.4), (*G, 0), yaw=G_YAW_LIA)
    key_place(gr, F(48.4), (*G, 0), yaw=G_YAW_P)
    anim.cue(F(46.6), "creak", "golem:turn-to-player", .8)
    key_pose(gr, F(48.4), {**REST_G, "Head": (0, 0, 0)})
    # watching the tower rise: head tilts back
    key_pose(gr, F(50.8), {**REST_G, "Head": (-14, 0, 0)})
    key_pose(gr, F(52.4), {**REST_G, "Head": (-30, 0, 0), "Torso": (-4, 0, 0)})
    key_pose(gr, F(55.6), {**REST_G, "Head": (-34, 0, 0), "Torso": (-4, 0, 0)})
    f_g, l_g = golem_vectors(G_YAW_P)
    G2 = Vector(G) + f_g * 0.55
    state["G2"] = G2
    key_place(gr, F(55.8), (*G, 0), yaw=G_YAW_P)
    walk(gr, F(55.8), F(56.8), [G, tuple(G2)], gait="stomp", ground=0.0, stride_scale=.9,
         head=(-34, 0, 0))
    key_place(gr, F(56.9), (*G2, 0), yaw=G_YAW_P)
    anim.cue(F(56.25), "step", "golem:stomp:0", 1.2, "golem-stomp-grass")
    anim.cue(F(56.8), "step", "golem:stomp:1", 1.2, "golem-stomp-grass")
    reach_up = {**REST_G, "Head": (-38, 0, 0), "Torso": (-6, 0, 0), "Arm.L": (-168, 0, 6), "Arm.R": (-168, 0, -6)}
    swing = {**REST_G, "Head": (-32, 0, 0), "Torso": (10, 0, 0), "Arm.L": (-138, 0, 4), "Arm.R": (-140, 0, -4)}
    key_pose(gr, F(57.3), reach_up)
    key_pose(gr, F(57.8), swing)
    key_pose(gr, F(58.3), reach_up)
    key_pose(gr, F(58.8), swing)
    hits = [F(57.8), F(58.8)]
    for i, fh in enumerate(hits):
        anim.cue(fh, "thud", f"golem:hits-pillar:{i}", 1.1, "stone")
    anim.cue(F(57.2), "creak", "golem:reach", .8)
    state["golem_reach_hits"] = hits
    for i, fh in enumerate(hits):
        at = Vector((P.x, P.y, 0)) - Vector((f_g.x, f_g.y, 0)) * .55 + Vector((0, 0, 2.7))
        props.dust_ring(fx, f"pillar hit {i}", at, fh, count=8, seed=20 + i, radius=.6)
    key_pose(gr, F(59.6), {**swing, "Head": (-36, 0, 0)})
    state["golem_end_pose"] = (F(59.6), swing)

    # ---------- Lia: stands up, hides behind his leg, peeks
    LS = state["lia_seat"]
    sit = state["lia_sit_pose"]
    key_pose(lr, F(44.2), sit)
    key_lift(lr, F(44.2), -.30)
    key_place(lr, F(44.2), (*LS, 0), yaw=state["lia_seat_yaw"])
    up = {**REST_L, "Head": (-6, 30, 0)}
    key_pose(lr, F(44.9), up)
    key_lift(lr, F(44.9), 0)
    H = Vector(G) - f_g * 0.85 - l_g * 0.75
    state["lia_hide"] = H
    walk(lr, F(45.4), F(47.2), [tuple(LS), tuple(Vector(G) - l_g * 1.2), tuple(H)], gait="run",
         stride_scale=.6, ground=0.0, head=(-6, 0, 0))
    peek_yaw = yaw_to(H, P)
    key_place(lr, F(47.5), (*H, 0), yaw=peek_yaw)
    hide_pose = {**REST_L, "Head": (-20, 0, 0), "Torso": (0, -10, 0), "Arm.L": (-50, 0, 20), "Arm.R": (-30, 0, -10)}
    key_pose(lr, F(47.5), hide_pose)
    key_lift(lr, F(47.5), 0)
    peek = {**hide_pose, "Head": (-40, 0, -6), "Torso": (0, -16, 0)}
    key_pose(lr, F(52.0), hide_pose)
    key_pose(lr, F(53.4), peek)
    key_pose(lr, F(57.4), peek)
    flinch = {**peek, "Head": (-20, 0, 0), "Arm.L": (-80, 0, 30), "Arm.R": (-80, 0, -30)}
    key_pose(lr, F(57.9), flinch)
    key_pose(lr, F(59.6), flinch)

    # ---------- cameras
    def follow(name, t0, t1, offset, height, lens, fstop=4, look_h=1.35, dof=True):
        keys = []
        for k in range(5):
            t = t0 + (t1 - t0) * k / 4
            p = player_x_at(min(t, t_arrive))
            off = offset(t) if callable(offset) else offset
            keys.append((F(t), (p.x + off[0], p.y + off[1], height), (p.x, p.y, look_h), lens))
        return cut.camera(name, F(t0), keys, lens=lens, dof=dof, fstop=fstop)

    # S9 over the eastern rise: low, he walks into a close frame
    cut.camera("P2 S9 stranger", F(30.0), [
        (F(30.0), (11.2, -3.0, 0.45), (20.7, -2.0, 1.5), 40),
        (F(32.0), (11.1, -3.1, 0.45), (17.7, -2.0, 1.5), 36),
        (F(34.0), (11.0, -3.2, 0.45), (14.7, -2.0, 1.5), 30)], dof=True, fstop=4)
    # S10 side tracking past the houses
    follow("P2 S10 walk past", 34.0, 38.0, (-2.2, -1.6), 1.4, 30)
    # S11 Brin waves, he walks by
    cut.camera("P2 S11 ignored", F(38.0), [
        (F(38.0), (3.9, -5.1, 1.6), (5.6, -2.0, 1.35), 30),
        (F(41.0), (3.8, -5.0, 1.6), (4.2, -2.0, 1.35), 30)], dof=True, fstop=5)
    # S12 close on his face, dolly back across the bridge
    follow("P2 S12 his eyes", 41.0, 44.0, (-2.3, 0.35), 1.7, 45, fstop=2.0, look_h=1.6)
    # S13 his view: the golem, a slow push
    keys = []
    for k in range(4):
        t = 44.0 + 2.2 * k / 3
        p = player_x_at(t)
        d = (Vector(G) - p.to_2d()).normalized()
        side = Vector((-d.y, d.x))
        c = p.to_2d() - d * 1.4 + side * 0.75
        keys.append((F(t), (c.x, c.y, 2.35), (G[0], G[1], 2.0), 30 + 6 * k / 3))
    cut.camera("P2 S13 he sees iron", F(44.0), keys, lens=30, dof=True, fstop=4)
    # S14 he steps to the spot and starts the tower
    cut.camera("P2 S14 first block", F(47.0), [
        (F(47.0), (-0.9, -7.0, 1.2), (-4.2, -3.6, 1.3), 30),
        (F(50.0), (-1.2, -7.2, 1.5), (-4.2, -3.6, 2.0), 30)], dof=True, fstop=5.6)
    # S15 low beside the golem, looking up the tower
    low = Vector(G) + f_g * 0.2 - l_g * 2.2
    cut.camera("P2 S15 the tower", F(50.0), [
        (F(50.0), (low.x, low.y, 0.35), (P.x, P.y, 2.0), 22),
        (F(55.0), (low.x - .2, low.y + .1, 0.3), (P.x, P.y, 3.7), 22)], dof=True, fstop=8)
    # S16 wide from the west: Lia peeks, the golem reaches and can't
    cut.camera("P2 S16 out of reach", F(55.0), [
        (F(55.0), (-8.8, -1.5, 1.4), (-4.5, -3.2, 2.4), 28),
        (F(60.0), (-8.5, -1.7, 1.5), (-4.5, -3.3, 2.6), 28)], dof=True, fstop=8)
    return F(60.0)


def _wave(rig, f0, n, side):
    arm = f"Arm.{side}"
    sgn = -1 if side == "R" else 1
    for i in range(n * 2 + 1):
        z = sgn * (18 if i % 2 else -6)
        key_pose(rig, f0 + i * 5, {arm: (-150, 0, z)})
