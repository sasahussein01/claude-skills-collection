# Component Specs — Premium App Design v2

Precise specs behind `../SKILL.md` section 8. Every component: calm at
rest, instant feedback, designed pressed / selected / disabled / loading
states, 44–48px minimum targets, tokens only (see `design-system.md`).

## Navigation & dock

- Bottom nav: 3–5 destinations, icon 24 + label 12, height 64–72 plus
  safe area. Selected: accent icon (filled variant) + accent label, or
  accentSoft pill behind icon. Unselected: textDim. Badge: small accent
  or danger dot with count, never a red billboard.
- Floating dock variant: pill radius full, margin 12–16, glass or surface
  with floating shadow, content scrolls beneath with bottom padding so
  nothing hides behind it.
- Top bar: height 56–64, title 20–24 semibold at start, max two icon
  actions at end. Transparent until content scrolls under, then surface
  (or glass) + hairline. Large-title variant collapses on scroll.
- Drawer: width min(320, 85vw), rows 56, icon 24 + label 15–17, section
  labels caption textDim, selected row accentSoft radius 24, account /
  primary actions pinned at bottom. Scrim dims content; swipe to close.
- Tabs/segmented: pill container surfaceHigh, selected segment surface
  (light) with rest shadow or accentSoft; label 13–15; animate the thumb.

## Composer / main input

Capsule 64–72 high or card radius 32 (see SKILL.md 8.1 for code).
Grows to 6 lines then scrolls internally. Send activates only with
content; becomes stop while working; draft persists; rises with keyboard
without covering the last message; attach/voice are tonal icon buttons
48; mode chips selected = accentSoft + accent text + thin accent outline.
Focus: shadow deepens, border tints toward accent. Voice state: clear
recording indicator, timer, cancel and send actions, waveform quiet.

## Buttons & chips

- Primary: accent fill, onAccent label 15–17 semibold, fully round,
  height 52–56 full-width or 48 inline, padding-inline 24. One per screen.
- Secondary: surfaceHigh or accentSoft fill, accent or text label.
- Tertiary/text: accent label, no fill, for low-emphasis actions.
- Destructive: danger text on surfaceHigh, or danger fill only inside a
  confirmation. Never the default focus in a dialog.
- Disabled: surfaceHigh fill, textDim label, no shadow — visibly inert.
- Loading button: spinner replaces label, width locked, still disabled.
- Chips: height 36–40, radius full, icon 20 + label 13–15; filter chips
  selected = accentSoft + accent text + check or filled icon; removable
  chips get a 20px close affordance inside a 44px target.

## Cards & lists

- Card: surface, radius 24–28, padding 16–20, rest shadow or hairline.
  One idea, title 17–20, one supporting line, one action maximum.
- Stat card: label caption textDim, value display 32–40 tabular, delta
  small with status color + arrow icon, sparkline optional and quiet.
- List rows: 56–72 high, leading icon/avatar 40–48, title 15–17,
  subtitle 13 textDim, trailing value/chevron/switch. Grouped in rounded
  blocks with inset hairlines or 2dp gaps. Swipe actions with undo.
- Section header: caption/13 semibold textDim, margin-top 24, optional
  trailing "see all" text button. No divider lines under headers.
- Avatar: circle, initials on accentSoft when no photo, presence dot
  only when presence is real and current.

## Forms & inputs

- Label above field 13–15 medium; field height 56, radius 16–28 by style,
  surface or surfaceHigh fill, hairline border, focus border accent.
- Placeholder is a hint, never the label. Helper text 12 textDim below;
  error text danger with icon, announced to screen readers.
- Validation on blur and on submit, never while first typing. Success is
  quiet (no green check spam) unless the field is critical.
- Keyboard type, autocomplete, and capitalization matched to the field.
  Sticky primary pill above the keyboard/safe area on long forms.
- Pickers (date, time, options) open as sheets with grouped options,
  current value marked, cancel always available.

## Sheets, menus, dialogs, toasts

- Sheet: radius 32 top, drag handle 36×5 outline color, title 20 centered
  or start-aligned, close button, content groups, primary action sticky
  at bottom. Detents: medium and large; swipe down dismisses unless data
  would be lost (then confirm).
- Menu: radius 24, rows 48–56 icon + label, groups separated by thick
  soft separators, destructive item last in danger, grows from trigger.
- Dialog: radius 28, title 20, one sentence body, two actions max,
  destructive separated and never default. Scrim tap dismisses only
  non-destructive dialogs.
- Toast/snackbar: surface inverse or surfaceHigh, radius 16–24, one line
  + optional undo action, 4s, queue never stacks, above dock/composer.

## States: empty, loading, error, success, offline

- Empty: original mark or quiet Lottie, one line of explanation, one
  primary action that creates the first item. Never a bare "No data".
- Loading: skeletons matching final layout (surfaceHigh blocks, soft
  pulse), or progress with truthful percentage. No lone full-screen spinner.
- Error: what happened in plain language, retry button, offline cached
  content shown when available with a quiet offline banner.
- Success: brief confirmation (check animation or toast), then return to
  the flow; celebratory only for genuinely big moments.
- Permission denied: explain why, deep-link to settings, offer the
  degraded path instead of a dead end.

## Charts & stats

One accent series; comparison series in neutrals. Direct labels over
legends. Gridlines hairline or none. Axis labels caption textDim,
tabular numbers. Touch inspection with a calm tooltip card. Empty and
single-point data handled. Never 3D, never rainbow, never truncated axes
that exaggerate.

## Onboarding, settings, profile, search, media

- Onboarding: one idea per screen, mark/illustration top, headline 28–32,
  one sentence, progress dots, skip always visible, primary pill bottom.
  Ask permissions in context, not all upfront.
- Settings: grouped blocks (SKILL.md 8.4); theme (system/light/dark),
  language, data/export/delete, about with version. Search settings when
  there are many.
- Profile: identity header (avatar 72–96, name 24, handle textDim),
  grouped stats row, grouped actions, destructive last.
- Search: pill field, recents with clear-all, grouped results, filters as
  chips, empty-result state with spelling suggestion and browse action.
- Media player: artwork first, glass control bar, scrubber with buffered
  state, speed/quality in a sheet, mini-player dock that never covers
  the composer, background playback state truthful.
