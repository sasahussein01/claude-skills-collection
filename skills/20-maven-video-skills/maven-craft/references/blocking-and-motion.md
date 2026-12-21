# Character movement and blocking

`from cw import motion as M, poses as P`. All angles in degrees. Rig conventions are in `engine/cw/motion.py`'s
docstring (Head X- = look up; Arm X- = forward/up, -90 straight out, -180 straight up; Root lift via `key_lift`).

## Plan the blocking first
1. Put named marks in shots.py as constants (`G = (-5.0, -2.3)`, `HANDOFF = (0.75, Y)`) and derive the rest from
   them with `M.facing(yaw)` (forward/left vectors): `L1 = FIST + fwd * .45`. Change one mark, everything follows.
2. Put all timings at the top as `F(seconds)` names (`f_swap = F(15.0)`): beats read like a script and retiming
   is one edit. Chain dependent beats (`f_pass + 8`).
3. Keep 1.4–1.5 units between two bodies facing each other (template hand-off); closer and heads overlap.
4. Stage on lines the camera can see: crossings left→right across the frame, arrivals toward the lens.

## Travel
`M.walk(rig, f0, f1, path, gait="walk"|"run"|"stomp"|"trudge"|"sneak"|"march", ground="auto", ease=(in, out),
carry={...}, head=(...), look=(x, y), face=yaw, stride_scale=.62, phase0=...)`
- Keys position, yaw (from the path), gait pose and body bob every frame; arms swing unless `carry` holds them.
- `ground="auto"` ray-casts the set (bridges, stairs, slopes) and smooths over 7 samples; footstep cues get the
  surface under the foot (grass/wood/stone/snow/water) for the sound pass.
- `ease=(False, True)`: arrive and slow down (run up to a mark); `(True, False)`: start from a stop and run out of shot.
- Short characters: `stride_scale=.6` (Lia). Big ones: the rig's scale is applied to the stride automatically.
- `look=(x, y)`: eyes locked on something while walking past (the player never stops staring at the golem).
- Chain segments with the returned phase: `ph = M.walk(...); M.walk(..., phase0=ph)`.
- `M.jump(rig, f0, frames, start, end, z0, z1, apex)` arcs with crouch and landing squash.
- `M.turn(rig, f0, f1, yaw0, yaw1)`: head leads, body follows (the golem noticing Lia: head first, then body).

## Acting beats that read in blocks (no faces to animate)
- **Head first**: every reaction starts with the head 4–6 frames before the body.
- **Hold**: after a pose lands, hold 8–20 frames (`M.hold` or key the same pose again). Constant motion reads as noise.
- **Breathing** under every still character: `M.idle(rig, f0, f1, pose, period=72, amp=1.2)` (bigger amp, shorter
  period = out of breath: template Nori after the run: period 40, amp 3).
- **Lift tells weight**: hops +0.2, sitting -0.30, knocked down -0.34, kneeling golem -0.28 (`key_lift`).
- **Recoil** on hits: `P.hit_reaction(rig, f, base, heavy)` (+ `fx.key_flash(f)` + a clang cue).
- **Falls** accelerate: rotate the rig object (pitch -88) and `M.ease(rig, f, "EASE_IN", "QUAD")` on the key that starts it;
  add a 4-frame bounce (-88 → -82 → -88) and a dust ring on the landing frame.
- **Waves / points** for background life: `M.wave(rig, F(1), n=3)`; Brin waving at the stranger who ignores him.
- Characters off screen still matter: a villager in the background doing one small thing makes a set feel lived in.

## Pose library (`poses.py`)
REST/STAND, LOOK_UP/LOOK_DOWN/NOTICE/PEEK/HIDE, OFFER/REACH/HOLD/CARRY/SMELL/HOLD_UP/POCKET/PRESS_UP/
WAIT_HAND_OUT/OVERHEAD/PLACE_LOW/BEND_PICKUP/TOSS_WIND/TOSS/REACH_LID/LIFT_LID/POINT, HAPPY/HORROR/FLINCH/SLUMP,
SIT/FALLEN/CROUCH/LAND, STRIKE_STAND/RAISE/SLASH, LEAN_DOWN/FLICK, GOLEM_GUARD/REACH_UP/SWING/SAG/KNEEL, LIMP.
Merge: `{**P.REST, **P.OFFER, "Head": (20, 0, 0)}`. Other hand: `M.mirror(P.REACH)`.
Sequences: `P.strike(rig, frame)` (stand → raise f-2 → slash f → hold → recover).

## Things that bite
- A rig keyed later stands at its first key from frame 1 → `film.offstage(t, frame)` or key it at frame 1.
- Two keys far apart interpolate: a character keyed at frame 1 off stage and at frame 200 on stage *slides* across;
  key the hold position just before the move (`key_place(rig, f_go - 1, start)`).
- Yaw wraps: walk() fixes continuity; when you key yaw by hand across ±180, check the turn direction.
- After moving marks, re-render stills: cameras that were aimed at the old marks don't follow unless built from them.
