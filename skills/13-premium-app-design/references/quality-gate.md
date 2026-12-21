# Quality Gate — Critique, Rubric, Accessibility, RTL, Performance

The verification half of Premium App Design v2. A screen is not done
because it renders; it is done because it passes this gate.

## 1. Screenshot critique loop

1. Screenshot every screen: light and dark, small phone (360 wide) and
   large width, Arabic RTL if the product supports Arabic, largest font
   scale, and each state (empty, loading, error, success, offline).
2. Score each screen with the rubric below. Be specific: name the flaw,
   the token/spec it violates, and the fix.
3. Fix the five worst flaws first. Re-screenshot, re-score.
4. Repeat until every screen is ≥ 85/100 with no category under 60%.
   If a screen cannot pass, say why honestly in the final report.
5. Also apply the Impeccable critique
   (`../../01-impeccable/.claude/skills/impeccable/SKILL.md`): would this
   look like any generic AI app? If yes, it fails regardless of score.

## 2. The 100-point rubric

| Category | Points | Full marks look like | Common deductions |
|---|---|---|---|
| Hierarchy & clarity | 20 | One primary element/action, found in 1 second | Competing CTAs, everything bold, unclear next step |
| Typography | 15 | Token scale, weights, line height, Arabic correct | Random sizes, cramped Arabic, placeholder-as-label |
| Color & surfaces | 15 | 90/8/2, one accent, quiet surfaces, contrast passes | Accent wallpaper, neon, gradient slop, gray-on-gray |
| Spacing & alignment | 15 | 4pt grid, margins, concentric radius, air | Crowding, misaligned edges, card-in-card |
| Components & states | 15 | Spec components, all interaction states designed | Dead buttons, missing disabled/loading, mixed icons |
| Motion & feedback | 10 | Precise, brief, haptics, reduce-motion honored | Bouncy, looping, no feedback, jank |
| Completeness | 10 | Empty/loading/error/offline, RTL, a11y, persistence | Spinner-only, bare empty state, lost drafts |

Minimum bar: **85/100 total, no category below 60% of its points.**
Record scores per screen in the delivery report when design is the task.

## 3. Accessibility checklist

- [ ] Text contrast ≥ 4.5:1 (large text ≥ 3:1), including textDim,
      placeholders, text on glass, and dark mode.
- [ ] Touch targets ≥ 44×44 (48 preferred), spacing between targets.
- [ ] Icon-only buttons have labels; images have alt text or are marked
      decorative; charts have a text summary.
- [ ] Font scaling to 200% / largest Dynamic Type without clipping,
      overlap, or lost actions.
- [ ] Screen-reader order is logical; headings/landmarks structured;
      focus order visible and trapped correctly in sheets/dialogs (web).
- [ ] Color is never the only signal (status also has icon or text).
- [ ] Reduce motion and reduce transparency honored with real fallbacks.
- [ ] Keyboard-only operation complete on web/desktop; visible focus ring.

## 4. RTL / Arabic checklist

- [ ] Full mirroring with start/end properties; no hard-coded left/right.
- [ ] Directional icons mirrored (back, forward, send where apt);
      media controls and clocks not mirrored.
- [ ] Arabic font with 1.5–1.7 line height at every size; no
      letter-spacing on Arabic; sentence case (no ALL CAPS labels).
- [ ] Numbers, code, URLs, and IDs stay LTR inside RTL text; mixed
      strings tested with real content, not placeholders.
- [ ] Strings in resource files; plurals and gender handled by the
      localization system, not string concatenation.
- [ ] Dates, times, currency, and digits localized deliberately.

## 5. Performance budget

- Scrolling at display refresh rate on a low-end device; no blur over
  large areas without measurement; glass fallbacks tested.
- Cold start to interactive content as fast as the platform allows;
  skeletons only where data is genuinely pending.
- Images sized to display size, cached, lazy below the fold; lists
  virtualized; no layout shift from late-loading media or fonts.
- App/web bundle audited: every library and asset earns its bytes;
  fonts subset; Lottie files small and parsed before shipping.
- No network or disk work on the main/UI thread; no leaks from
  animations or listeners left running off-screen.

## 6. Testing matrix (minimum)

| Dimension | Values |
|---|---|
| Theme | Light, dark, (dynamic color if offered) |
| Language | Arabic RTL, English LTR (or product's set) |
| Width | 360 phone, large phone, tablet/desktop |
| Font scale | Default, 1.3×, maximum |
| States | Empty, loading, error+retry, offline, success, permission denied |
| Data | 0 items, 1 item, 10,000 items, very long text, bad input |
| Motion | Normal, reduce motion, reduce transparency |
| Input | Touch, keyboard-only (web/desktop), screen reader pass |

Build + analyzer/linter clean. Main path and one failure path executed
for real. Report honestly what was not tested and why.

## 7. Final gate (all true before replying)

- [ ] Every screen screenshotted and scored; bar met or gaps stated.
- [ ] Accessibility, RTL, performance checklists above pass.
- [ ] Tokens only; one accent; light and dark designed separately.
- [ ] No emoji UI, one icon family, original logo, no copied trade dress.
- [ ] No dead buttons, TODOs, lorem ipsum, or fake data as real.
- [ ] Libraries pinned, licenses checked, `CREDITS.md` complete.
