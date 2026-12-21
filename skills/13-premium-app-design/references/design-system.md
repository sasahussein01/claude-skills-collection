# Design System — Calm Tokens (Premium App Design v2)

The token system behind `../SKILL.md`. Rule zero: screens reference
tokens, never raw values. If a value is not a token, it does not ship.

## 1. Color roles

| Role | Use | Never |
|---|---|---|
| `bg` | App background | Cards, buttons |
| `surface` | Cards, sheets, bars, fields | Full-screen background in light mode |
| `surfaceHigh` | Selected rows, chips, user bubbles, skeletons | Large areas |
| `text` | Primary text and icons | Decorative fills |
| `textDim` | Secondary text, captions, placeholders | Body text, primary actions |
| `outline` | Hairlines, field borders | Thick frames around everything |
| `accent` | Primary action, selection, links, key data | Backgrounds, decoration, gradients |
| `onAccent` | Text/icons on accent | Anything else |
| `accentSoft` | Selected chip/row fill, tonal buttons, horizon | Text (contrast), large fills |
| `success` / `danger` / `warning` | Status only | Branding, decoration |

Ratio discipline: roughly 90% neutrals, 8% accent, 2% status on any
screen. Count it in the screenshot critique; if accent covers more than
the primary action plus selection, remove some.

## 2. Palettes (pick ONE, ship light + dark)

Light sets and dark sets from the original skill, refined. Pair a light
set with Night or Charcoal; keep the same accent hue family in both.

| Set | bg | surface | surfaceHigh | text | textDim | outline | accent | onAccent | accentSoft |
|---|---|---|---|---|---|---|---|---|---|
| Sky (light) | #F8F9FB | #FFFFFF | #EEF1F6 | #191C20 | #5C6370 | #E1E5EC | #2F6FE4 | #FFFFFF | #DCE8FF |
| Paper (light) | #F6F4EF | #FFFFFF | #EDEAE2 | #1C1B18 | #6A665E | #E4E0D6 | #B4573A | #FFFFFF | #F6E1D8 |
| Sage (light) | #F5F8F4 | #FFFFFF | #E9EFE7 | #181D18 | #586056 | #DDE5DB | #2F6B45 | #FFFFFF | #D5ECDC |
| Lavender (light) | #F9F7FC | #FFFFFF | #F0ECF6 | #1C1A20 | #635E6B | #E6E1EE | #6750A4 | #FFFFFF | #EADDFF |
| Night (dark) | #0F1012 | #1B1C1F | #27292D | #ECEDEF | #A1A5AD | #303237 | #8AB4FF | #0A2A5E | #22304A |
| Charcoal (warm dark) | #1F1E1C | #282724 | #33312D | #ECE9E1 | #A9A59B | #3A3833 | #E0896A | #3A1508 | #4A2F26 |

Status: success #1E8E5A / dark #5DD39E, danger #C7372F / dark #FF8A80,
warning #A66A00 / dark #F5B94A.

Dark mode rules:

- Design dark separately. Background is near-black, not pure black
  (except true-black OLED variants by user choice).
- Elevation in dark = lighter surface + 1px outline. No visible shadows.
- Accent lightens in dark; `onAccent` darkens. Re-verify contrast.
- Images and illustrations get slightly reduced brightness in dark so
  they do not glare; never invert photos.

Dynamic color (Android 12+): offer as a user option ("ألوان الجهاز"),
mapped through the same roles. The brand palette stays the default so
the product keeps its identity; dynamic color must still pass contrast.

## 3. Typography

| Token | Size | Weight | Use |
|---|---|---|---|
| display | 40 | 700 | Welcome, large numbers |
| headline | 32 | 700 | Screen greeting, hero |
| title | 24 | 600–700 | Screen titles, section heroes |
| subtitle | 20 | 600 | Card titles, sheet titles |
| bodyLarge | 17 | 400 | Reading text, composer, messages |
| body | 15 | 400 | Default UI text, rows |
| label | 13 | 500–600 | Chips, buttons, captions with meaning |
| caption | 12 | 400–500 | Footnotes, timestamps, meta |

- Line height: Arabic 1.5–1.7, Latin body 1.4–1.6, display 1.15–1.25.
- Families: system first; Arabic IBM Plex Sans Arabic or Cairo; Latin
  Inter; editorial Newsreader / Noto Naskh Arabic. Max two families.
- SF Pro / SF Arabic: Apple platforms only, never bundled elsewhere.
- Tabular figures for data. Sentence case everywhere; ALL CAPS only for
  tiny section labels with letter-spacing, never in Arabic.
- Font scaling to 200% must not clip or overlap; test it.

## 4. Spacing, radius, elevation

Spacing (4pt grid): 4, 8, 12, 16, 20, 24, 32, 40, 56.
Screen margin 16–20 · group gap 24 · card padding 16–20 · row height
56–64 · icon-to-label 12 · section label to group 8.

Radius: fields/composer 28–32 · cards/groups 24–28 · sheets/menus 24–32 ·
buttons/chips fully round · inner items 12–16 · thumbnails 12–20.
Concentric rule: inner radius = outer radius − padding between them.

Elevation (light): rest `0 1px 2px rgba(15,20,30,.04), 0 4px 16px rgba(15,20,30,.06)`;
floating `0 2px 6px rgba(15,20,30,.05), 0 12px 36px rgba(15,20,30,.12)`;
pressed/focus deepens one step. Dark: surface steps + outline, no shadow.
Only floating layers (dock, composer, menu, sheet, FAB) get real shadow;
resting cards get at most the rest shadow or a hairline — not both loudly.

## 5. Glass discipline

- Glass = floating control layer only: dock/tab bar, composer, sheets,
  menus, floating player. Never content cards, never stacked.
- Tint glass with surface color at 55–75% opacity so text passes
  contrast over any content scrolling beneath.
- Fallbacks are mandatory: solid surface for old OS, low power,
  reduce-transparency, and performance-constrained devices.
- Blur radius moderate; huge blur over large areas kills frame rate.
  Measure scrolling with glass on a low-end device before shipping.

## 6. Motion tokens

| Token | Duration | Curve | Use |
|---|---|---|---|
| micro | 120–180ms | ease-out | Press, toggle, chip select |
| standard | 220–300ms | cubic-bezier(.22,1,.36,1) | State swaps, expand/collapse |
| large | 350–450ms | spring / emphasized | Sheets, navigation, hero |
| stagger | 30–50ms step | ease-out | List entrance, once only |

Animate transform and opacity only. Respect reduce motion (cross-fade or
instant) and reduce transparency. Haptics: light on press/selection,
medium on success, warning pattern on destructive confirmation only.

## 7. Token implementation checklist

- [ ] One theme file/object per platform; screens import tokens only.
- [ ] Light and dark defined for every role; no missing dark values.
- [ ] Contrast verified for text, textDim, accent-on-bg, onAccent.
- [ ] Type scale, spacing, radius, elevation, motion all tokenized.
- [ ] Dynamic color (if offered) maps through roles and passes contrast.
- [ ] A grep for raw hex / hard-coded sizes in screens returns nothing.
