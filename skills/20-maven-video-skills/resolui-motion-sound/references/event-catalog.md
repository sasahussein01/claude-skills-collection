# Event catalog (`scripts/soundkit/render.py`)

All events: `{"t": seconds, "fx": "...", "db": level, ...}`. Common optional fields:
`pan` (−1 left … +1 right, or `[from,to]` to sweep over the sound's length) · `rv` long-reverb send (0–1) ·
`rs` short-room send (0–1) · `layer` `"main"|"depth"` · `reverse:true` (sound is time-reversed and **ends** at `t`) ·
`skip:true` · `_c` comment · note names are scientific pitch (`D5`, `F#4`, `Bb3`) or raw Hz.
Palette `transpose` moves all note names (and Hz in `gliss`) together.

## Pitched / tactile (main layer)
| fx | Parameters | Sound | Typical db |
|----|-----------|-------|-----------|
| `detent` | `note`, `vel`(0–1), `dur`(.5), `wood`, `bright` | soft precision-gear click: wooden knock + tuned ring + air | −29…−18 |
| `bell` | `note`, `dur`(1.6), `bright`, `detune` | glass bell, stereo micro-detune | −36…−22 |
| `chord` | `notes[]`, `dur`, `bright` | several bells summed (bloom, reverse shimmer when `reverse`) | −29…−22 |
| `plink` | `note`, `dur`(.7) | short glassy pluck for items/tiles | −29…−22 |
| `pop` | `note`, `dur`(.25) | rounded bubble pop (upward glide) | −27…−19 |
| `keytick` | `note`, `vel` | tiny soft keyboard tick | −29…−24 |
| `paper` | `dur` | soft paper rustle (3-4 bursts) | −30…−26 |

## Motion
| fx | Parameters | Sound | db |
|----|-----------|-------|----|
| `whoosh` | `dur`, `f0`, `f1`, `peak`(0–1 position of loudest point), `q`(.8) | noise through a gliding band-pass = air sweep. Up-sweep before a cut (peak .8–.95), down-sweep after (peak .25) | −36…−17 |
| `gliss` | `f0`,`f1` (Hz or note), `dur`, `peak`, `vib` | tonal glide (shimmer riser, magnetic pull) | −34…−28 |

## Depth (low, warm; keep ≥ ~90 Hz) — use `"layer":"depth"`
| fx | Parameters | Sound | db |
|----|-----------|-------|----|
| `thump` | `f0`(120), `f1`(52), `dur` | soft pillow impact, low-passed at 260 Hz | −25…−17 |
| `tock` | `note`(D3…D4), `dur` | warm rounded wooden body | −37…−25 |
| `bloom` | `note`, `dur`, `attack` | slow-swell low tone (breath under a rise / logo) | −33…−26 |
| `pulses` | `t_start`,`t_end`,`count` or `times[]`, `pool[]`, `dur`, `pan[]` | a run of tocks | −37 |

## Generators (expand into many sounds)
| fx | Parameters | Use |
|----|-----------|-----|
| `typed` | `times[]` or `t_start,t_end,count`, `pool[]` (notes), `lock_note`, `lock_t`, `lock_bell_note`, `pan[]`, `db` | one typed word: soft ticks + rising "lock" detent & bell |
| `text_burst` | `text`, `t_start`, `t_end`, `pool[]`, `space_note`, `pan[]` | a sentence typed fast; spaces get a lower, firmer tick |
| `ratchet_decel` | `end_t`, `note`, `dt0`(.085), `ratio`(.8), `min_dt`, `vel0`,`vel1`,`db0`,`db1` | clicks that slow down and land exactly on `end_t` (logo lock) |
| `progress` | `points[[t,pct]…]`, `step`(2.5), `scale[]`, `db0`,`db1`, `pan[]`; or `voice:"tock"`, `base_note`, `rise` | a tick per N % following the REAL counter curve: it speeds up as the bar speeds up |

## Pad bed (top-level `pad`)
```json
"pad": {"chords": {"A": {"notes": ["D3","A3","E4","F#4"], "gate": [[0,1],[5.2,1],[5.9,0],[30,1]]}},
        "level":  [[0,0],[1.2,.45],[5.34,1.0],[17.5,.15],[30,0]]}
```
`gate` = per-chord 0..1 envelope points (chords crossfade); `level` = overall swell curve (peak on transitions and logo).
Palette `pad_db` sets how loud the bed is relative to events (default −23).

## Timing conventions
- `t` is the video timeline in seconds. 1 frame at 30 fps = 33 ms. Land hits on the arrival frame (±1 frame).
- Anticipation sounds (riser, reverse chord) start 0.3–0.6 s before and END on the hit; use `reverse:true` with `t` = hit time.
- Locks/accents after typing may trail the last letter by 20–40 ms on purpose.
- Stagger layered sounds of one hit by 5–40 ms (detent → chord → sparkle) so they do not smear into one blob.
