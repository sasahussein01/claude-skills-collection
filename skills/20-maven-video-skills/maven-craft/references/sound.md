# Sound cues and the soundtrack

The picture writes the cue list; real recordings are placed on it by the sound skills. Never synthesize sound.

## Cues from the picture
`film.cue(frame, kind, id, weight=1.0, variant=None, pan=0.0)` → `out/cues.json` (real-sound's format:
`{"fps", "total", "events": [{"f" (0-based), "kind", "id", "weight", "pan", "variant"}]}`).
- `walk()` emits a `step` on every footfall with `variant="<who>-<gait>-<surface>"` (lia-run-grass,
  player-walk-wood, golem-stomp-grass…), so rules can pick grass / wood / stone / tunnel footsteps per surface.
- The kinds The Last Poppy used (125 events): step, creak (golem turns, arm lowers, chest lid), rustle (taking a
  poppy, a pocket), clink (ingot press / knocked / lands, pile), shimmer (heal), thud (sit, fall, pillar hit, chest
  shut), swing (sword), clang (hits, the final hit), crack (each new crack), crash (the fall), poof, powerdown (eyes),
  putblock (stone / dirt / pumpkin), pickup, swish (toss).
- id = `actor:thing:n` (`golem:hit:1461`, `ingot:knocked`); weight 0.4 (soft) … 1.8 (the final blow); `dur` for
  sustained sounds. Put a cue on every interaction frame and every landing — the mixer aligns onsets to them.
- Sound starts with the action: creaks `align: start`, swings `align: peak` on the cue 2 frames before the hit.

## Silent films → real-sound
Run the `real-sound` skill with `out/cues.json`. What worked on The Last Poppy (`reference/the-last-poppy/audio/`):
- One music track (Mixkit "Silent Descent", solo piano), analysed for its bar grid (140 BPM), edited only at bar lines
  into 3 segments; **the loud entry (source bar 40) placed on the first strike**; cut for the fall; **no music in the
  vault** (dry room tone makes the greed scene cold); the quiet outro for the ending.
- Footsteps sliced from long recordings into single steps per surface, pitched up 3–4.5 st for the child, down for the
  armoured stranger; an armour jingle layer under the player's steps (-27 dB).
- Layering big hits: clang + metal body hit (-17) + whoosh before; the final blow = factory hit echo + resonating ring;
  the fall = collapsing structure + apocalyptic stomp + robot collapse.
- Ambience zones with automation: river birds (thin out as the stranger arrives, gone at the first strike), breeze,
  vault hum + torches, crickets + owl at night.
- Music bus dips 4 dB under the strike montage so the clangs read. Master -14 LUFS, ≤ -1.5 dBTP.
- `make_design.py` writes the whole design JSON in code (pools, rules matched on kind/variant/id, ambience, music) —
  copy it as the starting point for the next silent film.
- Check with earshot (`timeline`, `sheet`, `critique`) and report what was measured vs. what needs a human listen.

## Narrated films → real-sfx
Voice first (`audio/vo.wav`), then real-sfx from the same cue list with the voice kept (`--voice-safe`), no
background music unless asked. Fewer, softer effects than a silent film; footsteps only where they matter.
Deliver -14 LUFS / -1.5 dBTP (`assemble --lufs -14`; the tool aims -1.8 dBTP so AAC lands at ≈-1.7).

## Licences and credit
Commercial work: confirm each sound's licence and report credits. Mixkit (all of Poppy's 40 files): free for
commercial video, no attribution, don't redistribute raw files, keep the film off Content ID. Freesound CC0 /
Pixabay also fine; Maven allows downloading missing sounds from these without asking (report them after).
`reference/the-last-poppy/CREDITS.md` is the template for the credits file.
