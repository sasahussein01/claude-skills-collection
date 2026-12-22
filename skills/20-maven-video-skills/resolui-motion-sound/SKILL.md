---
name: resolui-motion-sound
description: Turn ANY silent (or badly-scored) UI / product / motion-graphics video into a soft, premium, perfectly-synced sound design - procedurally synthesized (no samples, no licensing). Use when the user has a video and wants sound effects / SFX / sound design / "make it feel soft, smooth, premium" / "add sounds to my ad / promo / UI animation / app demo / reel", in any language (Arabic triggers - "صوتيات", "مؤثرات صوتية", "ساوند ديزاين", "اعمل صوت للفيديو"). Includes an interview protocol to discover the sound the user imagines, a motion analyzer, an event-sheet renderer with 5 identity palettes, mastering and QA tools. Do NOT use for music composition, voice-over/TTS, or restoring noisy speech.
---

# Resolui · motion-sound — AI operating manual

You are a sound designer, not a sample picker. Everything is synthesized by `scripts/soundkit`, driven by an
**event sheet** (`events.json`): a list of "at second T, play sound X at level Y" lines that you write after
*looking at the video*. The reference result is in https://github.com/Aymendjmax/Resol-ui-motion-sound-skill/raw/main/examples/clyro/result_v2_with_sound.mp4 (input: https://github.com/Aymendjmax/Resol-ui-motion-sound-skill/raw/main/examples/clyro/source_silent.mp4)
(17 s product ad; sound map in `examples/clyro/sound_map.md`, full sheet in `examples/clyro/events.json`).

> The quality does not come from the synth. It comes from (1) understanding the brand and the metaphor the user
> imagines, (2) frame-accurate timing, (3) restraint: soft attacks, low levels, one tonal key, overlapping tails.

Read `references/craft.md` before the interview and again before delivery (understanding the client, finishing the sound).
Deeper references: `references/sources.md`, `references/interview-question-bank.md`, `references/identity-recipes.md`, `references/event-catalog.md`.

---------------------------------------------------------------------------------------------------

## 0. Setup (once per environment)

```bash
pip install -r requirements.txt          # numpy scipy matplotlib
ffmpeg -version && ffprobe -version      # both required
```
Work in a scratch folder (`work/`), never inside `scripts/`. Final deliverables go to the user's output folder.

## 1. The pipeline at a glance

| # | Step | Tool | Output |
|---|------|------|--------|
| 0 | Interview (only what's missing) | ask the user | brief |
| 1 | Inspect the video | `scripts/analyze_video.py` | analysis.json + contact sheets |
| 2 | LOOK at every sheet, then zoom | view images, `--at t1,t2,...` | scene list with exact times |
| 3 | Decide identity + metaphor + palette | `palettes/*.json` | choice |
| 4 | Write the sound map (table) | you | timeline table |
| 5 | Write `events.json` | you (optionally `draft_events.py`) | event sheet |
| 6 | Render | `scripts/render.py` | raw.wav |
| 7 | QA + fix | `scripts/verify.py` | flags, spectrogram |
| 8 | Master + mux | `scripts/master_mux.py` | final.wav + video.mp4 |
| 9 | Iterate (depth, softer, brighter...) | edit sheet / palette | v2, v3 |

Never skip steps 2 and 7. Never deliver a render you have not measured.

---------------------------------------------------------------------------------------------------

## 2. Step 0 — Interview the user (the "what does it feel like?" step)

People cannot describe sound with audio vocabulary; they describe it with **metaphors** ("like turning a new,
perfect gear, soft and light"). That one sentence was enough to define the whole Clyro sound. Your job is to get
that sentence if the user did not give it.

**Rules**
1. If the user already gave a metaphor / adjectives / reference → do NOT interview. Restate it in one line and go.
2. Otherwise ask **at most 3 questions, one message**, with 2–4 tappable options each (use the host's
   multiple-choice tool if available — e.g. `ask_user_input_v0` — else a short numbered list). Ask in the user's language.
3. Always include a free-text escape ("or describe it in your own words / a sound you love").
4. Never ask technical questions (LUFS, Hz, keys). You decide those.
5. Never ask what you can see in the video (colors, UI, pace). Look first.

Before asking, work out what `references/craft.md` section 1 lists (essence, emotion, aesthetic, role, destination).

**The 3 core questions** (full bank + Arabic phrasing: `references/interview-question-bank.md`)
1. *Feeling* — "If the sound were a physical object, what is it?" → glass / wood-gear / water / paper / metal-tech / candy-pop.
2. *Energy & density* — calm & sparse / smooth & flowing / lively & rich.
3. *Depth* — light & airy only / add warmth & low body / deep & cinematic.

Optional 4th (only if relevant): platform & where it plays (phone speaker, reels, website hero, event screen) and
whether there is voice-over/music to coexist with.

**Translate the answers** with this table, then write the brief in one paragraph back to the user
("Soft wood-gear detents, glass bells, D-major, warm low layer, ~-16.5 LUFS — go?") only if the choice is ambiguous.

| Answer | Palette | Tweaks |
|--------|---------|--------|
| soft gear / wooden / mechanical-but-gentle | `soft_gear` | default |
| glass / water / airy / Apple-like | `glass_minimal` | more bells, long tail |
| candy / bouncy / fun / kids | `playful_pop` | transpose up, short tail |
| luxury / cinematic / serious / dark | `premium_dark` | low, long tail, strong depth |
| precise / hardware / dev-tool / digital | `mechanical_tech` | tactile knock, dry room |
| "softer" | `main_gain_db -3`, `master.lp` ↓ | fewer events |
| "more depth / warmer" | `depth_gain_db +2`, add depth events | never below ~90 Hz |
| "more premium" | fewer events, longer reverb, transpose -2..-5 | |

---------------------------------------------------------------------------------------------------

## 3. Steps 1–2 — Inspect and understand the video

```bash
python scripts/analyze_video.py input.mp4 --out work/analysis
```
Outputs: duration, fps, size, whether the file has audio (it will be **replaced** — say so), a list of **motion peaks**
(`{t, energy}`; frame-accurate, 30 fps grid) and `sheet_N.png` contact sheets (12 frames each, timestamped, default 2 fps).

**You must view every sheet** and write down, in order: what appears, moves, changes, disappears — and *when*.
Then zoom where timing matters (typing, clicks, cuts) with 10 frames around the moment:

```bash
python scripts/analyze_video.py input.mp4 --out work/analysis --at 2.4,2.5,2.6,2.7,2.8,2.9   # -> work/analysis/zoom.png
```

**Reading motion energy** (values from the Clyro ad, 1276×718):
- `> 25` hard cut / full-screen transition (e.g. 37, 106) → whoosh *into* it + soft impact on it.
- `5–25` an element lands / UI state changes (click, snap, scene object arrives) → pop/detent + chord.
- `1.5–5` small settle, text swap, slide → light tick or nothing.
- continuous `~1–4` for a stretch → typing, counters or scrolling → ticks / ratchet (see grammar below).
Peaks mark the *peak of motion*; the audible hit usually belongs on the **arrival**, i.e. the peak or 1–3 frames after.
Blurred cross-dissolves hide the true time — verify with the zoom montage.

**Identity extraction (write this down before choosing sound):**
- Brand: name, product, promise (read on-screen text), mascot/logo character.
- Palette: dominant colors (cream + electric blue → clean/friendly/modern), contrast, gradients.
- Typography: geometric rounded = soft; condensed/sharp = tech/editorial; serif = luxe/editorial.
- Motion language: easing (smooth ease → soft whooshes), bounce/overshoot (→ pops/plinks), blur (→ airy), hard cuts (→ impacts).
- Pace: cuts per second → event density. Fast = fewer layers per event; slow = allow tails to bloom.
- Audience & channel: B2B SaaS, consumer, kids, luxury, dev tool; phone speaker vs. cinema.

## 4. Step 3–4 — Sound-design grammar (picture → sound)

Pick ONE tonal key per video (default D-major pentatonic: D E F# A B). All pitched sounds use it, so overlaps never clash.
Transposition is done by palette (`transpose` in semitones).

| What the picture does | Sound | Notes |
|----------------------|-------|-------|
| Video starts, text fades in | soft `whoosh` breath + one low `bell` (tonic) | -34 / -23 dB |
| A word/pill/element appears | `pop` + `detent` (same note), tiny high `bell` sparkle | notes climb the scale across the video |
| Mascot / logo icon appears | `pop` + `bell` + sparkle a 4th/5th higher | |
| Zoom-through / full-screen wipe | `whoosh` (rising, peak ≈ 80 %) ending at the cut, `reverse:true` chord *ending* on the cut, `thump` + `detent` ON the cut, `chord` bloom right after | the 3-part transition |
| Typing | `typed` (word) or `text_burst` (sentence): soft key-ticks + rising "lock" detent+bell at the last letter | one pitch step higher per word → "gear indexing up" |
| List/word scroll | short `whoosh` (≈0.3 s, 1.5→3.5 kHz) 100 ms before the swap | -35 dB |
| Many small items pop (icons, tiles) | `plink` series climbing the scale, spread L/R by screen position | N items = N plinks ("seven apps" → 7) |
| Cursor travels | quiet `whoosh`/`gliss` panned along the path; `detent` on click; lower `detent` on grab; `detent`+`chord` on drop | |
| Progress / counter 0→100 % | `progress` (ratchet that accelerates with the real percentage curve), ends with 2 rising bells | give it the real `[t, pct]` points |
| Logo reveal | `ratchet_decel` (decelerating clicks) → `LOCK` detent exactly on the reveal + warm `chord` (add9) + sparkles | the brand sting |
| Old way / negative / "before" | lower register, drier, `paper`, `tock` instead of bells | contrast makes the solution feel brighter |
| End card / credit | one `pop` + tiny `bell`, nothing else | |

**Density rule:** 1 main event per *meaningful* change, not per pixel. If two things happen within 80 ms, give the
louder one the sound and make the other a quiet tick. Silence is a design element — leave 0.3–0.8 s of tail-only
after big hits.

**Depth layer** (`"layer":"depth"`): warm low `tock`/`bloom`/`pulses` (≥ 90 Hz) under the important hits. It is what
makes the same sound feel "deep" instead of "toy-like". Add it in v2 or whenever the user asks for depth/body.

## 5. Step 5 — Writing `events.json`

Skeleton: `{"meta":{"duration":..., "palette":"soft_gear","seed":2026}, "pad":{...}, "events":[...]}`.
Copy `examples/clyro/events.json` and edit — it shows every event type in use. Minimal draft from motion peaks:
`python scripts/draft_events.py work/analysis/analysis.json --out work/events.json` (timing only; **you** must then
rewrite each event to match what you saw — the draft cannot know a click from a cut).

Common fields: `t` (seconds), `fx`, `db`, `pan` (-1..1 or `[from,to]` sweep), `rv`/`rs` (long/short reverb send 0..1),
`layer` (`main`/`depth`), `reverse` (then `t` = the END time), `skip`, `_c` (comment).
Full list with parameters and level ranges → `references/event-catalog.md`.

**Level map (db before mastering; later lifted to the target LUFS):**
sparkles -36..-30 · key ticks -29..-24 · detents -29..-18 · pops -27..-19 · bells -34..-22 · chords -29..-22 ·
whooshes -36..-17 (the big transition -18) · thump -25..-17 · depth tocks -37..-25 · pad bed `pad_db` -23.
The biggest moments (transition, cloud swallow, logo lock) are about **6–10 dB above** the ticks, not 20.

**Pad bed** (`pad.chords` + `pad.level`): 3–4 sustained notes that change color per section (e.g. Dadd9 → Bm7 for
the "old way" → Gadd9 → back to Dadd9 for the logo). `gate` points crossfade chords; `level` swells with the story
(peaks at transitions and the logo, low during holds). It is the glue that makes everything feel "overlapped".

## 6. Steps 6–8 — Render, QA, master

```bash
python scripts/render.py --project work/events.json --palette soft_gear --out work/raw.wav
python scripts/master_mux.py --raw work/raw.wav --out-wav work/final.wav          # measure first, no video
python scripts/verify.py work/final.wav --analysis work/analysis/analysis.json --png work/qa.png
# when happy:
python scripts/master_mux.py --raw work/raw.wav --video input.mp4 --out-wav out/final.wav --out-video out/video_with_sound.mp4
```
`master_mux.py` measures integrated LUFS, applies the gain to the palette target (default **-16.5 LUFS**), a
true-peak-safe limiter at -1.5 dBFS, writes 24-bit/48 kHz WAV, and muxes AAC 256k while **copying the video stream**.
Use `--lufs -14` only if the user wants it louder for social platforms (convention, not a rule).

**QA checklist (verify.py prints flags; also LOOK at `qa.png`):**
- loudness within ±1 LU of target; true-peak ≤ -1.5 dBFS; LRA ≤ ~8 LU.
- band balance: 80–300 Hz around -5 dB, 300–1k -4, 1–4k -7, 4–12k ≤ -18 (soft!). If 4–12k > -12 it will feel harsh.
- almost nothing under 80 Hz (phones can't play it; it only eats headroom).
- big hits ≤ ~10 dB above the average tick level (no single moment "jumping out").
- audio-vs-motion offsets mostly within ±50 ms. Intentional exceptions: "lock" sounds placed after typing.
- last 0.9 s fades to silence smoothly (done automatically).
Then run the self-review in `references/craft.md` section 3.

Fix by editing the sheet (levels, timings) or the palette, re-render, re-verify. A full render takes ~3 s, so iterate freely.

**Lessons learned (do not repeat these mistakes):**
1. Reverb can silently become louder than the dry sound (first Clyro render: wet −20 dB RMS vs dry −33 dB → muddy, loud).
   Keep `long_wet ≈ 1.0`, `short_wet ≈ 0.75` and check the spectrogram; tails should be felt, not heard as a wash.
2. A stack of 7 bright plinks + chord + reverb produced one loud spike (+9 dB). When many events cluster, lower each by 3 dB.
3. Pad too quiet = useless (was −47 dBFS); at `pad_db -23` it glues without being audible as music.
4. Limiter is a safety net: if `verify` shows it working > 2 dB, lower the loudest events instead.
5. High-register plinks feel louder than they measure — keep them ≤ -26 dB.

## 7. Step 9 — Iteration vocabulary (what users say → what you change)

| User says | Do |
|-----------|----|
| "softer / calmer" | `main_gain_db -2..-3`, remove 20 % of ticks, `master.lp` 12–13 kHz |
| "less high / less shiny / less childish" | transpose −2..−5, `bright` 0.7, remove sparkles |
| "more depth / body / warmth" | add depth layer events (see Clyro `layer:"depth"`), `depth_gain_db +2` |
| "more premium / cinematic" | longer `long_rt`, fewer events, bigger bloom on key moments, `premium_dark` |
| "more detail / richer" | add key-ticks to every text reveal, plinks to every item, 2nd sparkle layer |
| "more mechanical / tactile" | `mechanical_tech`, `wood` ↑ |
| "too loud / too quiet" | `--lufs`; never fix by raising individual events past the QA rules |
| "this moment is off" | zoom montage at that time, move that event, re-render |
Save each version as `vN` (keep the old files) and tell the user precisely what changed and measured loudness.

## 8. Edge cases

- **Video already has audio:** replace it (the mux step does), tell the user. If it contains a **voice-over**, ask for the
  clean VO track; mix VO on top and lower SFX −4 dB, keep SFX out of 1–4 kHz where possible (or duck). If it has music they
  want to keep, ask for the stem; do not guess.
- **Long videos (> 60 s):** analyze with a lower `--sheet-fps` (0.5–1), work section by section, keep ONE key, vary the pad
  per section, and re-use the same sound for the same recurring action (every click sounds like a click).
- **Vertical / social (9:16):** denser cuts → fewer layers per event; target -14..-16 LUFS; keep first 0.5 s eventful (hook).
- **No UI, cinematic/product footage:** use `whoosh`+`thump`+`chord` and `premium_dark`; avoid key-ticks.
- **Very fast cuts (> 3/s):** only the strongest cut gets a transition sound; the rest get a quiet tick or silence.
- **Looping video:** set `"end_fade": false` in `meta` (no fade-out), end the pad on the same chord it starts with, and keep the last 0.3 s free of hits.
- **User wants a different key/mood:** change `transpose` in the palette, never hand-edit every note.
- **Custom palette:** copy a file in `palettes/`, change fields (explained in `references/identity-recipes.md`), pass its path to `--palette`.

## 9. What to tell the user at the end (keep it short, in their language)
1. The identity you understood (1 line) and the sound metaphor you built (1 line).
2. The 3–5 key moments and what they sound like.
3. Measured facts: loudness, peak, what you deliberately avoided (<90 Hz).
4. Files delivered (video with sound + WAV) and an offer for one specific next tweak.
Do not claim you "listened". You verified by measurement and timing analysis — say so if asked.

## 10. Safety & licensing
All sounds are generated from math (no samples) — no third-party licenses to track. Do not embed the user's brand claims
in sound names. Never write tokens/credentials into events, palettes or docs.
