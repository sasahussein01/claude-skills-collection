"""Part 1 (0:00-0:30): sunset, the poppy, the crack healed."""
import math
from mathutils import Vector

import anim
from anim import F, key_pose, key_place, key_lift, walk, yaw_to, hide
import props

# --- staging (shared with later parts)
G = (-5.0, -2.3)                 # golem's post at the west end of the bridge
G_YAW_WATCH = 90                 # facing east, over the bridge
G_YAW_LIA = -30                  # facing Lia, south-west


def golem_vectors(yaw):
    t = math.radians(yaw)
    f = Vector((math.sin(t), -math.cos(t)))
    left = Vector((math.cos(t), math.sin(t)))
    return f, left


_f, _l = golem_vectors(G_YAW_LIA)
FIST = Vector(G) + _f * 1.27 + _l * 0.82
L1 = FIST + _f * 0.45            # where Lia stands for the poppy
L2 = Vector(G) + _l * 1.48 + _f * 0.05   # beside his left arm, to heal the crack
CRACK_RAW = (1.68, 0.0, 2.05)
LIA_START = (-2.9, 1.0)

REST_G = {"Torso": (0, 0, 0), "Head": (0, 0, 0), "Arm.L": (-4, 0, 3), "Arm.R": (-4, 0, -3),
          "Leg.L": (0, 0, 0), "Leg.R": (0, 0, 0)}
REST_L = {"Torso": (0, 0, 0), "Head": (0, 0, 0), "Arm.L": (-8, 0, 8), "Arm.R": (-8, 0, -8),
          "Leg.L": (0, 0, 0), "Leg.R": (0, 0, 0)}


def golem_idle(rig, f0, f1, base_pose, period=72, amp=1.2):
    """Slow breathing between f0 and f1 on top of base_pose (keys every 18 frames)."""
    f = f0
    while f <= f1:
        ph = (f - f0) / period * math.tau
        p = {k: tuple(v) for k, v in base_pose.items()}
        tx, ty, tz = p.get("Torso", (0, 0, 0))
        p["Torso"] = (tx + amp * math.sin(ph), ty, tz)
        hx, hy, hz = p.get("Head", (0, 0, 0))
        p["Head"] = (hx - amp * .6 * math.sin(ph), hy, hz)
        key_pose(rig, f, p)
        f += period // 4


def part1(scene, T, cut, fx, state):
    gol, lia = T["Golem"], T["Lia"]
    gr, lr = gol.rig, lia.rig

    # ---------- props
    g_poppy = props.bone_item(gol, "poppy", "Arm.L", props.poppy_mesh, (0, .02, -.2), (148, 0, 0), .95)
    l_poppy = props.bone_item(lia, "poppy", "Arm.R", props.poppy_mesh, (0, .02, -.1), (160, 0, 0), .8)
    l_ingot = props.bone_item(lia, "ingot", "Arm.L", props.ingot_mesh, (0, .05, -.1), (180, 0, 0), .8)
    x = 1.68
    crack_arm = __import__("kit").golem_crack(gol, "arm", [
        (x, -.05, 2.25, .08, .24), (x, .04, 2.12, .22, .07), (x, .11, 2.0, .08, .22),
        (x, .02, 1.88, .18, .07), (x, -.07, 1.77, .08, .17), (x, -.19, 2.16, .16, .06),
        (x, .21, 2.30, .12, .06)], "Arm.L", axis="x")

    # ---------- timing
    f_lia_out = F(5.6)
    f_lia_arrive = F(9.6)
    f_turn0, f_turn1 = F(8.6), F(10.4)
    f_lower0, f_lower1 = F(10.6), F(13.4)
    f_swap = F(15.0)
    f_back = F(16.4)
    f_smell0, f_smell1 = F(17.2), F(18.2)
    f_hop1, f_hop2 = F(18.6), F(19.3)
    f_notice = F(20.6)
    f_pocket = F(23.9)
    f_reach = F(24.9)
    f_press = F(25.6)
    f_heal = F(26.4)
    f_sit0, f_sit1 = F(28.0), F(29.2)
    END = F(30.0)

    # ---------- golem
    key_place(gr, 1, (*G, 0), yaw=G_YAW_WATCH)
    key_pose(gr, 1, REST_G)
    key_lift(gr, 1, 0)
    golem_idle(gr, 1, f_turn0 - 6, REST_G)
    # notices Lia running: head first, then body
    key_pose(gr, f_turn0 - 6, {**REST_G, "Head": (0, 0, 0)})
    key_pose(gr, f_turn0 + 6, {**REST_G, "Head": (8, -55, 0)})
    key_place(gr, f_turn0 + 4, (*G, 0), yaw=G_YAW_WATCH)
    key_place(gr, f_turn1, (*G, 0), yaw=G_YAW_LIA)
    anim.cue(f_turn0 + 6, "creak", "golem:turn", .7)
    anim.cue(f_lower0 + 4, "creak", "golem:arm-lower", .8)
    anim.cue(f_swap, "rustle", "poppy:take", .8)
    key_pose(gr, f_turn1, {**REST_G, "Head": (18, 0, 0)})
    # slow offer: arm lowers toward her (arm rises forward from rest)
    offer = {**REST_G, "Head": (26, 6, 0), "Torso": (10, 0, 0), "Arm.L": (-58, 0, -4)}
    key_pose(gr, f_lower0, {**REST_G, "Head": (20, 0, 0)})
    key_pose(gr, f_lower1, offer)
    key_pose(gr, f_swap + 2, offer)
    back = {**REST_G, "Head": (24, 0, 0), "Torso": (4, 0, 0)}
    key_pose(gr, f_back + 6, back)
    golem_idle(gr, f_back + 6, f_notice, back, amp=.8)
    # stays still while she looks at the crack, then bends toward her as she heals it
    look_l = {**REST_G, "Head": (30, 42, 0), "Torso": (4, 0, 0), "Arm.L": (-6, 0, 6)}
    key_pose(gr, f_notice + 30, look_l)
    key_pose(gr, f_press, {**look_l, "Head": (34, 46, 0)})
    key_pose(gr, f_heal + 14, {**look_l, "Head": (26, 40, 0)})
    calm = {**REST_G, "Head": (14, 0, 0), "Arm.L": (-8, 0, 2)}
    key_pose(gr, f_sit0, calm)
    golem_idle(gr, f_sit0, END + 40, calm, amp=.8)
    hide(g_poppy, 1, False)
    hide(g_poppy, f_swap, True)

    # crack visible from the start, gone when healed
    hide(crack_arm, 1, False)
    hide(crack_arm, f_heal, True)

    # ---------- Lia
    key_place(lr, 1, (*LIA_START, 0), yaw=180)
    key_pose(lr, 1, REST_L)
    key_lift(lr, 1, 0)
    key_place(lr, f_lia_out - 1, (*LIA_START, 0), yaw=180)
    key_pose(lr, f_lia_out - 1, REST_L)
    path = [LIA_START, (-3.1, 0.0), (-3.75, -1.7), (-4.3, -3.6), tuple(L1)]
    walk(lr, f_lia_out, f_lia_arrive, path, gait="run", stride_scale=.62, ease=(False, True),
         head=(-6, 0, 0))
    face_g = yaw_to(L1, FIST)
    look_up = {**REST_L, "Head": (-28, 0, 0)}
    key_place(lr, f_lia_arrive + 5, (*L1, 0), yaw=face_g)
    key_pose(lr, f_lia_arrive + 5, look_up)
    key_lift(lr, f_lia_arrive + 5, 0)
    key_pose(lr, f_lower1 - 4, look_up)
    reach = {**REST_L, "Head": (-30, 0, 0), "Arm.R": (-88, 0, -6)}
    key_pose(lr, f_swap - 6, reach)
    key_pose(lr, f_swap + 2, reach)
    hold = {**REST_L, "Head": (-16, 0, 0), "Arm.R": (-62, 0, -12)}
    key_pose(lr, f_back, hold)
    # brings it to her face, smells it
    smell = {**REST_L, "Head": (10, 0, 6), "Arm.R": (-112, 0, -26), "Torso": (4, 0, 0)}
    key_pose(lr, f_smell0, smell)
    key_pose(lr, f_smell1, smell)
    # two happy hops
    happy = {**REST_L, "Head": (-14, 0, 0), "Arm.R": (-70, 0, -14), "Arm.L": (-30, 0, 30)}
    for fh in (f_hop1, f_hop2):
        anim.cue(fh + 5, "step", f"lia:hop:{fh}", .7, "lia-hop-grass")
        key_lift(lr, fh - 4, 0)
        key_lift(lr, fh, .2)
        key_lift(lr, fh + 5, 0)
    key_pose(lr, f_hop1 - 3, happy)
    key_pose(lr, f_hop2 + 5, happy)
    # notices the crack: head tilts up and right toward his arm, arm with poppy lowers
    notice = {**REST_L, "Head": (-24, -14, 0), "Arm.R": (-28, 0, -10)}
    key_pose(lr, f_notice, notice)
    key_place(lr, F(21.2), (*L1, 0), yaw=face_g)
    walk(lr, F(21.2), F(22.8), [tuple(L1), tuple(L1 + _l * .5), tuple(L2)], gait="walk", stride_scale=.6,
         head=(-20, 0, 0), carry={"Arm.R": (-28, 0, -10)})
    yaw2 = yaw_to(L2, Vector(G) + _f * 0.05)
    key_place(lr, F(23.1), (*L2, 0), yaw=yaw2)
    notice2 = {**REST_L, "Head": (-26, 0, 0), "Arm.R": (-28, 0, -10)}
    key_pose(lr, F(23.1), notice2)
    key_lift(lr, F(23.1), 0)
    key_pose(lr, f_pocket - 6, notice2)
    # left hand into the pocket -> ingot out
    notice = notice2
    pocket = {**notice, "Arm.L": (12, 0, -10), "Head": (8, 0, 0)}
    key_pose(lr, f_pocket, pocket)
    anim.cue(f_pocket, "rustle", "lia:pocket", .6)
    anim.cue(f_press, "clink", "ingot:press", .9)
    anim.cue(f_heal - 2, "shimmer", "heal", 1.0)
    hide(l_ingot, 1, True)
    hide(l_ingot, f_pocket + 2, False)
    ingot_up = {**notice, "Head": (-26, -10, 0), "Arm.L": (-70, 0, 6)}
    key_pose(lr, f_reach, ingot_up)
    press = {**notice, "Head": (-30, -8, 0), "Arm.L": (-112, 0, -8), "Torso": (-4, 0, 0)}
    key_pose(lr, f_press, press)
    key_lift(lr, f_press - 6, 0)
    key_lift(lr, f_press, .06)
    key_pose(lr, f_heal + 4, press)
    hide(l_ingot, f_heal + 2, True)
    after = {**REST_L, "Head": (-26, 0, 0), "Arm.R": (-36, 0, -12), "Arm.L": (-20, 0, 10)}
    key_pose(lr, f_heal + 14, after)
    key_lift(lr, f_heal + 14, 0)
    # sits down in the grass beside him, poppy in her lap
    key_place(lr, f_sit0, (*L2, 0), yaw=yaw2)
    seat = Vector(G) + _f * 0.6 + _l * 1.25
    key_place(lr, f_sit1, (seat.x, seat.y, 0), yaw=G_YAW_LIA + 10)
    sit = {"Torso": (-6, 0, 0), "Head": (-14, 0, 0), "Leg.L": (-86, 0, 4), "Leg.R": (-86, 0, -4),
           "Arm.L": (-40, 0, 14), "Arm.R": (-58, 0, -10)}
    key_pose(lr, f_sit0 + 6, after)
    key_pose(lr, f_sit1, sit)
    key_lift(lr, f_sit0 + 6, 0)
    key_lift(lr, f_sit1, -.30)
    anim.cue(f_sit1 - 2, "thud", "lia:sit", .4, "soft")
    key_pose(lr, END + 40, {**sit, "Head": (-20, 6, 0)})
    state["lia_seat"] = (seat.x, seat.y)
    state["lia_sit_pose"] = {**sit, "Head": (-20, 6, 0)}
    state["lia_seat_yaw"] = G_YAW_LIA + 10
    hide(l_poppy, 1, True)
    hide(l_poppy, f_swap, False)

    # ---------- the healing sparkle
    at = props.bone_point(gr, "Arm.L", CRACK_RAW, gol.st, f_heal)
    props.sparkle_burst(fx, "heal", at, f_heal - 2, count=18, spread=.5, rise=.5, seed=4)
    props.sparkle_burst(fx, "heal2", at, f_heal + 3, count=8, color="ffffff", spread=.3, rise=.7, seed=8)

    # ---------- cameras
    cut.camera("P1 S1 establishing", 1, [
        (1, (11.0, -17.0, 6.5), (-5.0, -1.0, 4.2), 30),
        (F(5.0), (7.5, -12.5, 3.8), (-5.0, -2.0, 3.0), 30)], lens=30)
    cut.camera("P1 S2 Lia runs", F(5.0), [
        (F(5.0), (-4.2, -5.6, 0.9), (-3.0, 1.0, 1.0), 34),
        (F(7.4), (-4.3, -5.8, 0.9), (-3.6, -1.3, 0.95), 32),
        (F(9.0), (-4.4, -6.2, 0.95), (-4.8, -3.6, 1.0), 30)], dof=True, fstop=4)
    over = Vector(L1) + _f * 1.6 - _l * 0.75
    cut.camera("P1 S3 golem offers", F(9.0), [
        (F(9.0), (over.x, over.y, 0.85), (G[0], G[1], 2.1), 26),
        (F(13.0), (over.x + _f.x * .25, over.y + _f.y * .25, 0.8), (G[0] + _l.x * .4, G[1] + _l.y * .4, 1.75), 28)], dof=True, fstop=5.6)
    mid = (FIST + Vector(L1)) / 2
    side = mid + _l * 2.3 + _f * 1.3
    cut.camera("P1 S4 hand-off", F(13.0), [
        (F(13.0), (side.x, side.y, 1.3), (mid.x, mid.y, 1.3), 40),
        (F(17.0), (side.x - _l.x * .3, side.y - _l.y * .3, 1.2), (mid.x, mid.y, 1.12), 42)],
        dof=True, fstop=2.4)
    front = Vector(L1) - _f * 0.95 + _l * 1.05
    cut.camera("P1 S5 Lia smiles", F(17.0), [
        (F(17.0), (front.x, front.y, 0.95), (L1.x, L1.y, 1.02), 40),
        (F(20.5), (front.x + _f.x * .2, front.y + _f.y * .2, 0.95), (L1.x, L1.y, 1.05), 42)],
        dof=True, fstop=2.0)
    crack_at = props.bone_point(gr, "Arm.L", CRACK_RAW, gol.st, F(22.0))
    v1 = crack_at + Vector((_l.x * 2.2 + _f.x * 1.2, _l.y * 2.2 + _f.y * 1.2, 0.1))
    v2 = crack_at + Vector((_l.x * 1.9 + _f.x * 1.0, _l.y * 1.9 + _f.y * 1.0, 0.15))
    cut.camera("P1 S6 the crack", F(20.5), [
        (F(20.5), tuple(v1), tuple(crack_at), 62),
        (F(23.5), tuple(v2), tuple(crack_at), 66)], dof=True, fstop=2.8)
    m2 = (Vector(L2) + crack_at.to_2d()) / 2
    med = m2 + _f * 1.9 + _l * 1.7
    cut.camera("P1 S7 healing", F(22.2), [
        (F(22.2), (med.x, med.y, 1.05), (m2.x, m2.y, 1.15), 36),
        (F(27.5), (med.x - _f.x * .4, med.y - _f.y * .4, 1.1), (m2.x, m2.y, 1.2), 38)],
        dof=True, fstop=4)
    cut.camera("P1 S8 two-shot sunset", F(27.5), [
        (F(27.5), (-1.2, -6.1, 0.7), (-4.6, -2.4, 1.5), 36),
        (END + 40, (-1.6, -5.8, 0.72), (-4.6, -2.4, 1.5), 38)], dof=True, fstop=8)
    return END
