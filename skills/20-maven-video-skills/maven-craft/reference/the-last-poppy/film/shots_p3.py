"""Part 3 (1:00-1:50): the strikes, Lia's last ingot, the fall, iron and one poppy."""
import math
import random
from mathutils import Vector

import bpy
import anim
import kit
from anim import F, key_pose, key_place, key_lift, walk, yaw_to, hide
import props
from shots_p1 import G, golem_vectors, REST_G, REST_L
from shots_p2 import P, STAND_P, G_YAW_P


def part3(scene, T, cut, fx, state):
    pl, gol, lia = T["Player"], T["Golem"], T["Lia"]
    pr, gr, lr = pl.rig, gol.rig, lia.rig
    top = state["pillar_top"]
    G2 = state["G2"]
    f_g, l_g = golem_vectors(G_YAW_P)
    p_yaw = yaw_to(P, G2)

    # ---------- cracks that spread with every hit
    cr = {}
    cr["head"] = kit.golem_crack(gol, "head", [
        (.12, -.575, 4.46, .07, .16), (.05, -.575, 4.36, .16, .06), (-.02, -.575, 4.26, .07, .16),
        (.06, -.575, 4.16, .12, .05)], "Head")
    cr["chest1"] = kit.golem_crack(gol, "chest1", [
        (.30, -.605, 3.55, .08, .22), (.22, -.605, 3.42, .2, .07), (.14, -.605, 3.28, .08, .24),
        (.22, -.605, 3.13, .18, .07), (.30, -.605, 2.98, .08, .22), (.38, -.605, 2.86, .14, .06)], "Torso")
    cr["chest2"] = kit.golem_crack(gol, "chest2", [
        (-.70, -.585, 3.45, .08, .26), (-.62, -.585, 3.30, .2, .07), (-.52, -.585, 3.16, .08, .22),
        (-.60, -.585, 3.02, .2, .07), (-.82, -.585, 3.60, .14, .06), (-.44, -.585, 2.70, .08, .3),
        (-.52, -.585, 2.55, .2, .06)], "Torso")
    cr["leg"] = kit.golem_crack(gol, "leg", [
        (-.40, -.345, 1.40, .08, .22), (-.48, -.345, 1.26, .18, .07), (-.40, -.345, 1.10, .08, .24),
        (-.34, -.345, .94, .14, .06)], "Leg.R")
    cr["armR"] = kit.golem_crack(gol, "armR", [
        (-1.68, -.05, 2.60, .08, .26), (-1.68, .05, 2.44, .22, .07), (-1.68, .12, 2.30, .08, .22),
        (-1.68, .02, 2.16, .2, .07)], "Arm.R", axis="x")
    cr["chest3"] = kit.golem_crack(gol, "chest3", [
        (.02, -.605, 2.60, .5, .07), (-.22, -.605, 2.48, .08, .2), (.28, -.605, 2.48, .08, .2),
        (.52, -.605, 2.40, .2, .06), (-.40, -.605, 2.36, .14, .06)], "Torso")
    for o in cr.values():
        hide(o, 1, True)

    # ---------- player strikes
    stand = {**STAND_P, "Head": (30, 0, 0), "Torso": (8, 0, 0), "Arm.R": (-24, 0, -6)}
    raise_ = {**STAND_P, "Head": (26, 0, 0), "Torso": (-6, 0, 0), "Arm.R": (-178, 0, -10), "Arm.L": (-40, 0, 20)}
    slash = {**STAND_P, "Head": (40, 0, 0), "Torso": (26, 0, 0), "Arm.R": (-62, 0, 4), "Arm.L": (-20, 0, 12),
             "Leg.L": (-14, 0, 0), "Leg.R": (10, 0, 0)}

    def strike(fs, wind=8, hold=3, rec=9):
        key_pose(pr, fs - wind - 2, stand)
        key_pose(pr, fs - 2, raise_)
        key_pose(pr, fs, slash)
        key_pose(pr, fs + hold, slash)
        key_pose(pr, fs + hold + rec, stand)

    guard = {**REST_G, "Head": (-30, 0, 0), "Torso": (-4, 0, 0), "Arm.L": (-60, 0, 10), "Arm.R": (-60, 0, -10)}

    def hit(fs, crack=None, heavy=1.0, base_pose=guard, lift=0.0):
        kit.key_hit(fs, .6, 5)
        key_pose(gr, fs - 1, base_pose)
        rec = {**base_pose, "Head": (base_pose["Head"][0] + 22 * heavy, 0, 8 * heavy),
               "Torso": (base_pose["Torso"][0] - 10 * heavy, 0, 4 * heavy)}
        key_pose(gr, fs + 2, rec)
        key_pose(gr, fs + 12, base_pose)
        key_lift(gr, fs - 1, lift)
        key_lift(gr, fs + 2, lift - .06 * heavy)
        key_lift(gr, fs + 12, lift)
        if crack:
            hide(cr[crack], fs, False)
        at = props.bone_point(gr, "Head", (0, -.6, 4.2), gol.st, fs)
        props.sparkle_burst(fx, f"hit {fs}", at, fs, count=10, color="ffe6c0", spread=.55, rise=.2,
                            life=9, seed=fs, size=.07)

    key_place(pr, F(60.0), (P.x, P.y, top), yaw=p_yaw)
    key_pose(pr, F(60.0), stand)
    key_lift(pr, F(60.0), 0)
    key_place(gr, F(60.0), (*G2, 0), yaw=G_YAW_P)
    key_pose(gr, F(60.0), state["golem_end_pose"][1])
    key_pose(gr, F(60.6), guard)
    key_lift(gr, F(60.0), 0)

    strikes = [(F(61.3), "head", 1.0), (F(62.8), None, .8), (F(65.8), "chest1", 1.0),
               (F(67.6), "chest2", 1.1), (F(69.6), "leg", 1.2), (F(71.4), "armR", 1.2), (F(72.9), "chest3", 1.4)]
    state["strikes"] = [s[0] for s in strikes]
    # golem fights back between strikes 2 and 3: swings at the tower, can't reach
    swing_up = {**REST_G, "Head": (-38, 0, 0), "Torso": (-6, 0, 0), "Arm.L": (-168, 0, 6), "Arm.R": (-168, 0, -6)}
    swing = {**REST_G, "Head": (-32, 0, 0), "Torso": (10, 0, 0), "Arm.L": (-138, 0, 4), "Arm.R": (-140, 0, -4)}
    for fs, crack, heavy in strikes:
        strike(fs)
        anim.cue(fs - 2, "swing", f"sword:swing:{fs}", heavy)
        anim.cue(fs, "clang", f"golem:hit:{fs}", heavy)
        if crack:
            anim.cue(fs + 1, "crack", f"golem:crack:{crack}", heavy)
    # golem keyframes in order
    hit(strikes[0][0], "head", 1.0)
    hit(strikes[1][0], None, .8)
    key_pose(gr, F(63.8), swing_up)
    key_pose(gr, F(64.3), swing)
    key_pose(gr, F(64.8), swing_up)
    key_pose(gr, F(65.2), swing)
    for i, fh in enumerate((F(64.3), F(65.2))):
        anim.cue(fh, "thud", f"golem:hits-pillar-b:{i}", 1.1, "stone")
        at = Vector((P.x, P.y, 0)) - Vector((f_g.x, f_g.y, 0)) * .55 + Vector((0, 0, 2.7))
        props.dust_ring(fx, f"pillar hit b{i}", at, fh, count=8, seed=40 + i, radius=.6)
    key_pose(gr, F(65.6), guard)
    hit(strikes[2][0], "chest1", 1.0)
    weaker = {**guard, "Arm.L": (-40, 0, 12), "Arm.R": (-36, 0, -12), "Torso": (2, 0, 0), "Head": (-24, 0, 0)}
    hit(strikes[3][0], "chest2", 1.1, weaker)
    sag = {**weaker, "Torso": (10, 0, 0), "Head": (-14, 0, 0), "Arm.L": (-18, 0, 10), "Arm.R": (-14, 0, -12),
           "Leg.R": (-14, 0, 0), "Leg.L": (8, 0, 0)}
    hit(strikes[4][0], "leg", 1.2, sag, lift=-.05)
    hit(strikes[5][0], "armR", 1.2, sag, lift=-.08)
    kneel = {**sag, "Torso": (16, 0, 0), "Head": (-10, 0, 0), "Leg.R": (-40, 0, 0), "Leg.L": (30, 0, 0),
             "Arm.R": (-4, 0, -14)}
    hit(strikes[6][0], "chest3", 1.4, kneel, lift=-.28)

    # ---------- Lia runs out with her last ingot
    H = state["lia_hide"]
    LH = P + (Vector(G2) - P) * 0.42 + l_g * 0.15     # at the tower's foot, facing him
    face_gol = yaw_to(LH, G2)
    ingot2 = props.bone_item(lia, "ingot2", "Arm.R", props.ingot_mesh, (0, .05, -.1), (180, 0, 0), .8)
    hide(ingot2, 1, True)
    peek = {**REST_L, "Head": (-40, 0, -6), "Torso": (0, -16, 0), "Arm.L": (-50, 0, 20), "Arm.R": (-30, 0, -10)}
    key_pose(lr, F(60.0), peek)
    horror = {**REST_L, "Head": (-24, 0, 0), "Arm.L": (-70, 0, 26), "Arm.R": (-74, 0, -26), "Torso": (-6, 0, 0)}
    key_pose(lr, F(73.4), horror)
    key_pose(lr, F(74.8), horror)
    grip = {**REST_L, "Head": (-10, 0, 0), "Arm.R": (-60, 0, -8), "Arm.L": (-30, 0, 10)}
    key_pose(lr, F(75.6), grip)
    hide(ingot2, F(75.4), False)
    hide(lia.parts["poppy"], F(75.4), True)
    key_place(lr, F(76.4), (*H, 0), yaw=yaw_to(H, LH))
    walk(lr, F(76.4), F(78.4), [tuple(H), tuple(Vector(G2) - l_g * 1.1 + f_g * .3), tuple(LH)],
         gait="run", stride_scale=.6, ground=0.0, head=(-10, 0, 0), carry={"Arm.R": (-60, 0, -8)})
    key_place(lr, F(78.6), (*LH, 0), yaw=face_gol)
    hold_up = {**REST_L, "Head": (-38, 0, 0), "Arm.R": (-160, 0, -6), "Arm.L": (-40, 0, 14), "Torso": (-6, 0, 0)}
    key_pose(lr, F(78.6), {**hold_up, "Arm.R": (-120, 0, -6)})
    key_pose(lr, F(79.3), hold_up)
    key_lift(lr, F(78.6), 0)
    key_lift(lr, F(79.3), .05)
    key_pose(lr, F(82.0), hold_up)
    key_lift(lr, F(82.0), .05)
    # the golem lifts his head to her
    key_pose(gr, F(78.0), kneel)
    key_pose(gr, F(79.6), {**kneel, "Head": (24, 0, 0), "Torso": (22, 0, 0)})
    key_pose(gr, F(82.0), {**kneel, "Head": (26, 0, 0), "Torso": (22, 0, 0)})

    # player leans down and flicks it out of her hand
    f_knock = F(82.6)
    lean = {**STAND_P, "Head": (52, 0, 0), "Torso": (30, 0, 0), "Arm.R": (-40, 0, 30), "Arm.L": (-30, 0, 20),
            "Leg.L": (-24, 0, 0), "Leg.R": (-24, 0, 0)}
    flick = {**lean, "Arm.R": (-86, 0, -26)}
    key_pose(pr, F(81.4), stand)
    key_pose(pr, f_knock - 4, lean)
    key_pose(pr, f_knock, flick)
    key_pose(pr, f_knock + 10, flick)
    key_pose(pr, F(84.5), stand)
    hide(ingot2, f_knock, True)
    anim.cue(f_knock - 2, "swing", "sword:flick", .6)
    anim.cue(f_knock, "clink", "ingot:knocked", 1.0)
    anim.cue(f_knock + 16, "clink", "ingot:lands", .8, "ground")
    anim.cue(f_knock + 9, "thud", "lia:falls", .6, "soft")
    hand = props.bone_point(lr, "Arm.R", (-.72, -.1, 1.45), lia.st, f_knock)
    hand.z = max(hand.z, 1.7)
    land = Vector(LH) + l_g * 1.3 + f_g * 0.5
    loose = kit.world_prop("Loose ingot", lambda b: kit.ingot_blocks(b, (0, 0, 0), .8), fx)
    hide(loose, 1, True)
    hide(loose, f_knock, False)
    n = 16
    for i in range(n + 1):
        u = i / n
        p = hand.lerp(Vector((land.x, land.y, 0.05)), u)
        p.z += 1.0 * 4 * u * (1 - u) if u < 1 else 0
        p.z = max(p.z, .05)
        key_place(loose, f_knock + i, tuple(p), yaw=u * 540, pitch=u * 400)
    key_place(loose, f_knock + n + 3, (land.x, land.y, .12), yaw=560, pitch=360)
    key_place(loose, f_knock + n + 6, (land.x, land.y, .05), yaw=570, pitch=360)
    state["loose_ingot"] = (loose, land)
    # Lia knocked down onto her bottom
    fallen = {"Torso": (-14, 0, 0), "Head": (-20, 0, 0), "Leg.L": (-80, 0, 6), "Leg.R": (-72, 0, -6),
              "Arm.L": (-10, 0, 30), "Arm.R": (-60, 0, -40)}
    key_pose(lr, f_knock + 2, {**hold_up, "Arm.R": (-150, 0, -40), "Head": (-30, 0, 0)})
    key_lift(lr, f_knock + 2, .05)
    sit_spot = Vector(LH) + l_g * 0.65 - f_g * 0.15
    key_place(lr, f_knock + 2, (*LH, 0), yaw=face_gol)
    key_place(lr, f_knock + 9, (*sit_spot, 0), yaw=face_gol - 15)
    key_pose(lr, f_knock + 9, fallen)
    key_lift(lr, f_knock + 9, -.34)
    reach_ing = {**fallen, "Head": (0, -40, 0), "Arm.L": (-60, 0, 50), "Torso": (-4, 0, 0)}
    key_pose(lr, F(86.0), reach_ing)
    key_pose(lr, F(88.4), reach_ing)
    key_lift(lr, F(88.4), -.34)

    # ---------- the final blow, in slow motion
    f_final = F(91.2)
    key_pose(gr, F(85.0), {**kneel, "Head": (30, 0, 0), "Torso": (22, 0, 0)})
    tender = {**kneel, "Head": (34, -30, 0), "Torso": (24, 0, 0), "Arm.L": (-30, 0, 4)}
    key_pose(gr, F(88.6), tender)          # he looks at her
    key_pose(gr, f_final - 1, tender)
    key_lift(gr, f_final - 1, -.28)
    key_pose(pr, F(88.4), stand)
    key_pose(pr, F(89.8), raise_)          # slow raise
    key_pose(pr, f_final - 2, {**raise_, "Arm.R": (-185, 0, -10)})
    key_pose(pr, f_final, slash)
    key_pose(pr, f_final + 20, slash)
    key_pose(pr, F(94.0), stand)
    hide_frames = []
    kit.key_hit(f_final, .7, 8)
    anim.cue(f_final - 3, "swing", "sword:final", 1.6)
    anim.cue(f_final, "clang", "golem:final-hit", 1.8)
    anim.cue(f_final + 14, "powerdown", "golem:eyes", 1.0)
    anim.cue(f_final + 26, "creak", "golem:topples", 1.0)
    props.sparkle_burst(fx, "final hit", props.bone_point(gr, "Head", (0, -.6, 4.2), gol.st, f_final), f_final,
                        count=16, color="ffe6c0", spread=.8, rise=.3, life=12, seed=91, size=.08)
    # eyes go dark
    eye = gol.eye_mat
    bsdf = eye.node_tree.nodes.get("Principled BSDF")
    sock = bsdf.inputs["Emission Strength"]
    for f, v in ((1, 3.0), (f_final + 6, 3.0), (f_final + 14, 1.2), (f_final + 18, 2.2), (f_final + 30, 0.0)):
        sock.default_value = v
        sock.keyframe_insert("default_value", frame=f)
    # he tips backwards and falls (pivot at the feet)
    key_pose(gr, f_final + 2, {**tender, "Head": (10, -20, 0), "Torso": (4, 0, 0)})
    key_place(gr, f_final + 24, (*G2, 0), yaw=G_YAW_P, pitch=0)
    key_lift(gr, f_final + 24, -.28)
    f_ground = f_final + 52
    key_place(gr, f_ground, (*G2, 0), yaw=G_YAW_P, pitch=-88)
    key_place(gr, f_ground + 4, (*G2, 0), yaw=G_YAW_P, pitch=-82)
    key_place(gr, f_ground + 8, (*G2, 0), yaw=G_YAW_P, pitch=-88)
    key_lift(gr, f_ground, -.05)
    limp = {"Torso": (0, 0, 0), "Head": (-10, 0, 0), "Arm.L": (-10, 0, 30), "Arm.R": (-6, 0, -34),
            "Leg.L": (0, 0, 0), "Leg.R": (0, 0, 0)}
    key_pose(gr, f_ground, limp)
    anim.set_interp(gr, "BEZIER")
    # make the fall accelerate: ease-in on the pitch curve between the two keys
    for fc in anim.fcurves(gr):
        if fc.data_path == "rotation_euler" and fc.array_index == 0:
            for k in fc.keyframe_points:
                if abs(k.co.x - (f_final + 24)) < .5:
                    k.interpolation = "BEZIER"
                    k.easing = "EASE_IN"
                    k.interpolation = "QUAD"
    lying = Vector(G2) - f_g * 1.5
    props.dust_ring(fx, "golem lands", (lying.x, lying.y, 0), f_ground, count=22, seed=5, radius=2.2)
    anim.cue(f_ground, "crash", "golem:falls", 1.8)
    state["f_ground"] = f_ground

    # ---------- poof: body gone, iron and one poppy left
    f_poof = F(98.0)
    props.smoke_puff(fx, "golem poof", (lying.x, lying.y, 0), f_poof - 2, count=30, seed=7, radius=1.6)
    anim.cue(f_poof - 1, "poof", "golem:poof", 1.0)
    for o in [gol.parts["body"], *cr.values(), gol.parts.get("crack arm")]:
        if o:
            hide(o, f_poof, True)
    for o in gol.group.objects:
        if o.type == "MESH" and o.name.startswith("Golem | ") and o not in cr.values():
            hide(o, f_poof, True)
    rng = random.Random(12)
    drops = []
    for i in range(4):
        d = Vector(lying) + Vector((rng.uniform(-.7, .7), rng.uniform(-.7, .7)))
        o = kit.world_prop(f"Drop ingot {i}", lambda b: kit.ingot_blocks(b, (0, 0, 0), .9), fx)
        drops.append((o, d))
    pd = Vector(lying) + l_g * 0.4 - f_g * .3
    poppy_drop = kit.world_prop("Drop poppy", lambda b: kit.poppy_blocks(b, (0, 0, .22), .9), fx)
    drops.append((poppy_drop, pd))
    state["drops"] = drops
    state["f_poof"] = f_poof
    for o, d in drops:
        hide(o, 1, True)
        hide(o, f_poof + 2, False)

    # player jumps down and collects; iron flies to him, the poppy he looks at and throws
    f_jump = F(100.4)
    Q = Vector(G2) - f_g * .1 + l_g * .6
    key_pose(pr, f_jump - 6, {**STAND_P, "Head": (30, 0, 0), "Leg.L": (-30, 0, 0), "Leg.R": (-30, 0, 0), "Torso": (16, 0, 0)})
    key_place(pr, f_jump, (P.x, P.y, top), yaw=p_yaw)
    anim.jump(pr, f_jump, 16, (P.x, P.y), (Q.x, Q.y), top, 0.0, apex=0.5, yaw=yaw_to(P, Q))
    key_pose(pr, f_jump + 8, {**STAND_P, "Arm.L": (-60, 0, 40), "Arm.R": (-70, 0, -40), "Head": (10, 0, 0)})
    land_c = {**STAND_P, "Torso": (24, 0, 0), "Head": (6, 0, 0), "Leg.L": (-40, 0, 0), "Leg.R": (-40, 0, 0)}
    key_pose(pr, f_jump + 16, land_c)
    key_lift(pr, f_jump + 15, 0)
    key_lift(pr, f_jump + 17, -.25)
    anim.cue(f_jump, "jump", "player:jump-down", .7)
    anim.cue(f_jump + 16, "step", "player:land-ground", 1.3, "player-land-grass")
    key_lift(pr, f_jump + 24, 0)
    key_pose(pr, f_jump + 24, STAND_P)
    # walk through the drops
    path = [tuple(Q)] + [tuple(d) for o, d in drops[:4]]
    path = [tuple(Q), tuple(drops[1][1]), tuple(drops[0][1]), tuple(drops[3][1]), tuple(drops[2][1])]
    f_w0, f_w1 = f_jump + 28, F(103.4)
    walk(pr, f_w0, f_w1, path, gait="walk", ground=0.0, stride_scale=.8, head=(18, 0, 0))
    # each ingot hops to him when he is near
    for idx, (o, d) in enumerate(drops[:4]):
        fn = None
        for f in range(f_w0, f_w1 + 1):
            scene.frame_set(f)
            if (pr.matrix_world.translation.to_2d() - d).length < .75:
                fn = f
                break
        fn = fn or (f_w1 - 4 + idx)
        anim.cue(fn + 6, "pickup", f"pickup:{idx}", .8)
        state.setdefault("pickups", []).append(fn)
        # bob until picked up
        for f in range(f_poof + 2, fn, 3):
            key_place(o, f, (d.x, d.y, .25 + .07 * math.sin(f * .25)), yaw=(f * 6) % 360)
        for i in range(7):
            scene.frame_set(fn + i)
            tgt = pr.matrix_world.translation + Vector((0, 0, 1.1))
            u = (i + 1) / 7
            cur = Vector((d.x, d.y, .25)).lerp(tgt, u)
            key_place(o, fn + i, tuple(cur))
            o.scale = (1 - u * .9,) * 3
            o.keyframe_insert("scale", frame=fn + i)
        hide(o, fn + 7, True)
    # poppy keeps bobbing until he picks it up
    f_pick = F(105.0)
    for f in range(f_poof + 2, f_pick, 3):
        key_place(poppy_drop, f, (pd.x, pd.y, .1 + .05 * math.sin(f * .25)), yaw=(f * 5) % 360)
    pp_yaw = yaw_to(path[-1], pd)
    key_place(pr, f_w1 + 2, (*path[-1], 0), yaw=pp_yaw)
    walk(pr, f_w1 + 2, f_pick - 6, [path[-1], tuple(Vector(path[-1]).lerp(pd, .55))], gait="walk", ground=0.0,
         stride_scale=.7, head=(24, 0, 0))
    bend = {**STAND_P, "Torso": (40, 0, 0), "Head": (20, 0, 0), "Arm.L": (-70, 0, 6)}
    key_pose(pr, f_pick, bend)
    hide(poppy_drop, f_pick, True)
    anim.cue(f_pick, "rustle", "player:picks-poppy", .6)
    held = props.bone_item(pl, "poppy", "Arm.L", props.poppy_mesh, (0, .02, -.12), (160, 0, 0), .9)
    hide(held, 1, True)
    hide(held, f_pick, False)
    look = {**STAND_P, "Head": (16, 10, 0), "Arm.L": (-88, 0, -14)}
    key_pose(pr, f_pick + 12, look)
    key_pose(pr, F(106.6), look)                 # a beat: he looks at it
    wind = {**STAND_P, "Head": (0, 0, 0), "Arm.L": (-150, 0, 30), "Torso": (-6, 0, 0)}
    toss = {**STAND_P, "Head": (0, 0, 0), "Arm.L": (-40, 0, 60), "Torso": (4, 0, 0)}
    f_toss = F(107.3)
    key_pose(pr, f_toss - 5, wind)
    key_pose(pr, f_toss, toss)
    key_pose(pr, f_toss + 10, STAND_P)
    hide(held, f_toss, True)
    anim.cue(f_toss - 1, "swish", "poppy:toss", .6)
    anim.cue(f_toss + 26, "rustle", "poppy:lands", .5, "ground")
    # it arcs over his shoulder and lands in front of Lia
    scene.frame_set(f_toss)
    start = held.matrix_world.translation.copy()
    spot = Vector(state.get("lia_sit_spot", (0, 0))) if "lia_sit_spot" in state else None
    lia_pos = sit_spot
    lia_fwd = Vector((math.sin(math.radians(face_gol - 15)), -math.cos(math.radians(face_gol - 15))))
    landing = lia_pos + lia_fwd * .75
    flying = kit.world_prop("Tossed poppy", lambda b: kit.poppy_blocks(b, (0, 0, .22), .9), fx)
    hide(flying, 1, True)
    hide(flying, f_toss, False)
    n = 26
    for i in range(n + 1):
        u = i / n
        p = start.lerp(Vector((landing.x, landing.y, 0.02)), u)
        p.z += 1.8 * 4 * u * (1 - u)
        key_place(flying, f_toss + i, tuple(p), yaw=u * 300, pitch=math.sin(u * math.pi * 3) * 60 * (1 - u))
    key_place(flying, f_toss + n + 3, (landing.x, landing.y, .06), yaw=310, pitch=-70)
    key_place(flying, f_toss + n + 6, (landing.x, landing.y, .03), yaw=312, pitch=-82)
    state["ground_poppy"] = (flying, landing)
    # he walks away east, out of the village
    key_place(pr, f_toss + 14, (*pd.lerp(Vector(path[-1]), .45), 0), yaw=yaw_to(pd, (3, -1.9)))
    walk(pr, f_toss + 14, F(110.0), [tuple(pd.lerp(Vector(path[-1]), .45)), (-3.4, -1.9), (-0.5, -1.9)],
         gait="walk", ground="auto", ease=(True, False), stride_scale=1.2, head=(-4, 0, 0))
    # Lia: stares at the poppy, hands in lap
    stare = {**fallen, "Head": (18, 0, 0), "Arm.L": (-50, 0, 10), "Arm.R": (-50, 0, -10)}
    key_pose(lr, F(96.0), {**fallen, "Head": (-6, 0, 0)})
    key_pose(lr, F(108.6), {**fallen, "Head": (6, 0, 0)})
    key_pose(lr, F(109.4), stare)
    key_pose(lr, F(112.0), stare)
    key_lift(lr, F(112.0), -.34)
    state["lia_sit_spot"] = (sit_spot.x, sit_spot.y)
    state["lia_sit_yaw"] = face_gol - 15
    state["lia_stare"] = stare

    # ---------- cameras
    mid_pg = Vector(G2).lerp(P, .5)
    behind = mid_pg - l_g * 3.6 + f_g * 0.3
    cut.camera("P3 S17 first strike", F(60.0), [
        (F(60.0), (behind.x, behind.y, 2.6), (mid_pg.x, mid_pg.y, 2.6), 30),
        (F(63.5), (behind.x - l_g.x * .3, behind.y - l_g.y * .3, 2.5), (mid_pg.x, mid_pg.y, 2.5), 32)], dof=True, fstop=5.6)
    side = Vector(G2).lerp(P, .5) + l_g * 6.0
    cut.camera("P3 S18 can't reach", F(63.5), [
        (F(63.5), (side.x, side.y, 1.4), (P.x * .5 + G2.x * .5, P.y * .5 + G2.y * .5, 2.4), 24),
        (F(67.0), (side.x - l_g.x * .6, side.y - l_g.y * .6, 1.5), (P.x * .5 + G2.x * .5, P.y * .5 + G2.y * .5, 2.4), 25)],
        dof=True, fstop=8)
    # montage of strikes
    fr = Vector(G2) + f_g * 1.0 - l_g * 2.8
    cut.camera("P3 S19a chest", F(67.0), [
        (F(67.0), (fr.x, fr.y, 2.4), (G2.x, G2.y, 2.0), 32),
        (F(69.0), (fr.x + .1, fr.y, 2.4), (G2.x, G2.y, 1.9), 34)], dof=True, fstop=4)
    low2 = Vector(G2) - f_g * 1.8 + l_g * 1.2
    cut.camera("P3 S19b from behind him", F(69.0), [
        (F(69.0), (low2.x, low2.y, 0.6), (P.x, P.y, 2.8), 24),
        (F(71.0), (low2.x, low2.y, 0.55), (P.x, P.y, 3.0), 24)], dof=True, fstop=8)
    hi = Vector((P.x, P.y)) + l_g * 1.8 - f_g * .4
    cut.camera("P3 S19c above", F(71.0), [
        (F(71.0), (hi.x, hi.y, top + 2.2), (G2.x, G2.y, 1.6), 28),
        (F(72.5), (hi.x, hi.y, top + 2.1), (G2.x, G2.y, 1.5), 28)], dof=True, fstop=5.6)
    wide = Vector(G2).lerp(P, .5) + l_g * 5.2 - f_g * 2.5
    cut.camera("P3 S19d kneels", F(72.5), [
        (F(72.5), (wide.x, wide.y, 1.2), (G2.x * .5 + P.x * .5, G2.y * .5 + P.y * .5, 2.0), 30),
        (F(74.0), (wide.x, wide.y, 1.2), (G2.x * .5 + P.x * .5, G2.y * .5 + P.y * .5, 1.9), 31)], dof=True, fstop=8)
    # Lia's face
    _d = Vector((math.sin(math.radians(yaw_to(H, P))), -math.cos(math.radians(yaw_to(H, P)))))
    lf = Vector(H) + _d * 1.3 + Vector((-_d.y, _d.x)) * 0.9
    cut.camera("P3 S20 Lia", F(74.0), [
        (F(74.0), (lf.x, lf.y, 1.0), (H.x, H.y, 1.05), 45),
        (F(77.0), (lf.x, lf.y, 1.0), (H.x, H.y, 1.0), 45)], dof=True, fstop=2.0)
    # she runs in and holds it up
    bl = Vector(LH) - f_g * 0.2 + l_g * 2.2
    cut.camera("P3 S21 last ingot", F(77.0), [
        (F(77.0), (bl.x, bl.y, 0.7), (G2.x, G2.y, 1.6), 26),
        (F(81.0), (bl.x, bl.y, 0.7), (LH.x * .5 + G2.x * .5, LH.y * .5 + G2.y * .5, 1.7), 26)], dof=True, fstop=5.6)
    sd = Vector(LH) + l_g * 5.0 - f_g * .2
    cut.camera("P3 S22 knocked away", F(81.0), [
        (F(81.0), (sd.x, sd.y, 3.5), (LH.x, LH.y, 1.6), 24),
        (F(85.0), (sd.x, sd.y, 3.3), (LH.x, LH.y, 1.1), 24)], dof=True, fstop=5.6)
    cut.camera("P3 S23 ingot in the grass", F(85.0), [
        (F(85.0), (land.x + .3, land.y - 1.1, .4), (land.x, land.y, .08), 50),
        (F(88.0), (land.x + .25, land.y - .9, .35), (land.x, land.y, .06), 52)], dof=True, fstop=2.0)
    # final blow: from low behind Lia, both of them, the tower above
    lb = Vector(sit_spot) + f_g * 0.2 - l_g * 2.1
    cut.camera("P3 S24 final blow", F(88.0), [
        (F(88.0), (lb.x, lb.y, 0.5), (G2.x, G2.y, 2.0), 28),
        (F(91.0), (lb.x, lb.y, 0.5), (G2.x, G2.y, 2.4), 26),
        (F(95.0), (lb.x + .3, lb.y, 0.55), (lying.x, lying.y, 1.0), 26)], dof=True, fstop=5.6)
    gw = Vector((-5.0, -6.3))
    cut.camera("P3 S25 iron and a poppy", F(95.0), [
        (F(95.0), (gw.x, gw.y, 1.3), (lying.x, lying.y, 0.4), 30),
        (F(100.0), (gw.x - l_g.x * .6, gw.y - l_g.y * .6, 1.0), (lying.x, lying.y, 0.3), 32)], dof=True, fstop=5.6)
    cw = Vector((-7.6, -3.4))
    cut.camera("P3 S26 he collects", F(100.0), [
        (F(100.0), (cw.x, cw.y, 2.6), (P.x * .4 + lying.x * .6, P.y * .4 + lying.y * .6, 1.4), 28),
        (F(103.6), (cw.x, cw.y, 2.4), (lying.x, lying.y, 0.9), 28)], dof=True, fstop=5.6)
    pc = Vector(pd) + l_g * 2.0 + f_g * 1.2
    cut.camera("P3 S27 he looks at it", F(103.6), [
        (F(103.6), (pc.x, pc.y, 1.3), (pd.x, pd.y, 1.0), 38),
        (F(107.6), (pc.x, pc.y, 1.5), (pd.x, pd.y, 1.5), 40)], dof=True, fstop=3.2)
    mid_lp = (Vector(sit_spot) + Vector(landing)) / 2
    _ax = (Vector(landing) - Vector(sit_spot)).normalized()
    side_v = Vector((-_ax.y, _ax.x))
    if (mid_lp + side_v * 2.0 - P).length < (mid_lp - side_v * 2.0 - P).length:
        side_v = -side_v                      # keep the tower out of the shot
    lc = mid_lp + side_v * 2.0
    cut.camera("P3 S28 at her feet", F(107.6), [
        (F(107.6), (lc.x, lc.y, .6), (mid_lp.x, mid_lp.y, .35), 40),
        (F(110.0), (lc.x - side_v.x * .3, lc.y - side_v.y * .3, .6), (sit_spot.x, sit_spot.y, .5), 44)],
        dof=True, fstop=4)
    return F(110.0)
