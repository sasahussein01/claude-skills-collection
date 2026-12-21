---
name: maven-craft
description: Make Maven's Copperwild films — original Minecraft-inspired voxel stories rendered in Blender from the Copperwild kit (15 heroes, 5 villains, 5 monsters, the Last Poppy cast, 5 locations), as narrated videos or silent films with music, ambience, SFX and optional captions, delivered as 9:16 Reels, 16:9 or any other ratio with per-shot reframing. Use whenever the user says Maven Craft, Copperwild, the Minecraft kit / Minecraft-style or block/voxel film, The Relay, The Last Poppy, "do it like the poppy film", a blocky story short in Blender, or wants to add, duplicate or edit Copperwild characters, rigs, costumes, props, locations or animations — even if they only paste a story.
---

# maven-craft (Maven Craft)

A deterministic Blender film pipeline built from two finished productions: **The Relay** (10 s, 9:16, the kit's
demo) and **The Last Poppy** (2:30, 16:9, silent with music, SFX and captions). Scripts are the source of truth;
every build writes an editable `.blend` per delivery ratio. Everything is original: the kit's own block style,
no game assets, names or textures. Don't recreate a real game's characters (no "iron golem", "Steve", creepers by
name or look); The Last Poppy's golem and diamond-armour player are original designs in the kit style.

`<skill>` = this folder. Python for tools: any Python 3.10+ with Pillow (`py -3.12` on Windows, `python3` on Mac/Linux).
Blender 5.2: found automatically, or set `BLENDER`. Frames are big: render to a disk with free space
(`--render-dir <disk>/renders/<slug>` or `COPPERWILD_RENDER=<disk>/renders`).

## Files

| path | what |
|---|---|
| `kit/` | the original Copperwild kit: 3 `.blend` editions (Voxel Story Kit, Expanded Kit, Monster Villains), builder scripts, READMEs, gallery JPGs. The preview PNGs and The Relay video are left out to keep the skill small |
| `engine/cw/` | the film engine (Blender Python): `film`, `cast`, `extras`, `motion`, `poses`, `props`, `fx`, `sets`, `camera`, `aspect` |
| `engine/build.py` | Blender entry point (builds a project, saves the blend, renders stills / lineups) |
| `tools/copperwild.py` | the CLI: new, build, stills, render, captions, assemble, lineup, vo, sheet, loudness |
| `tools/verify_skill.py` | checks the package against the sources and runs a smoke build |
| `templates/film/` | starter project: a 3-shot Relay-style hand-off (film.json, cast.json, shots.py, captions.json) |
| `reference/the-relay/` | editable `Copperwild - The Relay.blend` (sound relinked next to it) and its sound |
| `reference/the-last-poppy/` | the film's full source (shots_p1..p4, kit/anim/props/world, captions, assemble, render), sound design, cue list, credits |
| `references/*.md` | the production notes, by craft (read the one you need) |

Read before you start: `references/production-notes.md` (both films, what worked and what broke). Then by task:
camera/framing → `camera-and-framing.md`; blocking/walks/poses → `blocking-and-motion.md`; characters, rigs,
costumes → `characters-and-rigs.md`; props → `props-and-interaction.md`; sets/lighting → `sets-and-lighting.md`;
editing/captions → `cuts-and-captions.md`; sound → `sound.md`; ratios → `aspect-ratios.md`.

## Workflow

```
py -3.12 <skill>/tools/copperwild.py new <projects>/<slug> --title "..." --aspects 9:16,16:9 --ref 9:16 --mode silent --render-dir <disk>/renders/<slug>
#  write the story beats -> cast.json -> shots.py (one function build(film) returning the last frame) -> captions.json
py -3.12 <skill>/tools/copperwild.py stills   <projects>/<slug> --aspect all     # 3 stills per shot + contact sheet per ratio
#  LOOK at every sheet; fix blocked cameras, heads crossing the lens, props in the wrong hand; repeat
py -3.12 <skill>/tools/copperwild.py render   <projects>/<slug> --aspect 9:16 --preview   # 50 %, 8 spp motion check
py -3.12 <skill>/tools/copperwild.py assemble <projects>/<slug> --aspect 9:16 --preview
py -3.12 <skill>/tools/copperwild.py render   <projects>/<slug> --aspect 9:16            # final frames (resumable)
#  sound: out/cues.json -> real-sound (silent) or real-sfx (narrated)  -> audio/soundtrack.wav
py -3.12 <skill>/tools/copperwild.py assemble <projects>/<slug> --aspect 9:16 [--part N] [--lufs -14]
```

Long films: work **part by part** (The Last Poppy: 4 parts of 30–60 s; `film.json "parts": [[1,720],...]`,
`assemble --part N`). Send each part as it finishes; keep rendering the rest in the background (`render` is
chunked, resumable and has a per-chunk timeout, so a stalled Blender never blocks the film).

### Narrated films (`"mode": "narrated"`)
1. Script in `script.txt`, one VO line per line (English scripts for sports-style, Arabic for animal content,
   per Maven's rules; no whisper tags). Voice: the user's recording, ElevenLabs (Wyman) or local Kokoro (English).
2. `audio/vo.wav` → `copperwild.py vo <project> --lang ar|en` → `out/vo_lines.json` (whisper.cpp word timings
   aligned to the lines; set `WHISPER_CLI`/`WHISPER_MODEL`, or pass `--words`).
3. In shots.py time every beat to the voice: `t0, t1 = film.line(3)`; cut on line starts, hold reactions past line ends.
4. Sound: real-sfx with the voice kept (`--voice-safe`), **no background music** unless asked (the user adds it in
   the app). Deliver at **-14 LUFS / -1.5 dBTP** (`assemble --lufs -14`). Captions optional (script captions only).

### Silent films (`"mode": "silent"`) — music, ambience, SFX, optional captions
1. Tell the story with staging and faces: one clear action per shot, reaction shots, inserts on the key prop.
2. Every action that should sound calls `film.cue(frame, kind, id, weight, variant)`; walks cue every footstep with
   the surface under the foot. `build` writes `out/cues.json` in real-sound's format.
3. Run the **real-sound** skill on it: one licensed track edited at bar lines with the loud entry on the story's turn,
   real foley on the cue frames, ambience beds per location, a dry section where the music should drop out.
   Don't also run real-sfx. Check with earshot (`timeline`, `critique`) and say what was measured vs. needs a listen.
4. Captions: a title card, 3–5 short lines at story turns, an end card (`captions.json`; see cuts-and-captions.md).

## Rules that came from the two films (details in the references)
- **Look before you render**: stills of every shot in every delivered ratio, read the sheet, fix, re-render. About a
  dozen of The Last Poppy's 39 cameras were blocked by pillars, trees or a helmet on the first pass.
- Plan lenses for one `ref_aspect`; other ratios convert automatically and each shot can override (`reframe=`).
- Keep the camera ≥0.3 above the ground under it (automatic) and out of characters' paths: a head crossing the lens
  became a brown blur in Poppy's Part 1. Cut away before someone walks into the lens.
- Hide/show with `motion.hide` (constant scale keys), never keyed `hide_render` (it stalled Cycles renders).
- A character keyed later stands at its first key from frame 1: `film.offstage(t, frame)` or key it early.
- Prop hand-offs are a visibility swap on the frame the hands meet, plus a cue on that frame.
- Render: Cycles 32 spp + GPU OIDN ≈ 1.3 s/frame at 1080p on the 4070 Ti SUPER; EEVEE (`"engine": "eevee"`,
  motion blur 0.28) for The Relay's look and drafts.
- Mux AAC 256k with `+bitexact` (clean Premiere tags); captions via libass (system fonts; Arabic = Arial Bold).
- Commercial use: report every sound's licence (Mixkit = free, no credit) — see sound.md.

## Extending
- Characters: `cast.json` — roster as-is, `{"from": "Vale", "recolor": {...}, "pieces": [...], "scale": .9}`,
  `{"from": "custom", ...}`, `{"from": "extra:golem"}`, or `{"from": "python:mod.fn"}`; check with
  `copperwild.py lineup <project> --names A,B,C`. All 28 roster names: `lineup --names all`.
- Props: `props.LIBRARY` builders, `props.from_voxels([...])`, or a function `fn(blocks, size)`.
- Locations: `film.set("village"|"cavern"|"ridge"|"frostbell"|"archive", light=..., extend=...)` or
  `film.set("vault", builder="my_sets.vault")`; several sets per film, each its own scene.
- Animations: `motion.walk/jump/turn/idle/wave/cycle`, the pose library `poses`, `poses.strike/hit_reaction`.
- Editing the kit itself: work on a copy; the builder scripts save the `.blend` next to themselves.

Check the package any time: `py -3.12 <skill>/tools/verify_skill.py [--smoke]`.
