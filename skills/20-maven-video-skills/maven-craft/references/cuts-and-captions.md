# Cuts, pacing, captions, delivery

## Cutting
- A cut = a camera marker. Shots in shots.py can be written in any order; `film.finish` sorts them.
- Shot lengths that worked: establishing 4–5 s, story beats 3–5 s, inserts 1.5–3 s, montage 1.5–2 s, endings 7–9 s.
  The Relay cut every ~2.7 s (10 s, 4 shots); The Last Poppy averaged 3.8 s (39 shots in 150 s).
- Cut **on action** (a hand reaching, a turn starting) or **on a look** (eyes go to X → cut to X).
- Each part of a long film ends on a turn (Part 1: healed and content; Part 2: out of reach; Part 3: the poppy at
  her feet; Part 4: the hand still out).
- Inserts carry the story props: the crack, the ingot in the grass, the poppy at her feet.
- Cross-location cuts (The Relay): match direction of travel across the cut (left→right stays left→right) and
  hand the prop over the cut (the signal leaves one shot and is already moving in the next).
- Slow down for the climax (2.4 s raise before the final blow) and hold the last image 6–9 s.
- `reframe={"<ratio>": {"skip": True}}` drops a shot from one ratio (the previous shot runs on).
- In Blender, the `00 Edit` scene of every built .blend shows the cut as scene strips with the soundtrack for scrubbing.

## Captions (`captions.json` or `film.caption(t0, t1, text, kind)`)
```json
[{"t0": 1.2, "t1": 4.6, "kind": "title", "text": "THE LAST POPPY"},
 {"t0": 10.6, "t1": 14.2, "kind": "line", "text": "Every evening, a poppy."},
 {"t0": 148.4, "t1": 150.0, "kind": "end", "text": "THE LAST POPPY"},
 {"t0": 6.6, "t1": 9.0, "kind": "title", "text": "THE RELAY", "sub": "COPPERWILD", "accent": "d8322a"}]
```
- kinds: `title` (tracked Bahnschrift Bold, optional `sub` above and an accent square below), `line` (cream Georgia
  Italic, lower third), `end`, `label` (small top-left tag). Arabic text switches to Arial Bold automatically.
- Positions per ratio: 9:16 lines at 69 % height (above the Reels UI), titles at 22 %; 16:9 lines at 86 %,
  titles at 30 %. Every caption fades 0.5 s in/out with a soft dark halo.
- Silent films: a title, 3–5 short lines at story turns (what the audience must understand, never what they can
  see), an end card. Lines ≤ 5 words. Narrated films: only script captions if asked (Maven's on-screen text rule).
- `copperwild.py captions <project>` writes `out/captions_<ratio>.ass` (edit it in Aegisub if needed); `assemble`
  burns them in, shifted per part. `--no-captions` for a clean master.

## Delivery
`copperwild.py assemble <project> --aspect 9:16 [--part N | --range a-b] [--fade-in .8] [--fade-out 1.6] [--lufs -14]`
→ `out/film/<title> [Part N] <ratio>.mp4`: H.264 high CRF 16 slow, yuv420p, AAC 256 kB/s 48 kHz, faststart,
`+bitexact`, metadata stripped; prints LUFS and true peak. For Premiere-tagged copies use Maven's premiere_tags.py
on the result (deliver under the plain title). Send parts as they finish; mention when a part is quiet because the
master is set for the whole film.
