# Identity recipes — from brand to sound

Use this after you have *looked* at the video. Pick the closest row, start from its palette, then adapt to the details
the user gave (metaphor, density, depth). Every row is a starting point, not a rule.

## 1. Quick matrix
| Identity (what you see / who it is) | Palette | Key (transpose from D) | Density | Pad chords | Signature moment |
|---|---|---|---|---|---|
| Friendly AI/SaaS, cream/blue, rounded type (the Clyro reference) | `soft_gear` | D (0) | flowing | Dadd9 → Bm7 → Gadd9 → Dadd9 | typed words climb; logo = ratchet lock |
| Fintech / banking / trust | `glass_minimal` | F (+3) | calm | Fadd9 → Dm7 | transaction success = two rising bells |
| Productivity / notes / calendar | `glass_minimal` | E (+2) | calm-flowing | Eadd9 → C#m7 | checkbox = single soft detent+sparkle |
| Health / wellness / meditation | `glass_minimal` + `master.lp 11000` | C (−2) | calm | Cadd9 → Am7 | long pads, almost no ticks |
| Consumer app / social / kids | `playful_pop` | G (+5) | rich | Gadd9 → Em7 | pops with upward glide, plink runs |
| Games / creative tools / music apps | `playful_pop` + `wood 1.0` | A (+7) | rich | Aadd9 → F#m7 | impact bloom on reveal |
| E-commerce / marketplace | `soft_gear` (+2 plinks) | D / E | flowing | Dadd9 | "add to cart" = detent+chord; items = plink runs |
| Dev tools / CLI / API / infra | `mechanical_tech` | D (0) | flowing, precise | Dsus2 | typing = text_burst, deploy = progress ratchet |
| AI agent / automation / futuristic | `mechanical_tech` + gliss risers | D (0) | flowing | Dadd9 | `gliss` shimmer riser into each reveal |
| Luxury / automotive / cinematic SaaS | `premium_dark` | A (−5) | calm | Am(add9) → Fmaj7 | one huge slow bloom per scene |
| Real estate / travel / lifestyle | `glass_minimal` | F (+3) | calm | Fmaj7 | whoosh + soft chord per scene change |
| Event / conference screen | any, `lufs −18` | per brand | calm | per brand | avoid <90 Hz boom; room reverb can double |
| News / editorial / data-viz | `mechanical_tech` (dry) | D | calm | none or very low pad | counters = `progress`, charts = plink per bar |

## 2. How to read the identity and turn it into parameters
| Visual evidence | Meaning | Parameter |
|---|---|---|
| Rounded geometric font, pastel / cream backgrounds | friendly, soft | `bright 0.9–1.0`, `wood 0.5–0.7`, long-ish tail |
| Saturated electric blue / purple | modern, energetic | keep pentatonic major, sparkles allowed |
| Black/gold, serif, slow fades | luxury | transpose −3…−6, `bright 0.5–0.7`, `long_rt 3`, fewer events |
| Monospace, terminal UI | developer | `mechanical_tech`, `text_burst` for typing |
| Bouncy overshoot, stickers, emojis | playful | `playful_pop`, plink runs, shorter tail |
| Heavy blur / depth-of-field | airy | more `whoosh` (soft), reverb up |
| Hard cuts / glitch | punchy | thump+detent, `long_wet` ↓, little reverse |
| Mascot / character | personality | give it a *voice*: a unique 2-note motif (pop + bell a 5th above) reused each time it appears |
| Long counters / dashboards | data | `progress`; one sound per KPI landing |

## 3. Building a custom palette
Copy `palettes/soft_gear.json` and change:
| Field | Effect | Range / advice |
|---|---|---|
| `transpose` | semitones, moves the whole tonal world | −7…+7 (D is the reference key) |
| `main_gain_db` / `depth_gain_db` | balance of upper vs low layer | −6…+3 |
| `depth_enabled` | drop the low layer | false = airy only |
| `reverb.long_rt` / `long_wet` | tail length & amount | rt 0.6–3.2 s, wet 0.5–1.2 (≥1.3 gets muddy) |
| `reverb.short_rt` / `short_wet` | room around ticks | 0.15–0.35 / 0.5–0.9 |
| `pad_db`, `pad_lowpass` | bed loudness / darkness | −30…−20, 900–2200 Hz |
| `voice.wood` | knock in detents | 0.2 (glass) … 1.0 (tactile) |
| `voice.bright` | high content of bells/ticks | 0.6 (dark) … 1.4 (shiny) |
| `voice.bell_detune` | stereo width of bells | 0.0015…0.004 |
| `master.hp / lp` | filtering | hp 50–60, lp 9.5–16 kHz |
| `master.lufs` | target loudness | −18 (cinema) … −14 (social) |

Pass it with `--palette path/to/my.json`. Fields you omit fall back to `soft_gear`.

## 4. Scales (replace the pitch pool by editing note names in the sheet, or just use `transpose`)
| Mood | Scale (starting at tonic) | Pad chords |
|---|---|---|
| warm, friendly, optimistic (default) | D E F# A B (major pentatonic) | Dadd9, Gadd9, Bm7 |
| airy, dreamy | D E F# G# A B C# (Lydian) | Dmaj9, Emaj7 |
| calm, slightly moody | D E F A (minor-ish pentatonic) → B minor pentatonic B D E F# A | Bm7, Gmaj7 |
| tense, sleek (cinematic) | A C D E G (minor pentatonic) | Am(add9), Fmaj7 |
Never mix two keys in one video. Contrasting sections (the "old way") change the *pad chord and register*, not the key.

## 5. Worked examples (how the interview + video become a sound)
**A. "Fintech app demo, trustworthy, quiet, Apple-like."** Palette `glass_minimal` (F). Events: soft chord on balance reveal,
single detent+sparkle on each confirmation, 2 rising bells on "payment successful", no ticks, `depth_gain_db −4`. ~-16.5 LUFS.

**B. "Game launcher trailer reel, fun, energetic, for Instagram."** `playful_pop` (+5), `master.lufs −14`, plink runs on
each card flip, ratchet_decel to the title lock, `main_gain_db +1`, 9:16 → hook hit at 0.3 s.

**C. "Luxury EV configurator, deep and cinematic."** `premium_dark`, 6–8 events total, 3 s blooms at each color change,
`depth_gain_db +2`, `long_rt 3.0`, no sparkles above A5.

**D. "Developer CLI launch, precise, typing heavy."** `mechanical_tech`, `text_burst` for each command line, `progress`
for installs, one final lock+chord at the logo, almost no reverb.

## 6. Anti-patterns
Notification-style dings on every move · 3+ different keys · reverb louder than the dry sound · highs above 4 kHz louder
than −18 dB share · anything below 80 Hz · same sample/timbre for different actions · a hit on every frame of a blur ·
matching the sound to the *text meaning* instead of the *motion* · delivering without measuring.
