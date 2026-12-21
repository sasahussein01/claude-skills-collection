# Camera movement and framing

`film.cut.camera(name, start_frame, keys, lens=35, dof=None, fstop=2.8, shake=0, handheld=0, reframe=None, fit=None, set=None)`
keys: `[(frame, (x, y, z) position, (x, y, z) look-at, lens_mm?), ...]`. One camera per shot; the marker at
`start_frame` is the cut. A shot runs until the next shot starts. The camera aims with a Track-To at an empty,
so moving the target pans/tilts and moving the camera trucks/dollies/cranes.

## Shot vocabulary that worked (heights in world units; a kit human is ~1.8 tall, eyes ~1.6)

| shot | how | used in |
|---|---|---|
| establishing | high (z 6–7), far, 30 mm, easing down and in over 4–5 s | Poppy S1 |
| truck / run-alongside | camera beside the runner at y-3 to y-3.5, z 1.3–1.5, `cut.follow` so it never lags; handheld .02–.04; lens creep +2 mm | Relay 01, template S1 |
| lead (run at the lens) | `cut.follow` ahead of the runner, low (z .6–.9), 30 mm | Relay 02, template S3 |
| low hero | z .35–.7 looking up, 22–28 mm: makes a figure or a tower big | Poppy S15, S21, S33 |
| over-the-shoulder | behind the small character's shoulder looking up at the big one, 26–28 mm, f5.6 | Poppy S3 |
| side two-shot at hand height | for hand-offs: both hands in frame, 36–42 mm, f2.4–4, slow push | Poppy S4, template S2 |
| close / reaction | 40–45 mm, f2, front three-quarter at eye height | Poppy S5, S20 |
| insert | 50–66 mm, f2–2.8, on the prop or the wound (aim with `props.bone_point`) | Poppy S6, S23 |
| high side | z 3.5, 24 mm: action that needs geography (a knock-away and where it lands) | Poppy S22 |
| crane reveal | static, then up and back to a high wide as the payoff lights up | Relay 04 |
| montage | 1.5–2 s shots, each from a new side and height (chest close / low behind / above / wide) | Poppy S19a–d |
| POV | from the eyes of a character — keep it OUT of the helmet; offset forward/side 0.3–0.75 | Poppy S13 |

## Moves
- Every shot moves a little (push 0.2–0.5 units or lens +2–4 mm over the shot). Static shots read as dead.
- Lens creep (Relay 32.5→34) is the cheapest "alive" move in vertical frames.
- `handheld=` noise on camera AND target (The Relay keyed per-frame jitter); `shake=` for impacts only.
- Big moments slow down: the final blow used a slow raise over 2.4 s before the strike.
- Reaction > action: after each big event, cut to the face that cares (Lia's horror before the ingot run).

## Framing rules from the stills reviews
- Read a contact sheet of **3 stills per shot** (start+6, middle, end-4) for **every** ratio before rendering.
- Keep cameras out of paths: a body crossing within ~0.5 of the lens is a blur. Cut before it.
- Check what is between camera and subject at the END of moves (pillars, trees, fences, terrain blocks).
- Clearance: the engine lifts any key to ≥0.3 above the ground under it (`clearance=` per shot).
- DOF: f2–2.8 for close/insert, f4–5.6 for mediums, f8 for wides. `dof=True` focuses the look-at target;
  `dof=<object>` focuses a prop (template S2 focuses the signal).
- Choose the camera side that keeps distractions out (Poppy S28 flipped sides to keep the tower out).
- Light from behind the subject (sun low behind, rim on edges) reads best in the voxel style.

## Per-ratio reframing
See `aspect-ratios.md`. Short version: plan lenses for `ref_aspect`, let `lens_for` convert, then override per shot:
```python
cut.camera("S2", F(3), keys, lens=38, reframe={
    "landscape": {"lens_k": .85},                # 16:9, 21:9 ... a bit wider
    "9:16": {"dtarget": (0, 0, .15)},            # exact ratio wins over its class
    "1:1": {"keys": [(F(3), (1, -5, 1.3), (1, -2, 1.1), 34)]},   # a different move entirely
    "4:5": {"skip": True}})                      # drop this shot in 4:5 (the previous one runs on)
```
