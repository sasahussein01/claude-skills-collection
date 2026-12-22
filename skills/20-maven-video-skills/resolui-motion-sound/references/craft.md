# Craft: understanding the client and finishing the sound

Read this before the interview and again before delivery. Numbers in brackets point to `sources.md`.
Lines without a number are Resolui's own working practice.

## 1. Understand the client

A vague brief is not creative freedom [2]. Get to what the client actually wants before choosing a sound.

**Find out (from the video first, then ask only what is missing, at most 3 questions):**
- Essence: what is the product about, in one sentence? [1]
- Emotion: what should the viewer feel? [1]
- Aesthetic: which sounds would match the look (cartoon, minimal, technical)? [1][2]
- Role of sound: does it carry the piece, or support music and voice? [2]
- Destination: where will it play, and on what speakers? [1][3]
- References: if they have any, 2-3 of them, and what they like in each [3].

**When words are not enough:** render the most important 3-4 seconds in two clearly different directions and
let the client pick. Trying styles against picture is how a shared style guide gets built [2].

**Read the feedback, not the vocabulary.** "Too childish" is about register and brightness; "empty" may be
about depth or about density. Change one thing per version and name it.

**Restate the brief** in one short paragraph before a long render when anything is ambiguous.

## 2. Master the sound of this particular video

**Find the hero moment.** Decide which one moment must land (logo, result, main action). Every other sound
stays below it.

**Silence is part of the design** [1]. Use sound sparingly [1]. The visual style sets how much detail the
piece needs: clean minimal pictures take a sparse track, and too much detail causes masking [2].
Skip sounds that music would cover anyway [2].

**Sound a movement like a movement.** A transition needs a sense of depth and motion, with an envelope like
something passing by; forward and back should be tellable apart [1].

**Survive repetition.** Sounds that recur must not tire the ear [1]. During fast typing, lower each key
slightly [1].

**Sync.** Viewers notice early sound sooner than late sound: broadcast tests put detection at about 45 ms
early and 125 ms late, and acceptability at about 90 ms early and 185 ms late [4]. Those are broadcast
limits, not a design target. Aim at the arrival frame, keep offsets within +/-50 ms, and when in doubt be a
frame late rather than early. Small shifts can change how an interaction feels, so try them [1].

**Small speakers.** Phone speakers reproduce low frequencies poorly, so filter what cannot be heard and test
on the target device [1].

**Loudness.** The default (-16.5 LUFS, -1.5 dBTP) sits close to the short-form online figure of up to
-16 LUFS with -1 dBTP [5]. A platform or client specification always wins.

**Premium means restraint.** Fewer events and controlled tails. A longer reverb is fine on a key moment only
if the tail has faded before the next event.

## 3. Self-review before delivery
- Every sound answers "what on screen caused this?"
- The hero moment is clearly the strongest, without jumping out.
- Muting any layer would lose something; otherwise delete that layer.
- Tails do not blur the next event.
- Nothing is harsh after three plays in a row (ask the user to check: you measure, they listen).
- Levels and offsets pass `verify.py`.

Ask the client to live with repeated UI or notification sounds for a while before locking them [1].
