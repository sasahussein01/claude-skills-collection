# Props and interaction

`from cw import props, fx`

## Making props
- Library: `poppy`, `ingot`, `lantern` (Kade's), `relay_signal` (The Relay's glowing core in copper ribs), `sword`,
  `map`, `seedling`. Each is `fn(blocks, size)` with the base at the origin, +Z up.
- From data: `props.from_voxels([{"at": [x,y,z], "size": [w,d,h], "color": "hex", "glow": 0}, ...])`.
- Your own: any `def chest(b, s=1): b.box(...)` using kit materials (`cw.kitlib.mat(name, hex, shade, glow, rough)`).
- Set pieces with moving parts: build the part as its own object with its origin on the hinge (Poppy's chest lid:
  hinge at the lid's back edge) and `props.hinge(obj, f0, f1, angle)`.
- Placeable blocks: `props.block(coll, name, "dirt"|"cobble"|"plank"|"pumpkin", at, f_in)` pops in with a 12 %
  overshoot over 3 frames; pair with a `putblock` cue (variant = kind).

## Holding
`props.attach(toon, name, kind, bone, loc, rot, size, visible=True)` parents a prop to a bone. Bone space:
X = side, Y = down the arm toward the hand, Z = back. Tested values:
| prop | bone | loc | rot | size |
|---|---|---|---|---|
| poppy offered by the golem | Arm.L | (0, .02, -.2) | (148, 0, 0) | .95 |
| poppy in Lia's hand | Arm.R | (0, .02, -.1) | (160, 0, 0) | .8 |
| ingot in Lia's hand | Arm.L | (0, .05, -.1) | (180, 0, 0) | .8 |
| relay signal (template) | Arm.R | (0, .05, -.05) | (180, 0, 0) | .42 |
`(180, 0, 0)` keeps a prop upright in a hanging hand; 148–160 tips it toward the camera when the arm reaches forward.

## Interaction patterns
- **Hand-off** = a visibility swap on the frame the hands meet: `props.handoff(giver_copy, taker_copy, frame, cue_kind)`.
  Key the giver's OFFER to arrive 4–6 frames before, the taker's REACH to meet it, then HOLD.
- **Pick up**: world copy hides, hand copy shows on the frame the hand reaches it (BEND_PICKUP), cue `pickup`.
- **Put down / place**: the reverse; or `props.block` for blocks.
- **Throw / knock away**: hand copy hides, a world copy appears at `props.hand_point(toon, side, frame)` and
  `props.toss(obj, f0, start, end, frames=16, height=1.0)` tumbles it along an arc with a bounce; cue the hit at f0
  and a `clink`/`thud` on the returned landing frame. Cut to an insert of where it lands.
- **Touching a body part**: aim at `props.bone_point(rig, bone, raw_point, toon.st, frame)` — the crack on the
  golem's arm, the place on a chest to put a hand.
- **Glow that lights hands**: `fx.glow_light(coll, name, prop, energy)` and key energies on the swap frame.
- **Damage states**: decals (cracks) hidden from frame 1 and shown on each hit frame; with `fx.key_flash` (red tint
  for 5 frames) and `fx.sparkle_burst` at the impact point.
- **Transformations**: `fx.smoke_puff` + hide the whole body on the same frame + show the leftovers (the golem → iron
  and a poppy); `fx.dust_ring` on landings; `fx.key_emission` for eyes going dark or a beacon igniting.

## Rules
- One prop = one visible copy at a time; build a copy per holder/state and swap.
- `motion.hide` uses scale keys, so don't also animate that object's scale (blocks pop with their own scale keys).
- Every interaction frame gets a sound cue on the same frame (see sound.md).
