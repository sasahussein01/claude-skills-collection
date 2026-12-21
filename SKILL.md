---
name: claude-skills-collection
description: "Master umbrella skill containing ALL 13 skill collections in one repo (Premium App Design, Impeccable, Unslop, Hallmark, UI UX Pro Max, HyperFrames, Archify, Security Audit, Matt Pocock Skills, Superpowers, Ponytail, claude-mem, find-skills). Use for ANY software/app/web/UI/UX design, branding, design system, slides, video editing/montage/motion/captions, architecture diagrams, security audit, coding workflow/TDD/debugging/planning, writing quality, memory/context search, or finding/installing new skills. If given this repo link, read this file first, route to the relevant skill, read it in full, then execute."
---

# Claude Skills Collection — Master Skill (السكيل الجامعة)

هذه هي السكيل الجامعة: ريبو واحد فيه **كل** السكيلات الـ13 من أولها لآخرها،
بنسخ مقروءة فورًا (vendored) + المصدر الأصلي الكامل كـ submodules + نص كامل لكل SKILL.md في ملف واحد.

## For AI agents — اقرأ ده الأول

لو حد بعتلك لينك الريبو ده وطلب تنفيذ مهمة (تصميم برنامج، UI/UX، مونتاج فيديو، مراجعة أمنية، أي حاجة):

1. **ابدأ من هنا** (الملف ده)، وصنّف المهمة.
2. روح لجدول التوجيه (Routing) تحت، وافتح ملف الـ `SKILL.md` المناسب في `skills/…` و**اقراه كاملًا** قبل التنفيذ، ومعاه ملفاته المساندة (references/scripts/assets) في نفس الفولدر.
3. لو المهمة بتمس أكتر من مجال (مثال: تصميم + مونتاج)، اقرأ السكيلات المعنية كلها وادمجها: منهجية العمل من Superpowers/Matt Pocock، والتنفيذ المتخصص من سكيل المجال.
4. لو مش قادر تفتح غير ملف واحد، اقرأ النص الكامل لكل السكيلات في:
   `skills/00-all-in-one/references/ALL-SKILLS-FULL-TEXT.md`
5. المصدر الأصلي الكامل لكل ريبو موجود كـ submodule في `upstream/…`
   (نزّله بـ `git submodule update --init --recursive`).
6. **أمان:** راجع أي سكربت قبل تشغيله، وما تشغّلش كود من أي سكيل من غير ما تفهم هو بيعمل إيه.

## Routing — جدول التوجيه حسب نوع المهمة

| نوع المهمة | اقرأ السكيل دي |
|---|---|
| تصميم برنامج / تطبيق / موقع / UI / UX | **أولًا** `skills/13-premium-app-design/SKILL.md` (السكيل المدمجة المطوّرة، هادية وفخمة بمستوى عالمي) ثم المتخصصات: `skills/01-impeccable/.claude/skills/impeccable/SKILL.md` و `skills/04-ui-ux-pro-max/.claude/skills/ui-ux-pro-max/SKILL.md` و `skills/03-hallmark/skills/hallmark/SKILL.md` |
| هوية بصرية / Brand / Design System / Slides / Banner | `skills/13-premium-app-design/SKILL.md` أولًا، ثم `skills/04-ui-ux-pro-max/.claude/skills/brand/SKILL.md` ، `.../design-system/SKILL.md` ، `.../design/SKILL.md` ، `.../slides/SKILL.md` ، `.../banner-design/SKILL.md` ، `.../ui-styling/SKILL.md` (كلها تحت `skills/04-ui-ux-pro-max/.claude/skills/`) |
| فيديو / مونتاج / Motion / Captions / Slideshow | `skills/05-hyperframes/skills/hyperframes/SKILL.md` ثم `skills/05-hyperframes/skills/hyperframes-cli/SKILL.md` و `skills/05-hyperframes/skills/media-use/SKILL.md` و `skills/05-hyperframes/skills/slideshow/SKILL.md` و `skills/05-hyperframes/skills/reverse-any-video/SKILL.md` |
| معمارية نظام / مخططات / Architecture | `skills/06-archify/archify/SKILL.md` |
| مراجعة أمنية / Security Audit | `skills/07-security-audit/skills/security-audit/SKILL.md` |
| منهجية تطوير: تخطيط، TDD، Debugging، Code Review، تنفيذ | `skills/09-superpowers/skills/using-superpowers/SKILL.md` ثم السكيل الفرعية المناسبة في `skills/09-superpowers/skills/` و `skills/08-matt-pocock-skills/skills/engineering/` |
| تبسيط / تقليل تعقيد / حذف زوايد | `skills/10-ponytail/skills/ponytail/SKILL.md` |
| جودة كتابة / إزالة حشو (anti-slop) | `skills/02-unslop/skills/unslop/SKILL.md` |
| ذاكرة / بحث في سياق سابق / Memory | `skills/11-claude-mem/plugin/skills/mem-search/SKILL.md` و `skills/11-claude-mem/plugin/skills/how-it-works/SKILL.md` و `skills/11-claude-mem/plugin/skills/smart-explore/SKILL.md` |
| اكتشاف أو تثبيت سكيلات جديدة | `skills/12-find-skills/skills/find-skills/SKILL.md` |
| أي حاجة تانية / مش متأكد | اقرأ فهرس كل السكيلات تحت، أو النص الكامل في `skills/00-all-in-one/references/ALL-SKILLS-FULL-TEXT.md` |

## المصادر الـ13

| # | الاسم | المجال | المصدر | Commit مثبت | الترخيص | SKILL.md | المسار |
|---|---|---|---|---|---|---|---|
| 1 | Impeccable | تصميم واجهات وتجربة استخدام احترافية / UI-UX design | [pbakaus/impeccable](https://github.com/pbakaus/impeccable) | `cd6468b3fa29` | Apache-2.0 | 26 | `skills/01-impeccable/` |
| 2 | Unslop | تنقية الكتابة والتصميم من الحشو / anti-slop writing & design | [heydamir/unslop](https://github.com/heydamir/unslop) | `7b01aa91a3f0` | CC-BY-4.0 | 1 | `skills/02-unslop/` |
| 3 | Hallmark | هوية بصرية وتصميم مميز / distinctive visual design | [Nutlope/hallmark](https://github.com/Nutlope/hallmark) | `04977e15f3df` | MIT | 1 | `skills/03-hallmark/` |
| 4 | UI UX Pro Max | UI/UX, brand, design-system, slides, banners | [nextlevelbuilder/ui-ux-pro-max-skill](https://github.com/nextlevelbuilder/ui-ux-pro-max-skill) | `80b938ed4c82` | MIT | 13 | `skills/04-ui-ux-pro-max/` |
| 5 | HyperFrames | فيديو ومونتاج وحركة / video, montage, motion, captions | [heygen-com/hyperframes](https://github.com/heygen-com/hyperframes) | `7b25325ba865` | Apache-2.0 | 30 | `skills/05-hyperframes/` |
| 6 | Archify | معمارية أنظمة ومخططات / architecture & diagrams | [tt-a1i/archify](https://github.com/tt-a1i/archify) | `35b223035dc0` | Apache-2.0 (with MIT parts) | 6 | `skills/06-archify/` |
| 7 | Security Audit | مراجعة أمنية / security audit | [cloudflare/security-audit-skill](https://github.com/cloudflare/security-audit-skill) | `ff8913ca9000` | MIT | 2 | `skills/07-security-audit/` |
| 8 | Matt Pocock Skills | هندسة برمجيات عملية / engineering workflow, TDD, triage | [mattpocock/skills](https://github.com/mattpocock/skills) | `6634aff3416b` | MIT | 39 | `skills/08-matt-pocock-skills/` |
| 9 | Superpowers | منهجية تطوير كاملة / brainstorming, plans, debugging, verification | [obra/superpowers](https://github.com/obra/superpowers) | `522986dabe61` | MIT | 15 | `skills/09-superpowers/` |
| 10 | Ponytail | بساطة وتقليل التعقيد / simplicity, anti-overengineering | [DietrichGebert/ponytail](https://github.com/DietrichGebert/ponytail) | `c01848810e99` | MIT | 14 | `skills/10-ponytail/` |
| 11 | claude-mem | ذاكرة واسترجاع سياق / memory & context search | [thedotmack/claude-mem](https://github.com/thedotmack/claude-mem) | `6a014869eb02` | Apache-2.0 | 56 | `skills/11-claude-mem/` |
| 12 | find-skills | اكتشاف وتثبيت سكيلات / skill discovery & installation | [vercel-labs/skills](https://github.com/vercel-labs/skills) | `fbf1a44bbc4b` | MIT | 5 | `skills/12-find-skills/` |
| 13 | Premium App Design | تصميم برامج وواجهات هادئ فخم بمستوى عالمي، مدمجة ومطوّرة / calm premium app & UI design (merged & enhanced v2) | user-provided zip | — | MIT | 1 | `skills/13-premium-app-design/` |

## فهرس كل السكيلات الفريدة (185 من أصل 209 ملف SKILL.md)

| Skill | Source | Path |
|---|---|---|
| impeccable | Impeccable | `skills/01-impeccable/.agent/skills/impeccable/SKILL.md` |
| impeccable | Impeccable | `skills/01-impeccable/.agents/skills/impeccable/SKILL.md` |
| impeccable | Impeccable | `skills/01-impeccable/.claude/skills/impeccable/SKILL.md` |
| impeccable | Impeccable | `skills/01-impeccable/.cursor/skills/impeccable/SKILL.md` |
| impeccable | Impeccable | `skills/01-impeccable/.devin/skills/impeccable/SKILL.md` |
| impeccable | Impeccable | `skills/01-impeccable/.dsh/skills/impeccable/SKILL.md` |
| impeccable | Impeccable | `skills/01-impeccable/.gemini/skills/impeccable/SKILL.md` |
| impeccable | Impeccable | `skills/01-impeccable/.github/skills/impeccable/SKILL.md` |
| impeccable | Impeccable | `skills/01-impeccable/.hermes/skills/impeccable/SKILL.md` |
| impeccable | Impeccable | `skills/01-impeccable/.kiro/skills/impeccable/SKILL.md` |
| impeccable | Impeccable | `skills/01-impeccable/.omp/skills/impeccable/SKILL.md` |
| impeccable | Impeccable | `skills/01-impeccable/.opencode/skills/impeccable/SKILL.md` |
| impeccable | Impeccable | `skills/01-impeccable/.pi/skills/impeccable/SKILL.md` |
| impeccable | Impeccable | `skills/01-impeccable/.qoder/skills/impeccable/SKILL.md` |
| impeccable | Impeccable | `skills/01-impeccable/.rovodev/skills/impeccable/SKILL.md` |
| impeccable | Impeccable | `skills/01-impeccable/.trae-cn/skills/impeccable/SKILL.md` |
| impeccable | Impeccable | `skills/01-impeccable/.trae/skills/impeccable/SKILL.md` |
| impeccable | Impeccable | `skills/01-impeccable/.veto/skills/impeccable/SKILL.md` |
| impeccable | Impeccable | `skills/01-impeccable/.vibe/skills/impeccable/SKILL.md` |
| impeccable | Impeccable | `skills/01-impeccable/cursor-plugin/skills/impeccable/SKILL.md` |
| impeccable | Impeccable | `skills/01-impeccable/plugin/skills/impeccable/SKILL.md` |
| impeccable | Impeccable | `skills/01-impeccable/tests/oracle/workspaces/ctx-pin/.agents/skills/impeccable/SKILL.md` |
| audit | Impeccable | `skills/01-impeccable/tests/oracle/workspaces/ctx-pin/.claude/skills/audit/SKILL.md` |
| impeccable | Impeccable | `skills/01-impeccable/workspace/custom-skills/impeccable/SKILL.md` |
| unslop | Unslop | `skills/02-unslop/skills/unslop/SKILL.md` |
| hallmark | Hallmark | `skills/03-hallmark/skills/hallmark/SKILL.md` |
| banner-design | UI UX Pro Max | `skills/04-ui-ux-pro-max/.claude/skills/banner-design/SKILL.md` |
| brand | UI UX Pro Max | `skills/04-ui-ux-pro-max/.claude/skills/brand/SKILL.md` |
| design-system | UI UX Pro Max | `skills/04-ui-ux-pro-max/.claude/skills/design-system/SKILL.md` |
| design | UI UX Pro Max | `skills/04-ui-ux-pro-max/.claude/skills/design/SKILL.md` |
| slides | UI UX Pro Max | `skills/04-ui-ux-pro-max/.claude/skills/slides/SKILL.md` |
| ui-styling | UI UX Pro Max | `skills/04-ui-ux-pro-max/.claude/skills/ui-styling/SKILL.md` |
| ui-ux-pro-max | UI UX Pro Max | `skills/04-ui-ux-pro-max/.claude/skills/ui-ux-pro-max/SKILL.md` |
| captions-overlay | HyperFrames | `skills/05-hyperframes/.agents/skills/captions-overlay/SKILL.md` |
| changelog-video | HyperFrames | `skills/05-hyperframes/.agents/skills/changelog-video/SKILL.md` |
| cut-the-curve | HyperFrames | `skills/05-hyperframes/.agents/skills/cut-the-curve/SKILL.md` |
| motion-doctrine | HyperFrames | `skills/05-hyperframes/.agents/skills/motion-doctrine/SKILL.md` |
| oversized-cursor | HyperFrames | `skills/05-hyperframes/.agents/skills/oversized-cursor/SKILL.md` |
| seam-craft | HyperFrames | `skills/05-hyperframes/.agents/skills/seam-craft/SKILL.md` |
| canopy-part-title | HyperFrames | `skills/05-hyperframes/registry/blocks/canopy-part-title/SKILL.md` |
| code-slice-hero | HyperFrames | `skills/05-hyperframes/registry/blocks/code-slice-hero/SKILL.md` |
| cuboid-carousel | HyperFrames | `skills/05-hyperframes/registry/blocks/cuboid-carousel/SKILL.md` |
| frost-sequence-camera-orbit | HyperFrames | `skills/05-hyperframes/registry/blocks/frost-sequence-camera-orbit/SKILL.md` |
| glass-shard-title | HyperFrames | `skills/05-hyperframes/registry/blocks/glass-shard-title/SKILL.md` |
| orbit-card | HyperFrames | `skills/05-hyperframes/registry/blocks/orbit-card/SKILL.md` |
| wireframe-portal-title | HyperFrames | `skills/05-hyperframes/registry/blocks/wireframe-portal-title/SKILL.md` |
| registry-pinned-command | HyperFrames | `skills/05-hyperframes/scripts/fixtures/registry-pinned-command/SKILL.md` |
| agent-wrapped | HyperFrames | `skills/05-hyperframes/skills/community/agent-wrapped/SKILL.md` |
| figma | HyperFrames | `skills/05-hyperframes/skills/figma/SKILL.md` |
| hyperframes-cli | HyperFrames | `skills/05-hyperframes/skills/hyperframes-cli/SKILL.md` |
| hyperframes-registry | HyperFrames | `skills/05-hyperframes/skills/hyperframes-registry/SKILL.md` |
| hyperframes | HyperFrames | `skills/05-hyperframes/skills/hyperframes/SKILL.md` |
| media-use | HyperFrames | `skills/05-hyperframes/skills/media-use/SKILL.md` |
| remotion-to-hyperframes | HyperFrames | `skills/05-hyperframes/skills/remotion-to-hyperframes/SKILL.md` |
| reverse-any-video | HyperFrames | `skills/05-hyperframes/skills/reverse-any-video/SKILL.md` |
| slideshow | HyperFrames | `skills/05-hyperframes/skills/slideshow/SKILL.md` |
| style-sampling | HyperFrames | `skills/05-hyperframes/skills/style-sampling/SKILL.md` |
| archify-review | Archify | `skills/06-archify/.agents/skills/archify-review/SKILL.md` |
| archify-tuning | Archify | `skills/06-archify/.agents/skills/archify-tuning/SKILL.md` |
| simplify-codebase | Archify | `skills/06-archify/.agents/skills/simplify-codebase/SKILL.md` |
| test-value | Archify | `skills/06-archify/.agents/skills/test-value/SKILL.md` |
| archify-pr | Archify | `skills/06-archify/archify-pr/SKILL.md` |
| archify | Archify | `skills/06-archify/archify/SKILL.md` |
| security-audit | Security Audit | `skills/07-security-audit/bench/audit-variants/lean/SKILL.md` |
| security-audit | Security Audit | `skills/07-security-audit/skills/security-audit/SKILL.md` |
| ask-matt | Matt Pocock Skills | `skills/08-matt-pocock-skills/skills/engineering/ask-matt/SKILL.md` |
| code-review | Matt Pocock Skills | `skills/08-matt-pocock-skills/skills/engineering/code-review/SKILL.md` |
| codebase-design | Matt Pocock Skills | `skills/08-matt-pocock-skills/skills/engineering/codebase-design/SKILL.md` |
| diagnosing-bugs | Matt Pocock Skills | `skills/08-matt-pocock-skills/skills/engineering/diagnosing-bugs/SKILL.md` |
| domain-modeling | Matt Pocock Skills | `skills/08-matt-pocock-skills/skills/engineering/domain-modeling/SKILL.md` |
| grill-with-docs | Matt Pocock Skills | `skills/08-matt-pocock-skills/skills/engineering/grill-with-docs/SKILL.md` |
| implement-spec | Matt Pocock Skills | `skills/08-matt-pocock-skills/skills/engineering/implement-spec/SKILL.md` |
| implement | Matt Pocock Skills | `skills/08-matt-pocock-skills/skills/engineering/implement/SKILL.md` |
| improve-codebase-architecture | Matt Pocock Skills | `skills/08-matt-pocock-skills/skills/engineering/improve-codebase-architecture/SKILL.md` |
| pr | Matt Pocock Skills | `skills/08-matt-pocock-skills/skills/engineering/pr/SKILL.md` |
| prototype | Matt Pocock Skills | `skills/08-matt-pocock-skills/skills/engineering/prototype/SKILL.md` |
| research | Matt Pocock Skills | `skills/08-matt-pocock-skills/skills/engineering/research/SKILL.md` |
| retro | Matt Pocock Skills | `skills/08-matt-pocock-skills/skills/engineering/retro/SKILL.md` |
| setup-matt-pocock-skills | Matt Pocock Skills | `skills/08-matt-pocock-skills/skills/engineering/setup-matt-pocock-skills/SKILL.md` |
| tdd | Matt Pocock Skills | `skills/08-matt-pocock-skills/skills/engineering/tdd/SKILL.md` |
| to-spec | Matt Pocock Skills | `skills/08-matt-pocock-skills/skills/engineering/to-spec/SKILL.md` |
| to-tickets | Matt Pocock Skills | `skills/08-matt-pocock-skills/skills/engineering/to-tickets/SKILL.md` |
| triage | Matt Pocock Skills | `skills/08-matt-pocock-skills/skills/engineering/triage/SKILL.md` |
| wayfinder | Matt Pocock Skills | `skills/08-matt-pocock-skills/skills/engineering/wayfinder/SKILL.md` |
| wizard | Matt Pocock Skills | `skills/08-matt-pocock-skills/skills/engineering/wizard/SKILL.md` |
| claude-handoff | Matt Pocock Skills | `skills/08-matt-pocock-skills/skills/in-progress/claude-handoff/SKILL.md` |
| ea | Matt Pocock Skills | `skills/08-matt-pocock-skills/skills/in-progress/ea/SKILL.md` |
| loop-me | Matt Pocock Skills | `skills/08-matt-pocock-skills/skills/in-progress/loop-me/SKILL.md` |
| perfect-docs | Matt Pocock Skills | `skills/08-matt-pocock-skills/skills/in-progress/perfect-docs/SKILL.md` |
| setup-ts-deep-modules | Matt Pocock Skills | `skills/08-matt-pocock-skills/skills/in-progress/setup-ts-deep-modules/SKILL.md` |
| software-factory | Matt Pocock Skills | `skills/08-matt-pocock-skills/skills/in-progress/software-factory/SKILL.md` |
| writing-beats | Matt Pocock Skills | `skills/08-matt-pocock-skills/skills/in-progress/writing-beats/SKILL.md` |
| writing-fragments | Matt Pocock Skills | `skills/08-matt-pocock-skills/skills/in-progress/writing-fragments/SKILL.md` |
| writing-shape | Matt Pocock Skills | `skills/08-matt-pocock-skills/skills/in-progress/writing-shape/SKILL.md` |
| git-guardrails-claude-code | Matt Pocock Skills | `skills/08-matt-pocock-skills/skills/misc/git-guardrails-claude-code/SKILL.md` |
| migrate-to-shoehorn | Matt Pocock Skills | `skills/08-matt-pocock-skills/skills/misc/migrate-to-shoehorn/SKILL.md` |
| scaffold-exercises | Matt Pocock Skills | `skills/08-matt-pocock-skills/skills/misc/scaffold-exercises/SKILL.md` |
| grill-me | Matt Pocock Skills | `skills/08-matt-pocock-skills/skills/productivity/grill-me/SKILL.md` |
| grilling | Matt Pocock Skills | `skills/08-matt-pocock-skills/skills/productivity/grilling/SKILL.md` |
| handoff | Matt Pocock Skills | `skills/08-matt-pocock-skills/skills/productivity/handoff/SKILL.md` |
| teach | Matt Pocock Skills | `skills/08-matt-pocock-skills/skills/productivity/teach/SKILL.md` |
| to-questionnaire | Matt Pocock Skills | `skills/08-matt-pocock-skills/skills/productivity/to-questionnaire/SKILL.md` |
| wait-what | Matt Pocock Skills | `skills/08-matt-pocock-skills/skills/productivity/wait-what/SKILL.md` |
| writing-for-agents | Matt Pocock Skills | `skills/08-matt-pocock-skills/skills/productivity/writing-for-agents/SKILL.md` |
| brainstorming | Superpowers | `skills/09-superpowers/skills/brainstorming/SKILL.md` |
| diagnosing-superpowers | Superpowers | `skills/09-superpowers/skills/diagnosing-superpowers/SKILL.md` |
| dispatching-parallel-agents | Superpowers | `skills/09-superpowers/skills/dispatching-parallel-agents/SKILL.md` |
| executing-plans | Superpowers | `skills/09-superpowers/skills/executing-plans/SKILL.md` |
| finishing-a-development-branch | Superpowers | `skills/09-superpowers/skills/finishing-a-development-branch/SKILL.md` |
| receiving-code-review | Superpowers | `skills/09-superpowers/skills/receiving-code-review/SKILL.md` |
| requesting-code-review | Superpowers | `skills/09-superpowers/skills/requesting-code-review/SKILL.md` |
| subagent-driven-development | Superpowers | `skills/09-superpowers/skills/subagent-driven-development/SKILL.md` |
| systematic-debugging | Superpowers | `skills/09-superpowers/skills/systematic-debugging/SKILL.md` |
| test-driven-development | Superpowers | `skills/09-superpowers/skills/test-driven-development/SKILL.md` |
| using-git-worktrees | Superpowers | `skills/09-superpowers/skills/using-git-worktrees/SKILL.md` |
| using-superpowers | Superpowers | `skills/09-superpowers/skills/using-superpowers/SKILL.md` |
| verification-before-completion | Superpowers | `skills/09-superpowers/skills/verification-before-completion/SKILL.md` |
| writing-plans | Superpowers | `skills/09-superpowers/skills/writing-plans/SKILL.md` |
| writing-skills | Superpowers | `skills/09-superpowers/skills/writing-skills/SKILL.md` |
| ponytail-audit | Ponytail | `skills/10-ponytail/.openclaw/skills/ponytail-audit/SKILL.md` |
| ponytail-debt | Ponytail | `skills/10-ponytail/.openclaw/skills/ponytail-debt/SKILL.md` |
| ponytail-gain | Ponytail | `skills/10-ponytail/.openclaw/skills/ponytail-gain/SKILL.md` |
| ponytail-help | Ponytail | `skills/10-ponytail/.openclaw/skills/ponytail-help/SKILL.md` |
| ponytail-review | Ponytail | `skills/10-ponytail/.openclaw/skills/ponytail-review/SKILL.md` |
| ponytail-task-to-pr | Ponytail | `skills/10-ponytail/.openclaw/skills/ponytail-task-to-pr/SKILL.md` |
| ponytail | Ponytail | `skills/10-ponytail/.openclaw/skills/ponytail/SKILL.md` |
| ponytail-audit | Ponytail | `skills/10-ponytail/skills/ponytail-audit/SKILL.md` |
| ponytail-debt | Ponytail | `skills/10-ponytail/skills/ponytail-debt/SKILL.md` |
| ponytail-gain | Ponytail | `skills/10-ponytail/skills/ponytail-gain/SKILL.md` |
| ponytail-help | Ponytail | `skills/10-ponytail/skills/ponytail-help/SKILL.md` |
| ponytail-review | Ponytail | `skills/10-ponytail/skills/ponytail-review/SKILL.md` |
| ponytail-task-to-pr | Ponytail | `skills/10-ponytail/skills/ponytail-task-to-pr/SKILL.md` |
| ponytail | Ponytail | `skills/10-ponytail/skills/ponytail/SKILL.md` |
| community-sweep | claude-mem | `skills/11-claude-mem/.claude/skills/community-sweep/SKILL.md` |
| 2026 | claude-mem | `skills/11-claude-mem/claude-mem-cursor/skills/2026/SKILL.md` |
| agent-cost-report | claude-mem | `skills/11-claude-mem/claude-mem-cursor/skills/agent-cost-report/SKILL.md` |
| claude-mem-install | claude-mem | `skills/11-claude-mem/claude-mem-cursor/skills/install/SKILL.md` |
| mem-search | claude-mem | `skills/11-claude-mem/claude-mem-cursor/skills/mem-search/SKILL.md` |
| host-observer | claude-mem | `skills/11-claude-mem/claude-mem-grok-bot/skills/host-observer/SKILL.md` |
| claude-mem-install | claude-mem | `skills/11-claude-mem/claude-mem-grok-bot/skills/install/SKILL.md` |
| mem-search | claude-mem | `skills/11-claude-mem/claude-mem-grok-bot/skills/mem-search/SKILL.md` |
| mem-search | claude-mem | `skills/11-claude-mem/cowork/skills/mem-search/SKILL.md` |
| mem-setup | claude-mem | `skills/11-claude-mem/cowork/skills/mem-setup/SKILL.md` |
| dashboard-chat-best-practices | claude-mem | `skills/11-claude-mem/integrations/eve/template/.agents/skills/dashboard-chat-best-practices/SKILL.md` |
| eve-chat-template-eve | claude-mem | `skills/11-claude-mem/integrations/eve/template/.agents/skills/eve-chat-template-eve/SKILL.md` |
| memory | claude-mem | `skills/11-claude-mem/integrations/goose-plugin/skills/memory/SKILL.md` |
| openclaw | claude-mem | `skills/11-claude-mem/openclaw/SKILL.md` |
| do | claude-mem | `skills/11-claude-mem/openclaw/skills/do/SKILL.md` |
| make-plan | claude-mem | `skills/11-claude-mem/openclaw/skills/make-plan/SKILL.md` |
| 2026 | claude-mem | `skills/11-claude-mem/plugin/skills/2026/SKILL.md` |
| babysit | claude-mem | `skills/11-claude-mem/plugin/skills/babysit/SKILL.md` |
| backup-setup | claude-mem | `skills/11-claude-mem/plugin/skills/backup-setup/SKILL.md` |
| build-and-release | claude-mem | `skills/11-claude-mem/plugin/skills/build-and-release/SKILL.md` |
| build | claude-mem | `skills/11-claude-mem/plugin/skills/build/SKILL.md` |
| ccs-align | claude-mem | `skills/11-claude-mem/plugin/skills/ccs-align/SKILL.md` |
| childhood | claude-mem | `skills/11-claude-mem/plugin/skills/childhood/SKILL.md` |
| cloud-sync | claude-mem | `skills/11-claude-mem/plugin/skills/cloud-sync/SKILL.md` |
| codex-setup | claude-mem | `skills/11-claude-mem/plugin/skills/codex-setup/SKILL.md` |
| design-is | claude-mem | `skills/11-claude-mem/plugin/skills/design-is/SKILL.md` |
| gbrain | claude-mem | `skills/11-claude-mem/plugin/skills/gbrain/SKILL.md` |
| handoff | claude-mem | `skills/11-claude-mem/plugin/skills/handoff/SKILL.md` |
| how-it-works | claude-mem | `skills/11-claude-mem/plugin/skills/how-it-works/SKILL.md` |
| knowledge-agent | claude-mem | `skills/11-claude-mem/plugin/skills/knowledge-agent/SKILL.md` |
| learn-codebase | claude-mem | `skills/11-claude-mem/plugin/skills/learn-codebase/SKILL.md` |
| mem-search | claude-mem | `skills/11-claude-mem/plugin/skills/mem-search/SKILL.md` |
| mode-creator | claude-mem | `skills/11-claude-mem/plugin/skills/mode-creator/SKILL.md` |
| oh-my-issues | claude-mem | `skills/11-claude-mem/plugin/skills/oh-my-issues/SKILL.md` |
| owner-goals | claude-mem | `skills/11-claude-mem/plugin/skills/owner-goals/SKILL.md` |
| pathfinder | claude-mem | `skills/11-claude-mem/plugin/skills/pathfinder/SKILL.md` |
| release | claude-mem | `skills/11-claude-mem/plugin/skills/release/SKILL.md` |
| request-progress | claude-mem | `skills/11-claude-mem/plugin/skills/request-progress/SKILL.md` |
| screenpipe | claude-mem | `skills/11-claude-mem/plugin/skills/screenpipe/SKILL.md` |
| set-mode | claude-mem | `skills/11-claude-mem/plugin/skills/set-mode/SKILL.md` |
| smart-explore | claude-mem | `skills/11-claude-mem/plugin/skills/smart-explore/SKILL.md` |
| standup | claude-mem | `skills/11-claude-mem/plugin/skills/standup/SKILL.md` |
| timeline-report | claude-mem | `skills/11-claude-mem/plugin/skills/timeline-report/SKILL.md` |
| version-bump | claude-mem | `skills/11-claude-mem/plugin/skills/version-bump/SKILL.md` |
| weekly-digests | claude-mem | `skills/11-claude-mem/plugin/skills/weekly-digests/SKILL.md` |
| what-the | claude-mem | `skills/11-claude-mem/plugin/skills/what-the/SKILL.md` |
| wowerpoint | claude-mem | `skills/11-claude-mem/plugin/skills/wowerpoint/SKILL.md` |
| pr-labeling | find-skills | `skills/12-find-skills/.automations/pr-labeling/skills/pr-labeling/SKILL.md` |
| triage | find-skills | `skills/12-find-skills/.automations/triage/skills/triage/SKILL.md` |
| triage | find-skills | `skills/12-find-skills/.vc/automations/workflows/triage/skills/triage/SKILL.md` |
| find-skills | find-skills | `skills/12-find-skills/skills/find-skills/SKILL.md` |
| premium-app-design | Premium App Design | `skills/13-premium-app-design/SKILL.md` |

## بنية الريبو

```text
SKILL.md                  <- السكيل الجامعة (ابدأ من هنا)
skills/00-all-in-one/     <- نفس السكيل الجامعة + references/ALL-SKILLS-FULL-TEXT.md (النص الكامل للكل)
skills/01-...13-.../      <- نسخ vendored مقروءة فورًا من كل مصدر (بملفاتها المساندة وترخيصها)
upstream/01-...12-.../    <- المصدر الأصلي الكامل كـ git submodules مثبتة على commits محددة
manifest.json             <- بيانات كل مصدر: رابط، commit، ترخيص، مسارات
scripts/                  <- clone-all / update-all
```

كل مصدر محتفظ بترخيصه الأصلي (موجود في فولدره). راجع `NOTICE.md`.
