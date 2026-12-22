# Interview question bank (ask only what is missing — max 3 questions, one message)

Principle: users describe **sound as a physical thing or a feeling**, never with audio terms. The winning brief from
the reference project was a single sentence: *"like you are turning a new, perfect, engineered gear — light, soft, smooth."*
Your job is to elicit that sentence (or a close cousin) in ≤ 1 round-trip.

Format: use the host's tappable-choice tool if there is one, else a numbered list. Always add "or describe it your way".
Ask in the user's language (examples below are bilingual). Do not ask about things visible in the video.

## Q1 — The object (feeling)  *(almost always ask this unless a metaphor was given)*
EN: "If this sound were a physical object, which is closest?"  
AR: "لو كان الصوت شيئاً ملموساً، أيّهم الأقرب؟"
1. Perfect new gear / wood-and-metal clicks, soft — **ترس جديد ناعم** → `soft_gear`
2. Glass / water drops / airy — **زجاج وماء وهواء** → `glass_minimal`
3. Candy / bubbles / bouncy — **فقاعات ومرح** → `playful_pop`
4. Velvet / cinematic / expensive — **مخمل وسينمائي وفخم** → `premium_dark`
5. (free text) e.g. "paper", "keyboard", "piano", "fabric", "magic"

## Q2 — Energy & density
EN: "How busy should it be?"  AR: "كم تريد الصوت مزدحماً؟"
1. Calm — only the important moments → density ×0.5 (skip ticks, keep transitions & logo)
2. Smooth & flowing — a soft sound for every movement (default) → as in the reference
3. Rich & lively — layered, every detail has a sound → add ticks to every reveal, plinks to every item, sparkles

## Q3 — Depth / body
EN: "Light and airy, or with warm low body?"  AR: "خفيف وهوائي، أم مع دفء وعمق سفلي؟"
1. Light & airy only → `depth_enabled:false`
2. A little warmth underneath (default) → depth events at key hits, `depth_gain_db 0`
3. Deep & cinematic → many depth events, `depth_gain_db +2`, bloom under transitions

## Optional (ask only if the answer changes decisions)
- Where will it play? (phone / social reel / website hero / big screen) → loudness target (-14 social, -16.5 default, -18 cinema)
- Is there voice-over or music? → ducking, keep 1–4 kHz free, ask for the stem
- Reference you love? (a product sound, an app, a film) → ask them to name it; map it to a palette + tweak
- Brand adjectives (3 words) → use them as a checklist when naming metaphors
- Must it feel *new*, *trustworthy*, *fun*, *luxurious*? → fun: transpose +3..+5; trustworthy: major key, no dissonant sparkle; luxurious: lower, longer tail

## Metaphor dictionary (user words → design)
| Words (EN / AR) | Meaning in sound | Palette / tweak |
|---|---|---|
| gear, mechanism, engineered / ترس، ميكانيكي مثالي | indexed clicks, ratchets that lock | `soft_gear` (default) |
| soft, silky, smooth / ناعم، حريري، سلس | slow attacks, low-passed, overlapping tails | `master.lp` 12–14 kHz, long reverb tail |
| glass, crystal / زجاج، كريستال | bells with inharmonic partials, airy highs | `glass_minimal` |
| water, drops / ماء، قطرات | pops with upward glide, fluid whooshes | `glass_minimal` + more `pop` |
| paper, fabric / ورق، قماش | `paper` bursts, dry short tail | custom: wood↑ reverb↓ |
| keyboard, typing / كيبورد | `keytick`/`text_burst`, quiet | any |
| magic, sparkle / سحر، لمعان | sparkles (high bell, reversed chords), pad swells | `glass_minimal` + `reverse` chords |
| premium, expensive / فخم | restraint, low register, long tails, space | `premium_dark` |
| playful, kids / مرح، أطفال | high register, pops, short tail | `playful_pop` |
| tech, AI, futuristic / تقني، ذكاء اصطناعي | tight knock, gliss risers, dry room | `mechanical_tech` |
| deep, warm, cozy / عميق، دافئ | depth layer, bloom, low pad | depth +2 |
| comfortable, relaxing / مريح | few hits, long pad, nothing above -26 dB in highs | calm density |

## After delivery — ask ONE targeted follow-up
Never "what do you think?". Offer a concrete next step: *"want more depth under the transitions, or softer highs?"*
The reference project's v2 (the "depth layer") came from one such sentence from the user:
"add small soft sounds, different from the slightly high tone, that change the depth a lot."
