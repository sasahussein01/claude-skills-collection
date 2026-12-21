"""Pose library (degrees), taken from the poses The Last Poppy actually used and checked on camera.

Merge onto a rest pose and override single bones:  key_pose(rig, f, {**P.REST, **P.OFFER, "Head": (20, 0, 0)})
Use motion.mirror(pose) for the other hand. Poses are for the 7-bone humanoid (Root, Torso, Head,
Arm.L/R, Leg.L/R); GOLEM_* poses suit big long-armed rigs. Root lift (key_lift) values are noted
where the pose needs one.
"""

REST = {"Torso": (0, 0, 0), "Head": (0, 0, 0), "Arm.L": (-8, 0, 8), "Arm.R": (-8, 0, -8),
        "Leg.L": (0, 0, 0), "Leg.R": (0, 0, 0)}
STAND = {"Torso": (0, 0, 0), "Head": (0, 0, 0), "Arm.L": (-10, 0, 7), "Arm.R": (-14, 0, -7),
         "Leg.L": (0, 0, 0), "Leg.R": (0, 0, 0)}
REST_GOLEM = {"Torso": (0, 0, 0), "Head": (0, 0, 0), "Arm.L": (-4, 0, 3), "Arm.R": (-4, 0, -3),
              "Leg.L": (0, 0, 0), "Leg.R": (0, 0, 0)}

# ---- looking
LOOK_UP = {"Head": (-28, 0, 0)}                       # child looking up at a tall friend
LOOK_DOWN = {"Head": (32, 0, 0), "Torso": (8, 0, 0)}  # a tall figure looking down at someone small
NOTICE = {"Head": (-24, -14, 0), "Arm.R": (-28, 0, -10)}            # catches something up and to the side
PEEK = {"Head": (-40, 0, -6), "Torso": (0, -16, 0), "Arm.L": (-50, 0, 20), "Arm.R": (-30, 0, -10)}  # from cover
HIDE = {"Head": (-20, 0, 0), "Torso": (0, -10, 0), "Arm.L": (-50, 0, 20), "Arm.R": (-30, 0, -10)}

# ---- giving, taking, holding (pair with props.handoff / props.attach)
OFFER = {"Head": (26, 6, 0), "Torso": (10, 0, 0), "Arm.L": (-58, 0, -4)}        # big figure lowers a gift
REACH = {"Head": (-30, 0, 0), "Arm.R": (-88, 0, -6)}                          # takes it, arm straight out
HOLD = {"Head": (-16, 0, 0), "Arm.R": (-62, 0, -12)}                          # holds it at chest height
CARRY = {"Arm.R": (-60, 0, -8)}                                               # running with it (walk carry=)
SMELL = {"Head": (10, 0, 6), "Arm.R": (-112, 0, -26), "Torso": (4, 0, 0)}     # brings it to the face
HOLD_UP = {"Head": (-38, 0, 0), "Arm.R": (-160, 0, -6), "Arm.L": (-40, 0, 14), "Torso": (-6, 0, 0)}  # lift +0.05
POCKET = {"Arm.L": (12, 0, -10), "Head": (8, 0, 0)}                          # hand into a side pocket
PRESS_UP = {"Head": (-30, -8, 0), "Arm.L": (-112, 0, -8), "Torso": (-4, 0, 0)}  # presses onto something above, lift +0.06
WAIT_HAND_OUT = {"Head": (-26, 0, 0), "Arm.L": (-76, 0, -4), "Arm.R": (-6, 0, -8)}
OVERHEAD = {"Arm.L": (-172, 0, -12), "Arm.R": (-172, 0, 12), "Head": (-20, 0, 0)}  # lifts a block over the head
PLACE_LOW = {"Head": (40, 0, 0), "Torso": (18, 0, 0), "Arm.R": (-55, 0, -5)}       # sets a block down in front
BEND_PICKUP = {"Torso": (40, 0, 0), "Head": (20, 0, 0), "Arm.L": (-70, 0, 6)}      # picks up from the ground
TOSS_WIND = {"Arm.L": (-150, 0, 30), "Torso": (-6, 0, 0)}                          # wind-up for a throw
TOSS = {"Arm.L": (-40, 0, 60), "Torso": (4, 0, 0)}                                 # release, arm out to the side
REACH_LID = {"Torso": (22, 0, 0), "Head": (30, 0, 0), "Arm.L": (-70, 0, 4), "Arm.R": (-20, 0, -6)}
LIFT_LID = {"Torso": (10, 0, 0), "Head": (30, 0, 0), "Arm.L": (-120, 0, 4), "Arm.R": (-20, 0, -6)}
WAVE_UP = {"Arm.R": (-150, 0, -6)}                                                 # motion.wave() animates it
POINT = {"Arm.R": (-92, 0, -4), "Head": (0, -10, 0)}

# ---- emotion
HAPPY = {"Head": (-14, 0, 0), "Arm.R": (-70, 0, -14), "Arm.L": (-30, 0, 30)}       # with two hops (lift 0.2)
HORROR = {"Head": (-24, 0, 0), "Arm.L": (-70, 0, 26), "Arm.R": (-74, 0, -26), "Torso": (-6, 0, 0)}
FLINCH = {"Head": (-20, 0, 0), "Arm.L": (-80, 0, 30), "Arm.R": (-80, 0, -30)}
SLUMP = {"Torso": (14, 0, 0), "Head": (24, 0, 0), "Arm.L": (-4, 0, 4), "Arm.R": (-4, 0, -4)}

# ---- ground
SIT = {"Torso": (-6, 0, 0), "Head": (-14, 0, 0), "Leg.L": (-86, 0, 4), "Leg.R": (-86, 0, -4),
       "Arm.L": (-40, 0, 14), "Arm.R": (-58, 0, -10)}                               # lift -0.30
FALLEN = {"Torso": (-14, 0, 0), "Head": (-20, 0, 0), "Leg.L": (-80, 0, 6), "Leg.R": (-72, 0, -6),
          "Arm.L": (-10, 0, 30), "Arm.R": (-60, 0, -40)}                            # knocked onto the bottom, lift -0.34
CROUCH = {"Head": (28, 0, 0), "Torso": (14, 0, 0), "Leg.L": (-20, 0, 0), "Leg.R": (-20, 0, 0)}
LAND = {"Torso": (24, 0, 0), "Head": (6, 0, 0), "Leg.L": (-40, 0, 0), "Leg.R": (-40, 0, 0)}  # landing squash

# ---- fighting (attacker)
STRIKE_STAND = {"Head": (30, 0, 0), "Torso": (8, 0, 0), "Arm.R": (-24, 0, -6)}
STRIKE_RAISE = {"Head": (26, 0, 0), "Torso": (-6, 0, 0), "Arm.R": (-178, 0, -10), "Arm.L": (-40, 0, 20)}
STRIKE_SLASH = {"Head": (40, 0, 0), "Torso": (26, 0, 0), "Arm.R": (-62, 0, 4), "Arm.L": (-20, 0, 12),
                "Leg.L": (-14, 0, 0), "Leg.R": (10, 0, 0)}
LEAN_DOWN = {"Head": (52, 0, 0), "Torso": (30, 0, 0), "Arm.R": (-40, 0, 30), "Arm.L": (-30, 0, 20),
             "Leg.L": (-24, 0, 0), "Leg.R": (-24, 0, 0)}
FLICK = {**LEAN_DOWN, "Arm.R": (-86, 0, -26)}

# ---- big creature (golem) reactions
GOLEM_GUARD = {"Head": (-30, 0, 0), "Torso": (-4, 0, 0), "Arm.L": (-60, 0, 10), "Arm.R": (-60, 0, -10)}
GOLEM_REACH_UP = {"Head": (-38, 0, 0), "Torso": (-6, 0, 0), "Arm.L": (-168, 0, 6), "Arm.R": (-168, 0, -6)}
GOLEM_SWING = {"Head": (-32, 0, 0), "Torso": (10, 0, 0), "Arm.L": (-138, 0, 4), "Arm.R": (-140, 0, -4)}
GOLEM_SAG = {"Torso": (10, 0, 0), "Head": (-14, 0, 0), "Arm.L": (-18, 0, 10), "Arm.R": (-14, 0, -12),
             "Leg.R": (-14, 0, 0), "Leg.L": (8, 0, 0)}
GOLEM_KNEEL = {"Torso": (16, 0, 0), "Head": (-10, 0, 0), "Leg.R": (-40, 0, 0), "Leg.L": (30, 0, 0),
               "Arm.L": (-18, 0, 10), "Arm.R": (-4, 0, -14)}                         # lift -0.28
LIMP = {"Torso": (0, 0, 0), "Head": (-10, 0, 0), "Arm.L": (-10, 0, 30), "Arm.R": (-6, 0, -34),
        "Leg.L": (0, 0, 0), "Leg.R": (0, 0, 0)}                                      # lying, rig pitch -88


def hit_reaction(rig, frame, base_pose, heavy=1.0, lift=0.0):
    """The golem's recoil to a blow: head snaps back, torso rocks, a small drop, back in 12 frames.
    Pair with fx.key_flash(frame) and a 'clang' cue."""
    from .motion import key_pose, key_lift
    key_pose(rig, frame - 1, base_pose)
    rec = {**base_pose, "Head": (base_pose.get("Head", (0, 0, 0))[0] + 22 * heavy, 0, 8 * heavy),
           "Torso": (base_pose.get("Torso", (0, 0, 0))[0] - 10 * heavy, 0, 4 * heavy)}
    key_pose(rig, frame + 2, rec)
    key_pose(rig, frame + 12, base_pose)
    key_lift(rig, frame - 1, lift)
    key_lift(rig, frame + 2, lift - .06 * heavy)
    key_lift(rig, frame + 12, lift)


def strike(rig, frame, base=None, wind=8, hold=3, recover=9):
    """A sword strike landing on `frame`: stand -> raise (frame-2) -> slash (frame) -> hold -> stand."""
    from .motion import key_pose
    b = {**STAND, **(base or {})}
    stand, raise_, slash = {**b, **STRIKE_STAND}, {**b, **STRIKE_RAISE}, {**b, **STRIKE_SLASH}
    key_pose(rig, frame - wind - 2, stand)
    key_pose(rig, frame - 2, raise_)
    key_pose(rig, frame, slash)
    key_pose(rig, frame + hold, slash)
    key_pose(rig, frame + hold + recover, stand)
