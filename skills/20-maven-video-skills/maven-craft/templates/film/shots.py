"""The Relay (template): a 9-second, three-shot hand-off on Copperbank Village's bridge.

Nori sprints across the bridge with the glowing relay signal, passes it to Brin on the far bank, and
Brin runs on toward the camera. Bram (a recoloured copy of Brin, own rig) waves from the workshop.
Planned natively for 9:16 (ref_aspect); the 16:9 build reframes each shot (see `reframe=`).
"""
import cw
from cw import motion as M, poses as P, props, fx


def build(film):
    F = film.F
    v = film.set("village", light="kit", extend=True)

    # ---------- cast and marks (village bridge deck runs x -3.6..3.2 at y -1.86)
    nori = film.cast("Nori")
    brin = film.cast("Brin")
    bram = film.cast("Bram", at=(6.0, 1.55), yaw=0)
    Y = -1.95
    HANDOFF = (0.75, Y)            # where Nori stops: 1.5 units from Brin, so two bodies never overlap
    BRIN_WAIT = (2.25, Y)

    # ---------- the signal: one copy per hand, swapped on the hand-off frame
    sig_n = props.attach(nori, "signal", "relay_signal", "Arm.R", loc=(0, .05, -.05), rot=(180, 0, 0), size=.42)
    sig_b = props.attach(brin, "signal", "relay_signal", "Arm.R", loc=(0, .05, -.05), rot=(180, 0, 0), size=.42,
                         visible=False)
    glow_n = fx.glow_light(film.fx, "Signal glow (Nori)", sig_n, energy=30)
    glow_b = fx.glow_light(film.fx, "Signal glow (Brin)", sig_b, energy=0)

    # ---------- timing (seconds -> frames)
    f_run0, f_arrive = F(0.0), F(3.1)
    f_offer, f_pass = F(3.3), F(4.0)
    f_turn0, f_turn1 = F(4.3), F(4.8)
    f_go, END = F(4.8), F(9.0)

    # ---------- Nori: sprint over the bridge, slow into the hand-off, offer, catch breath
    M.walk(nori.rig, f_run0, f_arrive, [(-7.2, Y), HANDOFF], gait="run", ground="auto", ease=(False, True),
           carry=P.CARRY, head=(-4, 0, 0))
    face_b = M.yaw_to(HANDOFF, BRIN_WAIT)
    M.key_place(nori.rig, f_offer, (*HANDOFF, M.ground_z(*HANDOFF)), yaw=face_b)
    M.key_pose(nori.rig, f_offer, {**P.REST, "Arm.R": (-60, 0, -8)})
    M.key_pose(nori.rig, f_pass, {**P.REST, "Arm.R": (-88, 0, -4), "Torso": (8, 0, 0)})
    M.key_pose(nori.rig, f_pass + 8, {**P.REST, "Arm.R": (-30, 0, -10)})
    M.idle(nori.rig, f_pass + 8, END, {**P.REST, **P.SLUMP, "Head": (6, 0, 0)}, period=40, amp=3)

    # ---------- Brin: waits, reaches, takes it, turns, runs toward camera
    zb = M.ground_z(*BRIN_WAIT)
    M.key_place(brin.rig, 1, (*BRIN_WAIT, zb), yaw=-90)
    M.idle(brin.rig, 1, f_offer, {**P.REST, "Head": (0, -10, 0)})
    M.key_pose(brin.rig, f_pass - 6, {**P.REST, **P.REACH, "Head": (6, 0, 0)})
    M.key_pose(brin.rig, f_pass + 4, {**P.REST, **P.HOLD})
    M.key_place(brin.rig, f_turn0, (*BRIN_WAIT, zb), yaw=-90)
    M.key_place(brin.rig, f_turn1, (*BRIN_WAIT, zb), yaw=90)
    M.walk(brin.rig, f_go, END, [BRIN_WAIT, (4.2, Y - .2), (6.4, Y - .45)], gait="run", ground="auto",
           ease=(True, False), carry=P.CARRY)

    # ---------- the hand-off: swap copies + glow, with a sound cue and a sparkle on the frame
    props.handoff(sig_n, sig_b, f_pass, cue_kind="clink", cue_id="signal:handoff", weight=.9)
    for L, a, b in ((glow_n, 30, 0), (glow_b, 0, 30)):
        L.data.energy = a
        L.data.keyframe_insert("energy", frame=f_pass - 1)
        L.data.energy = b
        L.data.keyframe_insert("energy", frame=f_pass)
    film.cue(f_pass + 1, "shimmer", "signal:glow", .7)
    fx.sparkle_burst(film.fx, "handoff", props.hand_point(brin, "R", f_pass), f_pass, count=12, spread=.35)

    # ---------- Bram waves from the workshop door
    M.key_pose(bram.rig, 1, P.REST)
    M.wave(bram.rig, F(1.0), n=3, side="R")
    M.key_pose(bram.rig, F(3.0), P.REST)

    # ---------- shots
    cut = film.cut
    # S1: truck beside the runner, handheld, lens creeping in (The Relay's bridge pursuit)
    #     cut.follow keys the camera off the rig's real position, so the runner never drifts out of frame
    cut.follow("S1 bridge pursuit", 1, F(3.0), nori.rig, (0.5, -3.3), 1.35, 32, look_h=1.0, handheld=.03,
               reframe={"landscape": {"dpos": (0, -.4, .1)}})
    # S2: two-shot on the far bank, slow push, shallow focus on the signal
    cut.camera("S2 hand-off", F(3.0), [
        (F(3.0), (1.5, -5.6, 1.25), (1.5, -1.95, 1.1), 34),
        (F(4.8), (1.5, -5.2, 1.2), (1.5, -1.95, 1.1), 36)], dof=sig_b, fstop=5.6,
        reframe={"landscape": {"lens_k": .85}})
    # S3: ride ahead of Brin, low, as he runs at the lens (cut.follow tracks the rig)
    cut.follow("S3 run on", F(4.8), END, brin.rig, (2.1, -2.0), .9, 30, look_h=1.0, handheld=.02,
               reframe={"landscape": {"lens_k": .9}})
    film.cue(F(4.8), "whoosh", "cut:run-on", .5)
    return END
