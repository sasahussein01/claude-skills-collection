# Production notes: The Relay and The Last Poppy

Sources: `reference/the-relay/Copperwild - The Relay.blend` (read with Blender) and
`reference/the-last-poppy/` (the film's own code, cue list and sound design), plus the session that made
The Last Poppy (2026-11-30). Frame numbers are 1-based at 24 fps; `F(s) = round(s*24)+1`.

## The Relay (kit demo, 10 s, 1080×1920, EEVEE)

A glowing soft-gold "relay signal" is carried across three locations by five founders. Built as one
scene per location plus a `00 Relay Edit` scene that cuts them together with scene strips, a sound strip and
two text strips. Open the reference .blend and press play on `00 Relay Edit` to see the whole cut.

| shot | frames | set | blocking | camera |
|---|---|---|---|---|
| 01 Bridge pursuit | 1–66 | Copperbank Village | Nori and Brin run east (yaw 90) over the bridge side by side, Nori 1.4 behind; the signal flies from Nori's hand to Brin's around f25–33 | trucks along +x at y≈-5.1, z 1.35→1.73, 4.1 units/s, slightly behind the runners (looks a little back), 32.5→34 mm lens creep |
| 02 Crystal boardwalk | 67–128 | Glassroot Cavern | Iona and Pip run toward the lens down the boardwalk (yaw ~0), the signal passes between them, rises to 2.5 at f99 | dollies back ahead of them (y -0.01→-7.3), z 1.66→2.2, lens 33→35→32 |
| 03 Lava crossing | 129–192 | Cinderwatch Ridge | Kade alone runs the stone crossing (yaw 90), signal flying through the near foreground first | low truck (z 1.19→1.67) at y≈-5.2, 32 mm, foreground rubble whipping past |
| 04 Beacon ignition | 193–240 | Cinderwatch Ridge | Kade turns (yaw 180) and climbs the tower stairs; the signal rises to the beacon at z 8.2 and shrinks into it (scale .15→.03 at f225–233) | starts static, then cranes up and back (z 2.0→7.5) to a high wide of the lit tower; beacon lens emission keyed 0.32→**14 at f224**→7.5→6.7 |

- Handheld: every camera is keyed **every frame** with small position jitter (z wanders ±0.03) and slow
  quaternion drift: a documentary, run-alongside feel. The engine's `handheld=0.02–0.04` reproduces it with noise.
- The signal carries a warm point light (`Signal cast light`, 31–63 W, colour 1.0/0.57/0.21) whose energy flickers
  between 31 and 63 and jumps to 174 at the ignition: the prop lights the hands and faces around it.
- 17 emissive "voxel sparks" per location trail the signal (location/rotation/scale keys).
- Lights are the kit's own per location: late-morning sun + river bounce + bridge warm fill (village); skylight,
  violet ceiling bounce, pool fill and boardwalk rim (cavern); late sun from the ridge, copper edge, ash sky fill,
  ridge silhouette (ridge).
- EEVEE, 12 samples per scene, motion blur shutter 0.28; AgX Medium High Contrast.
- End title: two text strips at f216–240, alpha keyed 0→1 over f216–224: subtitle "T H E   R E L A Y"
  (31 px, orange 1/.66/.33) above "COPPERWILD" (105 px, cream 1/.895/.73), lower centre (y .18–.22).
- Sound: one premixed WAV ("Original score and sound design", -15 LUFS, LRA 0.9). It was generated for the demo,
  not sourced: for new films use real recordings (real-sound / real-sfx), per Maven's rules.

## The Last Poppy (2:30, 1920×1080, Cycles, silent, 4 parts)

Story (user's): a villager child's only friend is an iron guardian who gives her a poppy every evening; a
stranger in crystal armour sees only iron, builds a pillar out of reach, strikes until the guardian falls,
knocks away the girl's last ingot, takes the iron, tosses the poppy aside, drops the iron in a chest already
full. She stacks dirt blocks into her friend's shape, sets a pumpkin on top, holds out her hand. Night. It doesn't move.

Cast built from the kit: Lia (`extra:lia`), the golem (`extra:golem`, custom long-armed rig), the player
(`extra:player`), villagers Brin, Nori, Fenn, Cora, Tavi. Village extended into a valley (`extend=True`), sunset
look with a square voxel sun, a stone vault at x=200 in the same scene, day→night by keyed sky.

Lenses below are as written; the landscape film multiplied all by `LENS_K = 0.8`.

| shot | start s | what | camera |
|---|---|---|---|
| P1 S1 establishing | 0.0 | sunset over the village, Lia hidden until 5 s | high wide (11,-17,6.5) easing down/in to (7.5,-12.5,3.8), 30 mm |
| S2 Lia runs | 5.0 | Lia runs to the golem (`walk` run, stride .62) | low (z .9) pan following her, 34→30 mm, DOF f4 |
| S3 golem offers | 9.0 | golem turns head-first then body, lowers the poppy (OFFER) | low over Lia's shoulder looking up at him, 26→28, f5.6 |
| S4 hand-off | 13.0 | poppy changes hands at 15.0 s (swap) | side two-shot at hand height, 40→42, f2.4 |
| S5 Lia smiles | 17.0 | smells it (SMELL), two hops (lift .2) | front close, 40→42, f2.0 |
| S6 the crack | 20.5 | insert on the crack in his arm (aimed with `bone_point`) | tele 62→66, f2.8 — cut to 1.7 s after a head crossed the lens |
| S7 healing | 22.2 | ingot from pocket, PRESS_UP, crack hides at 26.4, sparkle | medium, 36→38, f4 |
| S8 two-shot sunset | 27.5 | she sits beside him (SIT, lift -.30) | low (z .7) wide, f8 |
| P2 S9 stranger | 30.0 | the player walks over the rise into a close frame | ground level (z .45), 40→30 |
| S10 walk past | 34.0 | he passes the houses | `follow` side track, 30 |
| S11 ignored | 38.0 | Brin waves (`wave`), he walks by | static-ish, 30 |
| S12 his eyes | 41.0 | eyes locked on the golem (`walk(look=...)`) | close `follow`, dolly back across the bridge, 45, f2 |
| S13 he sees iron | 44.0 | his view of the golem | over-shoulder push, 30→36 |
| S14 first block | 47.0 | places cobble blocks (`props.block`, putblock cues) | 30 |
| S15 the tower | 50.0 | the pillar grows, he climbs | low beside the golem looking up the tower, 22 mm, f8 |
| S16 out of reach | 55.0 | the golem reaches (GOLEM_REACH_UP), can't; Lia peeks (PEEK) | wide from the west, 28 |
| P3 S17 first strike | 60.0 | strike 1 + red flash + crack (head) | behind/side at z 2.6, 30→32 |
| S18 can't reach | 63.5 | golem swings at the pillar twice, dust rings | wide side, 24 |
| S19a–d montage | 67–74 | strikes 3–7, cracks spread, sag → kneel | chest close 32 / low behind 24 / above 28 / wide 30 — 1.5–2 s each |
| S20 Lia | 74.0 | HORROR, grabs her last ingot | close on her face, 45, f2 |
| S21 last ingot | 77.0 | runs out, HOLD_UP toward him; he lifts his head to her | low wide (z .7), 26 |
| S22 knocked away | 81.0 | player LEAN_DOWN → FLICK; ingot tossed (`toss`), she falls (FALLEN) | high side (z 3.5), 24 |
| S23 ingot in the grass | 85.0 | insert of the ingot landing | macro 50→52, f2.0, z .4 |
| S24 final blow | 88.0 | slow raise, the final strike at 91.2 s, eyes fade, he topples (pitch -88, EASE_IN) | low behind Lia, both + tower, follows the fall |
| S25 iron and a poppy | 95.0 | poof (`smoke_puff`), body gone, iron + one poppy left | 30→32 |
| S26 he collects | 100.0 | he picks up the iron (BEND_PICKUP, pickup cues) | 28 |
| S27 he looks at it | 103.6 | looks at the poppy, tosses it (TOSS_WIND → TOSS) | 38→40, f3.2 |
| S28 at her feet | 107.6 | the poppy lands by her (camera side chosen to keep the tower out) | low 40→44, f4 |
| P4 S29 the vault | 110.0 | torchlit vault, rows of chests | high wide 24→26, f8 |
| S30 the chest | 114.0 | opens the chest (`hinge`), already overflowing | 30→34, f4 |
| S31 one more | 118.0 | drops the iron, shuts it | 28 |
| S32 she builds | 121.0 | stacks dirt blocks into his shape (OVERHEAD → place) | 30→32 |
| S33 a pumpkin head | 127.0 | sets the pumpkin on top | low looking up, 26→28 |
| S34 her hand out | 131.0 | WAIT_HAND_OUT | 32→34, f4 |
| S35 night falls | 136.0 | sky to night 136→143 s, fireflies | wide 28→31, f8 |
| S36 still waiting | 143.0 | profile under the stars, camera-side hand out, end card | low 36→38, f4, to 150 s |

Captions (5 + title): "THE LAST POPPY" 1.2–4.6 · "Every evening, a poppy." 10.6–14.2 · "He only saw iron."
41.6–45.0 · "He already had plenty." 115.0–118.4 · "She is still waiting." 144.2–148.0 · end title 148.4–150.
Cream Georgia Italic lines at the bottom, tracked Bahnschrift titles with a small poppy-red square under them.

Sound: Mixkit "Silent Descent" (solo piano, 140 BPM) cut at bar lines into three segments: 0:00–1:29 (bar 40,
the loud entry, lands on the **first strike at 61.3 s**), 1:29–1:48 (the fall), and the quiet outro from 2:01;
**no music in the vault** (1:50–2:01, dry torch crackle + low hum). Music bus dips 4 dB under the strike montage.
125 cue events from the picture; 40 real Mixkit recordings (CREDITS.md). Ambience by zone: river birds thinning
when the stranger arrives and gone at the first strike, breeze, vault hum + torches, crickets + owl at night.
Master -14.0 LUFS, -2.3 dBTP. Part 1 alone measured -21.8 LUFS: parts of a film mastered as a whole are quiet on
their own — say so when sending a part.

## What broke, and the fix (apply these by default)

| problem | fix |
|---|---|
| Golem invisible in every still after switching hide to scale keys | first switch after frame 1 also keys "visible" at frame 1 (built into `motion.hide`) |
| Render stalled at frame 565 (keyed `hide_render`) | constant **scale** keys for visibility; chunked renders with a timeout (`render`) |
| Lia's head crossed right in front of the crack-shot camera: a brown blur at 0:22 | moved the camera, made the insert 1.7 s and cut before she walks through; check stills near both ends of a shot |
| ~12 of 39 cameras blocked (pillar, a tree, the inside of the player's helmet for a POV) | three reframe rounds from contact sheets; never trust coordinates without a still |
| Camera under the ground on slopes | automatic clearance 0.3 above the ray-cast ground |
| Player walked *through* the bridge deck | `walk(ground="auto")` ray-casts the deck; smooth over 7 samples |
| White glitchy sun disc | a square emissive voxel sun, invisible to diffuse and shadow |
| Vault too dark | five torches at 420 W + a warmer fill |
| 1080×1920 → 1920×1080 change mid-production | plan for every delivery ratio up front (`aspects`, `reframe`) |
| 7 s/frame | 32 spp + GPU OIDN (1.36 s) or OptiX (1.3 s) denoise; 50 %/8 spp previews; stills at 24 spp |
| ffmpeg on this PC has no glob input; drawtext font paths break | Python (Pillow) contact sheets; libass for captions |
| A part played -22 LUFS alone | expected for a whole-film master; note it when sending parts |
