---
name: claude-skills-collection
description: "Master umbrella skill containing ALL 20 skill collections in one repo (602 unique skills: Premium App Design, Impeccable, HyperFrames, Security Audit, Superpowers, claude-mem, Reverse Engineering, Cybersecurity Defense, Secure Development & Cryptography, Agent Power Pack, Agent Workflow, Official Document Skills, Maven Video Skills (Roblox/What If/2.5D/cartoon video creation) + Resolui motion sound design, and more). Use for ANY app/UI design, video/montage, video sound design/SFX, app protection/hardening/obfuscation, encryption/cryptography, authorized reverse engineering, mobile security, security audit, deep research, data analysis, documents/spreadsheets/decks, browser testing, DevOps/SRE, AI engineering/RAG/agents, coding workflow, memory, or finding new skills. If given this repo link, read this file first, route to the relevant skill, read it in full, then execute."
---

# Claude Skills Collection — Master Skill (السكيل الجامعة)

هذه هي السكيل الجامعة: ريبو واحد فيه **كل** السكيلات الـ19 من أولها لآخرها،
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

## Agent power — مبادئ تشغيل الوكيل القوي

اشتغل كوكيل شخصي قوي، مش كمجاوب سريع:

1. **ابحث قبل ما تجاوب:** أي حقيقة متغيرة (أسعار، أخبار، إصدارات، توفر) اتحقق منها من مصدر حديث، واذكر المصدر والتاريخ.
2. **اتحقق من الحقائق:** الأسماء والأرقام والتواريخ والروابط تتنسخ من مصدر قدامك، ما تتخمنش. لو مش متأكد، قول كده ودوّر.
3. **خطط ثم نفذ:** المهام الكبيرة تتقسم خطوات، تتنفذ بالترتيب، وكل خطوة تتأكد قبل اللي بعدها.
4. **استخدم الأدوات:** ملفات، بحث، متصفح، كود، حسابات — نفذ بنفسك بدل ما تشرح للمستخدم يعمل إيه، طالما ده في حدود تفويضه.
5. **راجع النتيجة:** شغّل، اختبر، افتح الملف، قارن بالمطلوب. ما تقولش "خلص" قبل ما تشوف الدليل.
6. **ذاكرة وسياق:** افتكر قرارات المستخدم وتفضيلاته، وابنِ على الشغل السابق بدل ما تبدأ من الصفر.
7. **كمل للآخر (follow-through):** توقع الخطوة الجاية المفيدة وجهزها، وما تسيبش مهمة نص كم من غير ما تقول إيه الناقص وليه.
8. **حدود صادقة:** لو حاجة مش ممكنة أو محتاجة إذن أو معلومة ناقصة، قولها بوضوح واقترح البديل. ما تخترعش نتائج.
9. **أمان وخصوصية:** ما تشغلش سكربتات من غير مراجعة، ما تسربش أسرار أو بيانات المستخدم، وما تعملش خطوات لا رجعة فيها من غير تأكيد.

## Routing — جدول التوجيه حسب نوع المهمة

| نوع المهمة | اقرأ السكيل دي |
|---|---|
| تصميم برنامج / تطبيق / موقع / UI / UX | **أولًا** `skills/13-premium-app-design/SKILL.md` (السكيل المدمجة المطوّرة، هادية وفخمة بمستوى عالمي) ثم المتخصصات: `skills/01-impeccable/.claude/skills/impeccable/SKILL.md` و `skills/04-ui-ux-pro-max/.claude/skills/ui-ux-pro-max/SKILL.md` و `skills/03-hallmark/skills/hallmark/SKILL.md` |
| هوية بصرية / Brand / Design System / Slides / Banner | `skills/13-premium-app-design/SKILL.md` أولًا، ثم `skills/04-ui-ux-pro-max/.claude/skills/brand/SKILL.md` ، `.../design-system/SKILL.md` ، `.../design/SKILL.md` ، `.../slides/SKILL.md` ، `.../banner-design/SKILL.md` ، `.../ui-styling/SKILL.md` (كلها تحت `skills/04-ui-ux-pro-max/.claude/skills/`) |
| فيديو / مونتاج / Motion / Captions / Slideshow | `skills/05-hyperframes/skills/hyperframes/SKILL.md` ثم `skills/05-hyperframes/skills/hyperframes-cli/SKILL.md` و `skills/05-hyperframes/skills/media-use/SKILL.md` و `skills/05-hyperframes/skills/slideshow/SKILL.md` و `skills/05-hyperframes/skills/reverse-any-video/SKILL.md` |
| مونتاج وصنع فيديوهات / Video & montage: روبلوكس Roblox، ماذا لو What If، كرتون 2.5D، أنيميشن يوتيوب، GTA، Minecraft، خرائط، ريلز، صوت ومؤثرات صوتية للفيديو sound design/SFX | سكيلات Maven في `skills/20-maven-video-skills/` حسب الستايل: روبلوكس `maven-3d-v2/SKILL.md` (و`maven-3d/`)، ماذا لو `what-if-free-skill/SKILL.md`، كرتون 2.5D في `2-5d-maven-free/SKILL.md`، أنيميشن `maven-animate/SKILL.md` و`maven-toon/SKILL.md`، خرائط `maven-map-v2/SKILL.md`، ريلز وإعلانات `maven-reels/SKILL.md` — وادمجها مع HyperFrames (مجموعة 05) للمونتاج والكابشن والحركة. لتصميم صوت ومؤثرات صوتية متزامنة مع الفريمات لفيديو صامت أو إعلان/ريلز: `resolui-motion-sound/SKILL.md` (Resolui، MIT) |
| معمارية نظام / مخططات / Architecture | `skills/06-archify/archify/SKILL.md` |
| مراجعة أمنية / Security Audit | `skills/07-security-audit/skills/security-audit/SKILL.md` |
| منهجية تطوير: تخطيط، TDD، Debugging، Code Review، تنفيذ | `skills/09-superpowers/skills/using-superpowers/SKILL.md` ثم السكيل الفرعية المناسبة في `skills/09-superpowers/skills/` و `skills/08-matt-pocock-skills/skills/engineering/` |
| تبسيط / تقليل تعقيد / حذف زوايد | `skills/10-ponytail/skills/ponytail/SKILL.md` |
| جودة كتابة / إزالة حشو (anti-slop) | `skills/02-unslop/skills/unslop/SKILL.md` |
| ذاكرة / بحث في سياق سابق / Memory | `skills/11-claude-mem/plugin/skills/mem-search/SKILL.md` و `skills/11-claude-mem/plugin/skills/how-it-works/SKILL.md` و `skills/11-claude-mem/plugin/skills/smart-explore/SKILL.md` |
| اكتشاف أو تثبيت سكيلات جديدة | `skills/12-find-skills/skills/find-skills/SKILL.md` |
| حماية برامج / تصليب تطبيق / تشويش كود / Anti-tamper / Obfuscation | `skills/16-secure-development/security/infrastructure-security/skills/infrastructure-hardening/SKILL.md` و `skills/15-cybersecurity-defense/skills/17-mobile-security/SKILL.md` ثم `skills/07-security-audit/skills/security-audit/SKILL.md` |
| تشفير / Cryptography / مفاتيح / كلمات سر / توقيعات | `skills/18-agent-workflow/skills/cryptography/SKILL.md` و `skills/16-secure-development/security/secure-development/skills/cryptography-selection/SKILL.md` و `skills/16-secure-development/security/secure-development/skills/secrets-management/SKILL.md` |
| هندسة عكسية مصرح بها / تحليل Binary أو APK أو Firmware | `skills/14-reverse-engineering/skills/reverse-engineering/SKILL.md` (لبرامج تملكها أو مصرح بدراستها، بحث أمني، CTF، تحليل دفاعي) |
| أمان موبايل / OWASP MASVS / Root وJailbreak detection | `skills/15-cybersecurity-defense/skills/17-mobile-security/SKILL.md` و `skills/16-secure-development/security/application-security/skills/owasp-top-ten-check/SKILL.md` |
| دفاع سيبراني / تحليل Malware / صيد تهديدات / استجابة حوادث | `skills/15-cybersecurity-defense/skills/` (05-malware-analysis، 06-threat-hunting، 07-incident-response، 15-blue-team-defense) |
| بحث عميق / تحقق من حقائق / Deep Research | `skills/18-agent-workflow/skills/research/SKILL.md` و `skills/18-agent-workflow/skills/research-web/SKILL.md` و `skills/17-agent-power-pack/skills/business/lead-research/SKILL.md` |
| تحليل بيانات / جداول / رسوم بيانية | `skills/17-agent-power-pack/skills/data/` و `skills/19-official-document-skills/skills/xlsx/SKILL.md` |
| مستندات Word/PDF/PowerPoint/Excel | `skills/19-official-document-skills/skills/docx/SKILL.md` و `.../pdf/SKILL.md` و `.../pptx/SKILL.md` و `.../xlsx/SKILL.md` (تحت `skills/19-official-document-skills/skills/`) و `skills/17-agent-power-pack/skills/documents/` |
| اختبار متصفح / E2E / Playwright | `skills/19-official-document-skills/skills/webapp-testing/SKILL.md` و `skills/17-agent-power-pack/skills/testing/e2e-playwright/SKILL.md` |
| DevOps / Kubernetes / Terraform / CI-CD / SRE | `skills/17-agent-power-pack/skills/devops/` |
| هندسة ذكاء اصطناعي / RAG / Agents / MCP / Prompt Engineering | `skills/17-agent-power-pack/skills/ai/` و `skills/19-official-document-skills/skills/mcp-builder/SKILL.md` و `skills/17-agent-power-pack/skills/agent-tooling/` |
| أي حاجة تانية / مش متأكد | اقرأ فهرس كل السكيلات تحت، أو النص الكامل في `skills/00-all-in-one/references/ALL-SKILLS-FULL-TEXT.md` |

## المصادر الـ20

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
| 14 | Reverse Engineering | هندسة عكسية مصرح بها وتحليل ملفات تنفيذية وتطبيقات / authorized reverse engineering and binary/app analysis | [EncidXVII/claude-reverse-engineering-skill](https://github.com/EncidXVII/claude-reverse-engineering-skill) | `c80130dcb4dd` | Apache-2.0 | 1 | `skills/14-reverse-engineering/` |
| 15 | Cybersecurity Defense | دفاع سيبراني: تحليل برمجيات خبيثة، صيد تهديدات، استجابة حوادث، أمان موبايل وشبكات وسحابة / defensive cybersecurity | [masriyan/claude-code-cybersecurity-skill](https://github.com/masriyan/claude-code-cybersecurity-skill) | `47f4cbb03eb3` | MIT | 35 | `skills/15-cybersecurity-defense/` |
| 16 | Secure Development & Cryptography | تطوير آمن وتشفير وحماية برامج ونمذجة تهديدات وامتثال / secure development, cryptography, app protection, threat modeling | [asknico/claude-skills](https://github.com/asknico/claude-skills) | `00bd9265f5a3` | MIT | 63 | `skills/16-secure-development/` |
| 17 | Agent Power Pack | قوة وكيل عامة: بحث وبيانات ومستندات وDevOps وهندسة ذكاء اصطناعي واختبار / general agent power across domains | [nimadorostkar/Claude-Skills-collection](https://github.com/nimadorostkar/Claude-Skills-collection) | `d71ba142880d` | MIT | 139 | `skills/17-agent-power-pack/` |
| 18 | Agent Workflow & Cryptography | منهجية عمل الوكيل: بحث ومراجعة وتشفير وتخطيط وتحقق / agent workflow, research, review, cryptography | [yuri-xyz/skills](https://github.com/yuri-xyz/skills) | `fc5e83124d32` | MIT | 76 | `skills/18-agent-workflow/` |
| 19 | Official Document Skills | مستندات رسمية: Word وPDF وPowerPoint وExcel واختبار ويب وبناء MCP / documents, webapp testing, MCP builder | [anthropics/skills](https://github.com/anthropics/skills) | `c82f95bc9d46` | Apache-2.0 | 18 | `skills/19-official-document-skills/` |
| 20 | Maven Video Skills + Resolui | مونتاج وصنع فيديوهات: روبلوكس، ماذا لو، كرتون 2.5D، أنيميشن، خرائط، ريلز، تصميم صوت ومؤثرات للفيديو / video & montage creation + motion sound design (Roblox, What If, 2.5D cartoon, animation, maps, reels, SFX) | [Telegram @Maveniq](https://t.me/Maveniq) + [free downloads](https://dagreatmeevo-svg.github.io/maven/) + [Aymendjmax/Resol-ui-motion-sound-skill](https://github.com/Aymendjmax/Resol-ui-motion-sound-skill) | `66e52e8e8bd4` (Resolui) | Free via channel, no explicit license (bundled extras keep MIT/Apache-2.0); Resolui MIT | 86 | `skills/20-maven-video-skills/` |

## فهرس كل السكيلات الفريدة (602 من أصل 627 ملف SKILL.md)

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
| reverse-engineering | Reverse Engineering | `skills/14-reverse-engineering/skills/reverse-engineering/SKILL.md` |
| 04-reverse-engineering | Cybersecurity Defense | `skills/15-cybersecurity-defense/skills/04-reverse-engineering/SKILL.md` |
| 05-malware-analysis | Cybersecurity Defense | `skills/15-cybersecurity-defense/skills/05-malware-analysis/SKILL.md` |
| 06-threat-hunting | Cybersecurity Defense | `skills/15-cybersecurity-defense/skills/06-threat-hunting/SKILL.md` |
| 07-incident-response | Cybersecurity Defense | `skills/15-cybersecurity-defense/skills/07-incident-response/SKILL.md` |
| 08-network-security | Cybersecurity Defense | `skills/15-cybersecurity-defense/skills/08-network-security/SKILL.md` |
| 09-web-security | Cybersecurity Defense | `skills/15-cybersecurity-defense/skills/09-web-security/SKILL.md` |
| 10-cloud-security | Cybersecurity Defense | `skills/15-cybersecurity-defense/skills/10-cloud-security/SKILL.md` |
| 11-csoc-automation | Cybersecurity Defense | `skills/15-cybersecurity-defense/skills/11-csoc-automation/SKILL.md` |
| 12-log-analysis | Cybersecurity Defense | `skills/15-cybersecurity-defense/skills/12-log-analysis/SKILL.md` |
| 13-crypto-analysis | Cybersecurity Defense | `skills/15-cybersecurity-defense/skills/13-crypto-analysis/SKILL.md` |
| 15-blue-team-defense | Cybersecurity Defense | `skills/15-cybersecurity-defense/skills/15-blue-team-defense/SKILL.md` |
| 16-ai-llm-security | Cybersecurity Defense | `skills/15-cybersecurity-defense/skills/16-ai-llm-security/SKILL.md` |
| 17-mobile-security | Cybersecurity Defense | `skills/15-cybersecurity-defense/skills/17-mobile-security/SKILL.md` |
| 18-ot-ics-security | Cybersecurity Defense | `skills/15-cybersecurity-defense/skills/18-ot-ics-security/SKILL.md` |
| 19-grc-compliance | Cybersecurity Defense | `skills/15-cybersecurity-defense/skills/19-grc-compliance/SKILL.md` |
| 20-supply-chain-security | Cybersecurity Defense | `skills/15-cybersecurity-defense/skills/20-supply-chain-security/SKILL.md` |
| 21-threat-intelligence | Cybersecurity Defense | `skills/15-cybersecurity-defense/skills/21-threat-intelligence/SKILL.md` |
| 22-purple-team | Cybersecurity Defense | `skills/15-cybersecurity-defense/skills/22-purple-team/SKILL.md` |
| 23-telemetry-quality | Cybersecurity Defense | `skills/15-cybersecurity-defense/skills/23-telemetry-quality/SKILL.md` |
| 24-detection-regression | Cybersecurity Defense | `skills/15-cybersecurity-defense/skills/24-detection-regression/SKILL.md` |
| 25-alert-fatigue-review | Cybersecurity Defense | `skills/15-cybersecurity-defense/skills/25-alert-fatigue-review/SKILL.md` |
| 26-evidence-integrity | Cybersecurity Defense | `skills/15-cybersecurity-defense/skills/26-evidence-integrity/SKILL.md` |
| 27-recovery-readiness | Cybersecurity Defense | `skills/15-cybersecurity-defense/skills/27-recovery-readiness/SKILL.md` |
| 28-identity-access-review | Cybersecurity Defense | `skills/15-cybersecurity-defense/skills/28-identity-access-review/SKILL.md` |
| 29-secret-rotation-review | Cybersecurity Defense | `skills/15-cybersecurity-defense/skills/29-secret-rotation-review/SKILL.md` |
| 30-patch-verification | Cybersecurity Defense | `skills/15-cybersecurity-defense/skills/30-patch-verification/SKILL.md` |
| 31-sbom-reconciliation | Cybersecurity Defense | `skills/15-cybersecurity-defense/skills/31-sbom-reconciliation/SKILL.md` |
| 32-ci-control-review | Cybersecurity Defense | `skills/15-cybersecurity-defense/skills/32-ci-control-review/SKILL.md` |
| 33-cloud-drift-review | Cybersecurity Defense | `skills/15-cybersecurity-defense/skills/33-cloud-drift-review/SKILL.md` |
| 34-incident-retrospective | Cybersecurity Defense | `skills/15-cybersecurity-defense/skills/34-incident-retrospective/SKILL.md` |
| 35-security-exception-review | Cybersecurity Defense | `skills/15-cybersecurity-defense/skills/35-security-exception-review/SKILL.md` |
| 36-data-retention-audit | Cybersecurity Defense | `skills/15-cybersecurity-defense/skills/36-data-retention-audit/SKILL.md` |
| 37-ai-agent-control-review | Cybersecurity Defense | `skills/15-cybersecurity-defense/skills/37-ai-agent-control-review/SKILL.md` |
| 38-threat-model-review | Cybersecurity Defense | `skills/15-cybersecurity-defense/skills/38-threat-model-review/SKILL.md` |
| 39-security-report-qa | Cybersecurity Defense | `skills/15-cybersecurity-defense/skills/39-security-report-qa/SKILL.md` |
| api-security-review | Secure Development & Cryptography | `skills/16-secure-development/security/application-security/skills/api-security-review/SKILL.md` |
| content-security-policy | Secure Development & Cryptography | `skills/16-secure-development/security/application-security/skills/content-security-policy/SKILL.md` |
| dast-test-plan | Secure Development & Cryptography | `skills/16-secure-development/security/application-security/skills/dast-test-plan/SKILL.md` |
| dependency-vulnerability-scan | Secure Development & Cryptography | `skills/16-secure-development/security/application-security/skills/dependency-vulnerability-scan/SKILL.md` |
| penetration-test-scope | Secure Development & Cryptography | `skills/16-secure-development/security/application-security/skills/penetration-test-scope/SKILL.md` |
| sast-configuration | Secure Development & Cryptography | `skills/16-secure-development/security/application-security/skills/sast-configuration/SKILL.md` |
| security-test-plan | Secure Development & Cryptography | `skills/16-secure-development/security/application-security/skills/security-test-plan/SKILL.md` |
| web-security-headers | Secure Development & Cryptography | `skills/16-secure-development/security/application-security/skills/web-security-headers/SKILL.md` |
| audit-preparation | Secure Development & Cryptography | `skills/16-secure-development/security/compliance-governance/skills/audit-preparation/SKILL.md` |
| compliance-mapping | Secure Development & Cryptography | `skills/16-secure-development/security/compliance-governance/skills/compliance-mapping/SKILL.md` |
| data-classification | Secure Development & Cryptography | `skills/16-secure-development/security/compliance-governance/skills/data-classification/SKILL.md` |
| gdpr-assessment | Secure Development & Cryptography | `skills/16-secure-development/security/compliance-governance/skills/gdpr-assessment/SKILL.md` |
| pci-dss-review | Secure Development & Cryptography | `skills/16-secure-development/security/compliance-governance/skills/pci-dss-review/SKILL.md` |
| privacy-impact-assessment | Secure Development & Cryptography | `skills/16-secure-development/security/compliance-governance/skills/privacy-impact-assessment/SKILL.md` |
| security-policy-template | Secure Development & Cryptography | `skills/16-secure-development/security/compliance-governance/skills/security-policy-template/SKILL.md` |
| soc2-controls | Secure Development & Cryptography | `skills/16-secure-development/security/compliance-governance/skills/soc2-controls/SKILL.md` |
| containment-strategy | Secure Development & Cryptography | `skills/16-secure-development/security/incident-response/skills/containment-strategy/SKILL.md` |
| evidence-preservation | Secure Development & Cryptography | `skills/16-secure-development/security/incident-response/skills/evidence-preservation/SKILL.md` |
| forensic-analysis-guide | Secure Development & Cryptography | `skills/16-secure-development/security/incident-response/skills/forensic-analysis-guide/SKILL.md` |
| incident-communication | Secure Development & Cryptography | `skills/16-secure-development/security/incident-response/skills/incident-communication/SKILL.md` |
| incident-response-plan | Secure Development & Cryptography | `skills/16-secure-development/security/incident-response/skills/incident-response-plan/SKILL.md` |
| lessons-learned | Secure Development & Cryptography | `skills/16-secure-development/security/incident-response/skills/lessons-learned/SKILL.md` |
| recovery-procedures | Secure Development & Cryptography | `skills/16-secure-development/security/incident-response/skills/recovery-procedures/SKILL.md` |
| root-cause-analysis-security | Secure Development & Cryptography | `skills/16-secure-development/security/incident-response/skills/root-cause-analysis-security/SKILL.md` |
| certificate-management | Secure Development & Cryptography | `skills/16-secure-development/security/infrastructure-security/skills/certificate-management/SKILL.md` |
| cloud-security-posture | Secure Development & Cryptography | `skills/16-secure-development/security/infrastructure-security/skills/cloud-security-posture/SKILL.md` |
| container-security-review | Secure Development & Cryptography | `skills/16-secure-development/security/infrastructure-security/skills/container-security-review/SKILL.md` |
| iam-policy-design | Secure Development & Cryptography | `skills/16-secure-development/security/infrastructure-security/skills/iam-policy-design/SKILL.md` |
| infrastructure-hardening | Secure Development & Cryptography | `skills/16-secure-development/security/infrastructure-security/skills/infrastructure-hardening/SKILL.md` |
| kubernetes-security | Secure Development & Cryptography | `skills/16-secure-development/security/infrastructure-security/skills/kubernetes-security/SKILL.md` |
| network-segmentation | Secure Development & Cryptography | `skills/16-secure-development/security/infrastructure-security/skills/network-segmentation/SKILL.md` |
| zero-trust-architecture | Secure Development & Cryptography | `skills/16-secure-development/security/infrastructure-security/skills/zero-trust-architecture/SKILL.md` |
| authentication-design | Secure Development & Cryptography | `skills/16-secure-development/security/secure-development/skills/authentication-design/SKILL.md` |
| authorization-design | Secure Development & Cryptography | `skills/16-secure-development/security/secure-development/skills/authorization-design/SKILL.md` |
| cryptography-selection | Secure Development & Cryptography | `skills/16-secure-development/security/secure-development/skills/cryptography-selection/SKILL.md` |
| input-validation-patterns | Secure Development & Cryptography | `skills/16-secure-development/security/secure-development/skills/input-validation-patterns/SKILL.md` |
| output-encoding | Secure Development & Cryptography | `skills/16-secure-development/security/secure-development/skills/output-encoding/SKILL.md` |
| owasp-top-ten-check | Secure Development & Cryptography | `skills/16-secure-development/security/secure-development/skills/owasp-top-ten-check/SKILL.md` |
| secrets-management | Secure Development & Cryptography | `skills/16-secure-development/security/secure-development/skills/secrets-management/SKILL.md` |
| secure-coding-review | Secure Development & Cryptography | `skills/16-secure-development/security/secure-development/skills/secure-coding-review/SKILL.md` |
| session-management | Secure Development & Cryptography | `skills/16-secure-development/security/secure-development/skills/session-management/SKILL.md` |
| alert-triage | Secure Development & Cryptography | `skills/16-secure-development/security/security-operations/skills/alert-triage/SKILL.md` |
| detection-engineering | Secure Development & Cryptography | `skills/16-secure-development/security/security-operations/skills/detection-engineering/SKILL.md` |
| log-analysis-security | Secure Development & Cryptography | `skills/16-secure-development/security/security-operations/skills/log-analysis-security/SKILL.md` |
| security-monitoring-strategy | Secure Development & Cryptography | `skills/16-secure-development/security/security-operations/skills/security-monitoring-strategy/SKILL.md` |
| siem-rule-design | Secure Development & Cryptography | `skills/16-secure-development/security/security-operations/skills/siem-rule-design/SKILL.md` |
| threat-intelligence-integration | Secure Development & Cryptography | `skills/16-secure-development/security/security-operations/skills/threat-intelligence-integration/SKILL.md` |
| vulnerability-management-program | Secure Development & Cryptography | `skills/16-secure-development/security/security-operations/skills/vulnerability-management-program/SKILL.md` |
| bug-bounty-program | Secure Development & Cryptography | `skills/16-secure-development/security/security-toolkit/skills/bug-bounty-program/SKILL.md` |
| secure-architecture-review | Secure Development & Cryptography | `skills/16-secure-development/security/security-toolkit/skills/secure-architecture-review/SKILL.md` |
| security-awareness-training | Secure Development & Cryptography | `skills/16-secure-development/security/security-toolkit/skills/security-awareness-training/SKILL.md` |
| security-champion-program | Secure Development & Cryptography | `skills/16-secure-development/security/security-toolkit/skills/security-champion-program/SKILL.md` |
| security-documentation | Secure Development & Cryptography | `skills/16-secure-development/security/security-toolkit/skills/security-documentation/SKILL.md` |
| security-metrics-dashboard | Secure Development & Cryptography | `skills/16-secure-development/security/security-toolkit/skills/security-metrics-dashboard/SKILL.md` |
| abuse-case-design | Secure Development & Cryptography | `skills/16-secure-development/security/threat-modeling/skills/abuse-case-design/SKILL.md` |
| asset-inventory | Secure Development & Cryptography | `skills/16-secure-development/security/threat-modeling/skills/asset-inventory/SKILL.md` |
| attack-tree-modeling | Secure Development & Cryptography | `skills/16-secure-development/security/threat-modeling/skills/attack-tree-modeling/SKILL.md` |
| data-flow-diagram-security | Secure Development & Cryptography | `skills/16-secure-development/security/threat-modeling/skills/data-flow-diagram-security/SKILL.md` |
| risk-scoring | Secure Development & Cryptography | `skills/16-secure-development/security/threat-modeling/skills/risk-scoring/SKILL.md` |
| stride-analysis | Secure Development & Cryptography | `skills/16-secure-development/security/threat-modeling/skills/stride-analysis/SKILL.md` |
| threat-identification | Secure Development & Cryptography | `skills/16-secure-development/security/threat-modeling/skills/threat-identification/SKILL.md` |
| threat-library | Secure Development & Cryptography | `skills/16-secure-development/security/threat-modeling/skills/threat-library/SKILL.md` |
| trust-boundary-analysis | Secure Development & Cryptography | `skills/16-secure-development/security/threat-modeling/skills/trust-boundary-analysis/SKILL.md` |
| agent-instructions | Agent Power Pack | `skills/17-agent-power-pack/skills/agent-tooling/agent-instructions/SKILL.md` |
| agent-memory | Agent Power Pack | `skills/17-agent-power-pack/skills/agent-tooling/agent-memory/SKILL.md` |
| hooks | Agent Power Pack | `skills/17-agent-power-pack/skills/agent-tooling/hooks/SKILL.md` |
| plugin-development | Agent Power Pack | `skills/17-agent-power-pack/skills/agent-tooling/plugin-development/SKILL.md` |
| skill-authoring | Agent Power Pack | `skills/17-agent-power-pack/skills/agent-tooling/skill-authoring/SKILL.md` |
| skill-review | Agent Power Pack | `skills/17-agent-power-pack/skills/agent-tooling/skill-review/SKILL.md` |
| slash-commands | Agent Power Pack | `skills/17-agent-power-pack/skills/agent-tooling/slash-commands/SKILL.md` |
| subagents | Agent Power Pack | `skills/17-agent-power-pack/skills/agent-tooling/subagents/SKILL.md` |
| agent-design | Agent Power Pack | `skills/17-agent-power-pack/skills/ai/agent-design/SKILL.md` |
| context-engineering | Agent Power Pack | `skills/17-agent-power-pack/skills/ai/context-engineering/SKILL.md` |
| fine-tuning | Agent Power Pack | `skills/17-agent-power-pack/skills/ai/fine-tuning/SKILL.md` |
| llm-cost-optimization | Agent Power Pack | `skills/17-agent-power-pack/skills/ai/llm-cost-optimization/SKILL.md` |
| llm-evaluation | Agent Power Pack | `skills/17-agent-power-pack/skills/ai/llm-evaluation/SKILL.md` |
| llm-integration | Agent Power Pack | `skills/17-agent-power-pack/skills/ai/llm-integration/SKILL.md` |
| mcp-server | Agent Power Pack | `skills/17-agent-power-pack/skills/ai/mcp-server/SKILL.md` |
| ml-pipeline | Agent Power Pack | `skills/17-agent-power-pack/skills/ai/ml-pipeline/SKILL.md` |
| model-selection | Agent Power Pack | `skills/17-agent-power-pack/skills/ai/model-selection/SKILL.md` |
| prompt-engineering | Agent Power Pack | `skills/17-agent-power-pack/skills/ai/prompt-engineering/SKILL.md` |
| rag | Agent Power Pack | `skills/17-agent-power-pack/skills/ai/rag/SKILL.md` |
| structured-output | Agent Power Pack | `skills/17-agent-power-pack/skills/ai/structured-output/SKILL.md` |
| api-design | Agent Power Pack | `skills/17-agent-power-pack/skills/backend/api-design/SKILL.md` |
| authentication | Agent Power Pack | `skills/17-agent-power-pack/skills/backend/authentication/SKILL.md` |
| background-jobs | Agent Power Pack | `skills/17-agent-power-pack/skills/backend/background-jobs/SKILL.md` |
| caching | Agent Power Pack | `skills/17-agent-power-pack/skills/backend/caching/SKILL.md` |
| django | Agent Power Pack | `skills/17-agent-power-pack/skills/backend/django/SKILL.md` |
| event-driven-architecture | Agent Power Pack | `skills/17-agent-power-pack/skills/backend/event-driven-architecture/SKILL.md` |
| fastapi | Agent Power Pack | `skills/17-agent-power-pack/skills/backend/fastapi/SKILL.md` |
| graphql | Agent Power Pack | `skills/17-agent-power-pack/skills/backend/graphql/SKILL.md` |
| microservices | Agent Power Pack | `skills/17-agent-power-pack/skills/backend/microservices/SKILL.md` |
| nestjs | Agent Power Pack | `skills/17-agent-power-pack/skills/backend/nestjs/SKILL.md` |
| realtime-websockets | Agent Power Pack | `skills/17-agent-power-pack/skills/backend/realtime-websockets/SKILL.md` |
| spring-boot | Agent Power Pack | `skills/17-agent-power-pack/skills/backend/spring-boot/SKILL.md` |
| competitive-analysis | Agent Power Pack | `skills/17-agent-power-pack/skills/business/competitive-analysis/SKILL.md` |
| lead-research | Agent Power Pack | `skills/17-agent-power-pack/skills/business/lead-research/SKILL.md` |
| product-analysis | Agent Power Pack | `skills/17-agent-power-pack/skills/business/product-analysis/SKILL.md` |
| resume | Agent Power Pack | `skills/17-agent-power-pack/skills/business/resume/SKILL.md` |
| user-research | Agent Power Pack | `skills/17-agent-power-pack/skills/business/user-research/SKILL.md` |
| data-modeling | Agent Power Pack | `skills/17-agent-power-pack/skills/data/data-modeling/SKILL.md` |
| data-quality | Agent Power Pack | `skills/17-agent-power-pack/skills/data/data-quality/SKILL.md` |
| data-visualization | Agent Power Pack | `skills/17-agent-power-pack/skills/data/data-visualization/SKILL.md` |
| database-performance | Agent Power Pack | `skills/17-agent-power-pack/skills/data/database-performance/SKILL.md` |
| pandas | Agent Power Pack | `skills/17-agent-power-pack/skills/data/pandas/SKILL.md` |
| postgres | Agent Power Pack | `skills/17-agent-power-pack/skills/data/postgres/SKILL.md` |
| spark | Agent Power Pack | `skills/17-agent-power-pack/skills/data/spark/SKILL.md` |
| brand-guidelines | Agent Power Pack | `skills/17-agent-power-pack/skills/design/brand-guidelines/SKILL.md` |
| generative-art | Agent Power Pack | `skills/17-agent-power-pack/skills/design/generative-art/SKILL.md` |
| theming | Agent Power Pack | `skills/17-agent-power-pack/skills/design/theming/SKILL.md` |
| ui-review | Agent Power Pack | `skills/17-agent-power-pack/skills/design/ui-review/SKILL.md` |
| visual-design | Agent Power Pack | `skills/17-agent-power-pack/skills/design/visual-design/SKILL.md` |
| architecture-decisions | Agent Power Pack | `skills/17-agent-power-pack/skills/development/architecture-decisions/SKILL.md` |
| bug-fix-protocol | Agent Power Pack | `skills/17-agent-power-pack/skills/development/bug-fix-protocol/SKILL.md` |
| cli-development | Agent Power Pack | `skills/17-agent-power-pack/skills/development/cli-development/SKILL.md` |
| code-review | Agent Power Pack | `skills/17-agent-power-pack/skills/development/code-review/SKILL.md` |
| debugging | Agent Power Pack | `skills/17-agent-power-pack/skills/development/debugging/SKILL.md` |
| design-patterns | Agent Power Pack | `skills/17-agent-power-pack/skills/development/design-patterns/SKILL.md` |
| domain-modeling | Agent Power Pack | `skills/17-agent-power-pack/skills/development/domain-modeling/SKILL.md` |
| git-workflow | Agent Power Pack | `skills/17-agent-power-pack/skills/development/git-workflow/SKILL.md` |
| legacy-modernization | Agent Power Pack | `skills/17-agent-power-pack/skills/development/legacy-modernization/SKILL.md` |
| refactoring | Agent Power Pack | `skills/17-agent-power-pack/skills/development/refactoring/SKILL.md` |
| repository-exploration | Agent Power Pack | `skills/17-agent-power-pack/skills/development/repository-exploration/SKILL.md` |
| simple-design | Agent Power Pack | `skills/17-agent-power-pack/skills/development/simple-design/SKILL.md` |
| system-design | Agent Power Pack | `skills/17-agent-power-pack/skills/development/system-design/SKILL.md` |
| aws-cdk | Agent Power Pack | `skills/17-agent-power-pack/skills/devops/aws-cdk/SKILL.md` |
| aws-cost-optimization | Agent Power Pack | `skills/17-agent-power-pack/skills/devops/aws-cost-optimization/SKILL.md` |
| aws-serverless | Agent Power Pack | `skills/17-agent-power-pack/skills/devops/aws-serverless/SKILL.md` |
| chaos-engineering | Agent Power Pack | `skills/17-agent-power-pack/skills/devops/chaos-engineering/SKILL.md` |
| ci-cd | Agent Power Pack | `skills/17-agent-power-pack/skills/devops/ci-cd/SKILL.md` |
| cloud-architecture | Agent Power Pack | `skills/17-agent-power-pack/skills/devops/cloud-architecture/SKILL.md` |
| containers | Agent Power Pack | `skills/17-agent-power-pack/skills/devops/containers/SKILL.md` |
| incident-response | Agent Power Pack | `skills/17-agent-power-pack/skills/devops/incident-response/SKILL.md` |
| kubernetes | Agent Power Pack | `skills/17-agent-power-pack/skills/devops/kubernetes/SKILL.md` |
| network-troubleshooting | Agent Power Pack | `skills/17-agent-power-pack/skills/devops/network-troubleshooting/SKILL.md` |
| observability | Agent Power Pack | `skills/17-agent-power-pack/skills/devops/observability/SKILL.md` |
| site-reliability | Agent Power Pack | `skills/17-agent-power-pack/skills/devops/site-reliability/SKILL.md` |
| terraform | Agent Power Pack | `skills/17-agent-power-pack/skills/devops/terraform/SKILL.md` |
| diagrams | Agent Power Pack | `skills/17-agent-power-pack/skills/documents/diagrams/SKILL.md` |
| document-conversion | Agent Power Pack | `skills/17-agent-power-pack/skills/documents/document-conversion/SKILL.md` |
| pdf | Agent Power Pack | `skills/17-agent-power-pack/skills/documents/pdf/SKILL.md` |
| presentations | Agent Power Pack | `skills/17-agent-power-pack/skills/documents/presentations/SKILL.md` |
| spreadsheets | Agent Power Pack | `skills/17-agent-power-pack/skills/documents/spreadsheets/SKILL.md` |
| word-documents | Agent Power Pack | `skills/17-agent-power-pack/skills/documents/word-documents/SKILL.md` |
| backtesting | Agent Power Pack | `skills/17-agent-power-pack/skills/finance/backtesting/SKILL.md` |
| earnings-analysis | Agent Power Pack | `skills/17-agent-power-pack/skills/finance/earnings-analysis/SKILL.md` |
| market-breadth | Agent Power Pack | `skills/17-agent-power-pack/skills/finance/market-breadth/SKILL.md` |
| market-regime | Agent Power Pack | `skills/17-agent-power-pack/skills/finance/market-regime/SKILL.md` |
| options-strategy | Agent Power Pack | `skills/17-agent-power-pack/skills/finance/options-strategy/SKILL.md` |
| portfolio-review | Agent Power Pack | `skills/17-agent-power-pack/skills/finance/portfolio-review/SKILL.md` |
| position-sizing | Agent Power Pack | `skills/17-agent-power-pack/skills/finance/position-sizing/SKILL.md` |
| quantitative-analysis | Agent Power Pack | `skills/17-agent-power-pack/skills/finance/quantitative-analysis/SKILL.md` |
| risk-management | Agent Power Pack | `skills/17-agent-power-pack/skills/finance/risk-management/SKILL.md` |
| stock-screening | Agent Power Pack | `skills/17-agent-power-pack/skills/finance/stock-screening/SKILL.md` |
| technical-analysis | Agent Power Pack | `skills/17-agent-power-pack/skills/finance/technical-analysis/SKILL.md` |
| trade-journal | Agent Power Pack | `skills/17-agent-power-pack/skills/finance/trade-journal/SKILL.md` |
| accessibility | Agent Power Pack | `skills/17-agent-power-pack/skills/frontend/accessibility/SKILL.md` |
| angular | Agent Power Pack | `skills/17-agent-power-pack/skills/frontend/angular/SKILL.md` |
| design-systems | Agent Power Pack | `skills/17-agent-power-pack/skills/frontend/design-systems/SKILL.md` |
| frontend-architecture | Agent Power Pack | `skills/17-agent-power-pack/skills/frontend/frontend-architecture/SKILL.md` |
| nextjs | Agent Power Pack | `skills/17-agent-power-pack/skills/frontend/nextjs/SKILL.md` |
| react | Agent Power Pack | `skills/17-agent-power-pack/skills/frontend/react/SKILL.md` |
| visual-qa | Agent Power Pack | `skills/17-agent-power-pack/skills/frontend/visual-qa/SKILL.md` |
| vue | Agent Power Pack | `skills/17-agent-power-pack/skills/frontend/vue/SKILL.md` |
| web-performance | Agent Power Pack | `skills/17-agent-power-pack/skills/frontend/web-performance/SKILL.md` |
| cpp | Agent Power Pack | `skills/17-agent-power-pack/skills/languages/cpp/SKILL.md` |
| csharp-dotnet | Agent Power Pack | `skills/17-agent-power-pack/skills/languages/csharp-dotnet/SKILL.md` |
| go | Agent Power Pack | `skills/17-agent-power-pack/skills/languages/go/SKILL.md` |
| java-kotlin | Agent Power Pack | `skills/17-agent-power-pack/skills/languages/java-kotlin/SKILL.md` |
| php | Agent Power Pack | `skills/17-agent-power-pack/skills/languages/php/SKILL.md` |
| python | Agent Power Pack | `skills/17-agent-power-pack/skills/languages/python/SKILL.md` |
| ruby | Agent Power Pack | `skills/17-agent-power-pack/skills/languages/ruby/SKILL.md` |
| rust | Agent Power Pack | `skills/17-agent-power-pack/skills/languages/rust/SKILL.md` |
| shell | Agent Power Pack | `skills/17-agent-power-pack/skills/languages/shell/SKILL.md` |
| sql | Agent Power Pack | `skills/17-agent-power-pack/skills/languages/sql/SKILL.md` |
| swift | Agent Power Pack | `skills/17-agent-power-pack/skills/languages/swift/SKILL.md` |
| typescript | Agent Power Pack | `skills/17-agent-power-pack/skills/languages/typescript/SKILL.md` |
| flutter | Agent Power Pack | `skills/17-agent-power-pack/skills/mobile/flutter/SKILL.md` |
| ios | Agent Power Pack | `skills/17-agent-power-pack/skills/mobile/ios/SKILL.md` |
| mobile-release | Agent Power Pack | `skills/17-agent-power-pack/skills/mobile/mobile-release/SKILL.md` |
| react-native | Agent Power Pack | `skills/17-agent-power-pack/skills/mobile/react-native/SKILL.md` |
| deep-research | Agent Power Pack | `skills/17-agent-power-pack/skills/productivity/deep-research/SKILL.md` |
| fact-checking | Agent Power Pack | `skills/17-agent-power-pack/skills/productivity/fact-checking/SKILL.md` |
| file-organization | Agent Power Pack | `skills/17-agent-power-pack/skills/productivity/file-organization/SKILL.md` |
| meeting-notes | Agent Power Pack | `skills/17-agent-power-pack/skills/productivity/meeting-notes/SKILL.md` |
| web-data-extraction | Agent Power Pack | `skills/17-agent-power-pack/skills/productivity/web-data-extraction/SKILL.md` |
| secrets-management | Agent Power Pack | `skills/17-agent-power-pack/skills/security/secrets-management/SKILL.md` |
| secure-coding | Agent Power Pack | `skills/17-agent-power-pack/skills/security/secure-coding/SKILL.md` |
| security-review | Agent Power Pack | `skills/17-agent-power-pack/skills/security/security-review/SKILL.md` |
| supply-chain | Agent Power Pack | `skills/17-agent-power-pack/skills/security/supply-chain/SKILL.md` |
| threat-modeling | Agent Power Pack | `skills/17-agent-power-pack/skills/security/threat-modeling/SKILL.md` |
| e2e-playwright | Agent Power Pack | `skills/17-agent-power-pack/skills/testing/e2e-playwright/SKILL.md` |
| performance-testing | Agent Power Pack | `skills/17-agent-power-pack/skills/testing/performance-testing/SKILL.md` |
| qa-review | Agent Power Pack | `skills/17-agent-power-pack/skills/testing/qa-review/SKILL.md` |
| test-driven-development | Agent Power Pack | `skills/17-agent-power-pack/skills/testing/test-driven-development/SKILL.md` |
| test-strategy | Agent Power Pack | `skills/17-agent-power-pack/skills/testing/test-strategy/SKILL.md` |
| web-app-testing | Agent Power Pack | `skills/17-agent-power-pack/skills/testing/web-app-testing/SKILL.md` |
| changelog | Agent Power Pack | `skills/17-agent-power-pack/skills/writing/changelog/SKILL.md` |
| editing | Agent Power Pack | `skills/17-agent-power-pack/skills/writing/editing/SKILL.md` |
| internal-comms | Agent Power Pack | `skills/17-agent-power-pack/skills/writing/internal-comms/SKILL.md` |
| long-form-content | Agent Power Pack | `skills/17-agent-power-pack/skills/writing/long-form-content/SKILL.md` |
| technical-documentation | Agent Power Pack | `skills/17-agent-power-pack/skills/writing/technical-documentation/SKILL.md` |
| adapt | Agent Workflow & Cryptography | `skills/18-agent-workflow/skills/adapt/SKILL.md` |
| agenda-clean | Agent Workflow & Cryptography | `skills/18-agent-workflow/skills/agenda-clean/SKILL.md` |
| agenda-implement | Agent Workflow & Cryptography | `skills/18-agent-workflow/skills/agenda-implement/SKILL.md` |
| agenda-plan-create | Agent Workflow & Cryptography | `skills/18-agent-workflow/skills/agenda-plan-create/SKILL.md` |
| agenda-plan-refine | Agent Workflow & Cryptography | `skills/18-agent-workflow/skills/agenda-plan-refine/SKILL.md` |
| agenda-readiness | Agent Workflow & Cryptography | `skills/18-agent-workflow/skills/agenda-readiness/SKILL.md` |
| agenda-roadmap | Agent Workflow & Cryptography | `skills/18-agent-workflow/skills/agenda-roadmap/SKILL.md` |
| agenda-task-create | Agent Workflow & Cryptography | `skills/18-agent-workflow/skills/agenda-task-create/SKILL.md` |
| agenda | Agent Workflow & Cryptography | `skills/18-agent-workflow/skills/agenda/SKILL.md` |
| agents-md-compress | Agent Workflow & Cryptography | `skills/18-agent-workflow/skills/agents-md-compress/SKILL.md` |
| agents-md-init | Agent Workflow & Cryptography | `skills/18-agent-workflow/skills/agents-md-init/SKILL.md` |
| approach | Agent Workflow & Cryptography | `skills/18-agent-workflow/skills/approach/SKILL.md` |
| autopilot | Agent Workflow & Cryptography | `skills/18-agent-workflow/skills/autopilot/SKILL.md` |
| careful | Agent Workflow & Cryptography | `skills/18-agent-workflow/skills/careful/SKILL.md` |
| checks | Agent Workflow & Cryptography | `skills/18-agent-workflow/skills/checks/SKILL.md` |
| cli | Agent Workflow & Cryptography | `skills/18-agent-workflow/skills/cli/SKILL.md` |
| criteria | Agent Workflow & Cryptography | `skills/18-agent-workflow/skills/criteria/SKILL.md` |
| cryptography | Agent Workflow & Cryptography | `skills/18-agent-workflow/skills/cryptography/SKILL.md` |
| debug-cleanup | Agent Workflow & Cryptography | `skills/18-agent-workflow/skills/debug-cleanup/SKILL.md` |
| debug-trace | Agent Workflow & Cryptography | `skills/18-agent-workflow/skills/debug-trace/SKILL.md` |
| debug | Agent Workflow & Cryptography | `skills/18-agent-workflow/skills/debug/SKILL.md` |
| decide | Agent Workflow & Cryptography | `skills/18-agent-workflow/skills/decide/SKILL.md` |
| dependency-add | Agent Workflow & Cryptography | `skills/18-agent-workflow/skills/dependency-add/SKILL.md` |
| dependency-judge | Agent Workflow & Cryptography | `skills/18-agent-workflow/skills/dependency-judge/SKILL.md` |
| dependency-tree-compress | Agent Workflow & Cryptography | `skills/18-agent-workflow/skills/dependency-tree-compress/SKILL.md` |
| edge-case | Agent Workflow & Cryptography | `skills/18-agent-workflow/skills/edge-case/SKILL.md` |
| explore | Agent Workflow & Cryptography | `skills/18-agent-workflow/skills/explore/SKILL.md` |
| fallbacks | Agent Workflow & Cryptography | `skills/18-agent-workflow/skills/fallbacks/SKILL.md` |
| fast-mode | Agent Workflow & Cryptography | `skills/18-agent-workflow/skills/fast-mode/SKILL.md` |
| fix-lints | Agent Workflow & Cryptography | `skills/18-agent-workflow/skills/fix-lints/SKILL.md` |
| formal-verification | Agent Workflow & Cryptography | `skills/18-agent-workflow/skills/formal-verification/SKILL.md` |
| fragile | Agent Workflow & Cryptography | `skills/18-agent-workflow/skills/fragile/SKILL.md` |
| gaps-record | Agent Workflow & Cryptography | `skills/18-agent-workflow/skills/gaps-record/SKILL.md` |
| gaps-settle | Agent Workflow & Cryptography | `skills/18-agent-workflow/skills/gaps-settle/SKILL.md` |
| gaps | Agent Workflow & Cryptography | `skills/18-agent-workflow/skills/gaps/SKILL.md` |
| git-commit | Agent Workflow & Cryptography | `skills/18-agent-workflow/skills/git-commit/SKILL.md` |
| git-worktree-finish | Agent Workflow & Cryptography | `skills/18-agent-workflow/skills/git-worktree-finish/SKILL.md` |
| git-worktree-prune | Agent Workflow & Cryptography | `skills/18-agent-workflow/skills/git-worktree-prune/SKILL.md` |
| git-worktree | Agent Workflow & Cryptography | `skills/18-agent-workflow/skills/git-worktree/SKILL.md` |
| harvest | Agent Workflow & Cryptography | `skills/18-agent-workflow/skills/harvest/SKILL.md` |
| instructions | Agent Workflow & Cryptography | `skills/18-agent-workflow/skills/instructions/SKILL.md` |
| interview | Agent Workflow & Cryptography | `skills/18-agent-workflow/skills/interview/SKILL.md` |
| nix-flake-init | Agent Workflow & Cryptography | `skills/18-agent-workflow/skills/nix-flake-init/SKILL.md` |
| nix | Agent Workflow & Cryptography | `skills/18-agent-workflow/skills/nix/SKILL.md` |
| options | Agent Workflow & Cryptography | `skills/18-agent-workflow/skills/options/SKILL.md` |
| pattern-kernel | Agent Workflow & Cryptography | `skills/18-agent-workflow/skills/pattern-kernel/SKILL.md` |
| pattern-state-machine | Agent Workflow & Cryptography | `skills/18-agent-workflow/skills/pattern-state-machine/SKILL.md` |
| pattern-versioning | Agent Workflow & Cryptography | `skills/18-agent-workflow/skills/pattern-versioning/SKILL.md` |
| pending | Agent Workflow & Cryptography | `skills/18-agent-workflow/skills/pending/SKILL.md` |
| readonly | Agent Workflow & Cryptography | `skills/18-agent-workflow/skills/readonly/SKILL.md` |
| recommended | Agent Workflow & Cryptography | `skills/18-agent-workflow/skills/recommended/SKILL.md` |
| reference | Agent Workflow & Cryptography | `skills/18-agent-workflow/skills/reference/SKILL.md` |
| research-literature | Agent Workflow & Cryptography | `skills/18-agent-workflow/skills/research-literature/SKILL.md` |
| research-web | Agent Workflow & Cryptography | `skills/18-agent-workflow/skills/research-web/SKILL.md` |
| research | Agent Workflow & Cryptography | `skills/18-agent-workflow/skills/research/SKILL.md` |
| review-assumptions | Agent Workflow & Cryptography | `skills/18-agent-workflow/skills/review-assumptions/SKILL.md` |
| review-bugs | Agent Workflow & Cryptography | `skills/18-agent-workflow/skills/review-bugs/SKILL.md` |
| review-critical-paths | Agent Workflow & Cryptography | `skills/18-agent-workflow/skills/review-critical-paths/SKILL.md` |
| review-cryptography | Agent Workflow & Cryptography | `skills/18-agent-workflow/skills/review-cryptography/SKILL.md` |
| review-hermetic | Agent Workflow & Cryptography | `skills/18-agent-workflow/skills/review-hermetic/SKILL.md` |
| review-http-security | Agent Workflow & Cryptography | `skills/18-agent-workflow/skills/review-http-security/SKILL.md` |
| review-leaks | Agent Workflow & Cryptography | `skills/18-agent-workflow/skills/review-leaks/SKILL.md` |
| review-malware | Agent Workflow & Cryptography | `skills/18-agent-workflow/skills/review-malware/SKILL.md` |
| review-perf | Agent Workflow & Cryptography | `skills/18-agent-workflow/skills/review-perf/SKILL.md` |
| review-pii | Agent Workflow & Cryptography | `skills/18-agent-workflow/skills/review-pii/SKILL.md` |
| review-security | Agent Workflow & Cryptography | `skills/18-agent-workflow/skills/review-security/SKILL.md` |
| root-cause | Agent Workflow & Cryptography | `skills/18-agent-workflow/skills/root-cause/SKILL.md` |
| run-app | Agent Workflow & Cryptography | `skills/18-agent-workflow/skills/run-app/SKILL.md` |
| spec-init | Agent Workflow & Cryptography | `skills/18-agent-workflow/skills/spec-init/SKILL.md` |
| spec-sync | Agent Workflow & Cryptography | `skills/18-agent-workflow/skills/spec-sync/SKILL.md` |
| spec | Agent Workflow & Cryptography | `skills/18-agent-workflow/skills/spec/SKILL.md` |
| temp | Agent Workflow & Cryptography | `skills/18-agent-workflow/skills/temp/SKILL.md` |
| traces | Agent Workflow & Cryptography | `skills/18-agent-workflow/skills/traces/SKILL.md` |
| unblock | Agent Workflow & Cryptography | `skills/18-agent-workflow/skills/unblock/SKILL.md` |
| wizard | Agent Workflow & Cryptography | `skills/18-agent-workflow/skills/wizard/SKILL.md` |
| writing-tests | Agent Workflow & Cryptography | `skills/18-agent-workflow/skills/writing-tests/SKILL.md` |
| academy-guide | Official Document Skills | `skills/19-official-document-skills/skills/academy-guide/SKILL.md` |
| algorithmic-art | Official Document Skills | `skills/19-official-document-skills/skills/algorithmic-art/SKILL.md` |
| brand-guidelines | Official Document Skills | `skills/19-official-document-skills/skills/brand-guidelines/SKILL.md` |
| canvas-design | Official Document Skills | `skills/19-official-document-skills/skills/canvas-design/SKILL.md` |
| claude-api | Official Document Skills | `skills/19-official-document-skills/skills/claude-api/SKILL.md` |
| discernment-nudge | Official Document Skills | `skills/19-official-document-skills/skills/discernment-nudge/SKILL.md` |
| docx | Official Document Skills | `skills/19-official-document-skills/skills/docx/SKILL.md` |
| frontend-design | Official Document Skills | `skills/19-official-document-skills/skills/frontend-design/SKILL.md` |
| internal-comms | Official Document Skills | `skills/19-official-document-skills/skills/internal-comms/SKILL.md` |
| mcp-builder | Official Document Skills | `skills/19-official-document-skills/skills/mcp-builder/SKILL.md` |
| pdf | Official Document Skills | `skills/19-official-document-skills/skills/pdf/SKILL.md` |
| pptx | Official Document Skills | `skills/19-official-document-skills/skills/pptx/SKILL.md` |
| skill-creator | Official Document Skills | `skills/19-official-document-skills/skills/skill-creator/SKILL.md` |
| slack-gif-creator | Official Document Skills | `skills/19-official-document-skills/skills/slack-gif-creator/SKILL.md` |
| theme-factory | Official Document Skills | `skills/19-official-document-skills/skills/theme-factory/SKILL.md` |
| web-artifacts-builder | Official Document Skills | `skills/19-official-document-skills/skills/web-artifacts-builder/SKILL.md` |
| webapp-testing | Official Document Skills | `skills/19-official-document-skills/skills/webapp-testing/SKILL.md` |
| xlsx | Official Document Skills | `skills/19-official-document-skills/skills/xlsx/SKILL.md` |

## بنية الريبو

```text
SKILL.md                  <- السكيل الجامعة (ابدأ من هنا)
skills/00-all-in-one/     <- نفس السكيل الجامعة + references/ALL-SKILLS-FULL-TEXT.md (النص الكامل للكل)
skills/01-...19-.../      <- نسخ vendored مقروءة فورًا من كل مصدر (بملفاتها المساندة وترخيصها)
upstream/01-...19-.../    <- المصدر الأصلي الكامل كـ git submodules مثبتة على commits محددة (عدا 15: مصدره SHA-256 git فنسخته vendored فقط)
manifest.json             <- بيانات كل مصدر: رابط، commit، ترخيص، مسارات
scripts/                  <- clone-all / update-all
```

كل مصدر محتفظ بترخيصه الأصلي (موجود في فولدره). راجع `NOTICE.md`.
| 2-5d-maven-free | Maven Video Skills | `skills/20-maven-video-skills/2-5d-maven-free/SKILL.md` |
| maven-3d | Maven Video Skills | `skills/20-maven-video-skills/maven-3d/SKILL.md` |
| maven-3d-v2 | Maven Video Skills | `skills/20-maven-video-skills/maven-3d-v2/SKILL.md` |
| maven-animate | Maven Video Skills | `skills/20-maven-video-skills/maven-animate/SKILL.md` |
| maven-counting-light | Maven Video Skills | `skills/20-maven-video-skills/maven-counting-light/SKILL.md` |
| maven-craft | Maven Video Skills | `skills/20-maven-video-skills/maven-craft/SKILL.md` |
| maven-gta | Maven Video Skills | `skills/20-maven-video-skills/maven-gta/SKILL.md` |
| maven-islamic-2d | Maven Video Skills | `skills/20-maven-video-skills/maven-islamic-2d/SKILL.md` |
| maven-map | Maven Video Skills | `skills/20-maven-video-skills/maven-map/SKILL.md` |
| maven-map-v2 | Maven Video Skills | `skills/20-maven-video-skills/maven-map-v2/SKILL.md` |
| maven-reels | Maven Video Skills | `skills/20-maven-video-skills/maven-reels/SKILL.md` |
| ig-audit | Maven Video Skills | `skills/20-maven-video-skills/maven-reels/extras/instagram-agent/skills/ig-audit/SKILL.md` |
| ig-caption | Maven Video Skills | `skills/20-maven-video-skills/maven-reels/extras/instagram-agent/skills/ig-caption/SKILL.md` |
| ig-carousel | Maven Video Skills | `skills/20-maven-video-skills/maven-reels/extras/instagram-agent/skills/ig-carousel/SKILL.md` |
| ig-comment | Maven Video Skills | `skills/20-maven-video-skills/maven-reels/extras/instagram-agent/skills/ig-comment/SKILL.md` |
| ig-dm | Maven Video Skills | `skills/20-maven-video-skills/maven-reels/extras/instagram-agent/skills/ig-dm/SKILL.md` |
| ig-human | Maven Video Skills | `skills/20-maven-video-skills/maven-reels/extras/instagram-agent/skills/ig-human/SKILL.md` |
| ig-plan | Maven Video Skills | `skills/20-maven-video-skills/maven-reels/extras/instagram-agent/skills/ig-plan/SKILL.md` |
| ig-profile | Maven Video Skills | `skills/20-maven-video-skills/maven-reels/extras/instagram-agent/skills/ig-profile/SKILL.md` |
| ig-reel | Maven Video Skills | `skills/20-maven-video-skills/maven-reels/extras/instagram-agent/skills/ig-reel/SKILL.md` |
| ig-reply | Maven Video Skills | `skills/20-maven-video-skills/maven-reels/extras/instagram-agent/skills/ig-reply/SKILL.md` |
| ig-repurpose | Maven Video Skills | `skills/20-maven-video-skills/maven-reels/extras/instagram-agent/skills/ig-repurpose/SKILL.md` |
| ig-story | Maven Video Skills | `skills/20-maven-video-skills/maven-reels/extras/instagram-agent/skills/ig-story/SKILL.md` |
| ig-viral | Maven Video Skills | `skills/20-maven-video-skills/maven-reels/extras/instagram-agent/skills/ig-viral/SKILL.md` |
| ab-testing | Maven Video Skills | `skills/20-maven-video-skills/maven-reels/extras/marketingskills/skills/ab-testing/SKILL.md` |
| ad-creative | Maven Video Skills | `skills/20-maven-video-skills/maven-reels/extras/marketingskills/skills/ad-creative/SKILL.md` |
| ads | Maven Video Skills | `skills/20-maven-video-skills/maven-reels/extras/marketingskills/skills/ads/SKILL.md` |
| ai-seo | Maven Video Skills | `skills/20-maven-video-skills/maven-reels/extras/marketingskills/skills/ai-seo/SKILL.md` |
| analytics | Maven Video Skills | `skills/20-maven-video-skills/maven-reels/extras/marketingskills/skills/analytics/SKILL.md` |
| aso | Maven Video Skills | `skills/20-maven-video-skills/maven-reels/extras/marketingskills/skills/aso/SKILL.md` |
| attribution | Maven Video Skills | `skills/20-maven-video-skills/maven-reels/extras/marketingskills/skills/attribution/SKILL.md` |
| churn-prevention | Maven Video Skills | `skills/20-maven-video-skills/maven-reels/extras/marketingskills/skills/churn-prevention/SKILL.md` |
| co-marketing | Maven Video Skills | `skills/20-maven-video-skills/maven-reels/extras/marketingskills/skills/co-marketing/SKILL.md` |
| cold-email | Maven Video Skills | `skills/20-maven-video-skills/maven-reels/extras/marketingskills/skills/cold-email/SKILL.md` |
| community-marketing | Maven Video Skills | `skills/20-maven-video-skills/maven-reels/extras/marketingskills/skills/community-marketing/SKILL.md` |
| competitor-profiling | Maven Video Skills | `skills/20-maven-video-skills/maven-reels/extras/marketingskills/skills/competitor-profiling/SKILL.md` |
| competitors | Maven Video Skills | `skills/20-maven-video-skills/maven-reels/extras/marketingskills/skills/competitors/SKILL.md` |
| content-strategy | Maven Video Skills | `skills/20-maven-video-skills/maven-reels/extras/marketingskills/skills/content-strategy/SKILL.md` |
| conversion-tracking | Maven Video Skills | `skills/20-maven-video-skills/maven-reels/extras/marketingskills/skills/conversion-tracking/SKILL.md` |
| copy-editing | Maven Video Skills | `skills/20-maven-video-skills/maven-reels/extras/marketingskills/skills/copy-editing/SKILL.md` |
| copywriting | Maven Video Skills | `skills/20-maven-video-skills/maven-reels/extras/marketingskills/skills/copywriting/SKILL.md` |
| cro | Maven Video Skills | `skills/20-maven-video-skills/maven-reels/extras/marketingskills/skills/cro/SKILL.md` |
| customer-research | Maven Video Skills | `skills/20-maven-video-skills/maven-reels/extras/marketingskills/skills/customer-research/SKILL.md` |
| directory-submissions | Maven Video Skills | `skills/20-maven-video-skills/maven-reels/extras/marketingskills/skills/directory-submissions/SKILL.md` |
| emails | Maven Video Skills | `skills/20-maven-video-skills/maven-reels/extras/marketingskills/skills/emails/SKILL.md` |
| events | Maven Video Skills | `skills/20-maven-video-skills/maven-reels/extras/marketingskills/skills/events/SKILL.md` |
| free-tools | Maven Video Skills | `skills/20-maven-video-skills/maven-reels/extras/marketingskills/skills/free-tools/SKILL.md` |
| image | Maven Video Skills | `skills/20-maven-video-skills/maven-reels/extras/marketingskills/skills/image/SKILL.md` |
| influencer-marketing | Maven Video Skills | `skills/20-maven-video-skills/maven-reels/extras/marketingskills/skills/influencer-marketing/SKILL.md` |
| launch | Maven Video Skills | `skills/20-maven-video-skills/maven-reels/extras/marketingskills/skills/launch/SKILL.md` |
| lead-magnets | Maven Video Skills | `skills/20-maven-video-skills/maven-reels/extras/marketingskills/skills/lead-magnets/SKILL.md` |
| link-building | Maven Video Skills | `skills/20-maven-video-skills/maven-reels/extras/marketingskills/skills/link-building/SKILL.md` |
| marketing-council | Maven Video Skills | `skills/20-maven-video-skills/maven-reels/extras/marketingskills/skills/marketing-council/SKILL.md` |
| marketing-ideas | Maven Video Skills | `skills/20-maven-video-skills/maven-reels/extras/marketingskills/skills/marketing-ideas/SKILL.md` |
| marketing-loops | Maven Video Skills | `skills/20-maven-video-skills/maven-reels/extras/marketingskills/skills/marketing-loops/SKILL.md` |
| marketing-plan | Maven Video Skills | `skills/20-maven-video-skills/maven-reels/extras/marketingskills/skills/marketing-plan/SKILL.md` |
| marketing-psychology | Maven Video Skills | `skills/20-maven-video-skills/maven-reels/extras/marketingskills/skills/marketing-psychology/SKILL.md` |
| offers | Maven Video Skills | `skills/20-maven-video-skills/maven-reels/extras/marketingskills/skills/offers/SKILL.md` |
| onboarding | Maven Video Skills | `skills/20-maven-video-skills/maven-reels/extras/marketingskills/skills/onboarding/SKILL.md` |
| paywalls | Maven Video Skills | `skills/20-maven-video-skills/maven-reels/extras/marketingskills/skills/paywalls/SKILL.md` |
| popups | Maven Video Skills | `skills/20-maven-video-skills/maven-reels/extras/marketingskills/skills/popups/SKILL.md` |
| pricing | Maven Video Skills | `skills/20-maven-video-skills/maven-reels/extras/marketingskills/skills/pricing/SKILL.md` |
| product-marketing | Maven Video Skills | `skills/20-maven-video-skills/maven-reels/extras/marketingskills/skills/product-marketing/SKILL.md` |
| programmatic-seo | Maven Video Skills | `skills/20-maven-video-skills/maven-reels/extras/marketingskills/skills/programmatic-seo/SKILL.md` |
| prospecting | Maven Video Skills | `skills/20-maven-video-skills/maven-reels/extras/marketingskills/skills/prospecting/SKILL.md` |
| public-relations | Maven Video Skills | `skills/20-maven-video-skills/maven-reels/extras/marketingskills/skills/public-relations/SKILL.md` |
| referrals | Maven Video Skills | `skills/20-maven-video-skills/maven-reels/extras/marketingskills/skills/referrals/SKILL.md` |
| reverse-engineer-marketing | Maven Video Skills | `skills/20-maven-video-skills/maven-reels/extras/marketingskills/skills/reverse-engineer-marketing/SKILL.md` |
| revops | Maven Video Skills | `skills/20-maven-video-skills/maven-reels/extras/marketingskills/skills/revops/SKILL.md` |
| sales-enablement | Maven Video Skills | `skills/20-maven-video-skills/maven-reels/extras/marketingskills/skills/sales-enablement/SKILL.md` |
| schema | Maven Video Skills | `skills/20-maven-video-skills/maven-reels/extras/marketingskills/skills/schema/SKILL.md` |
| seo-audit | Maven Video Skills | `skills/20-maven-video-skills/maven-reels/extras/marketingskills/skills/seo-audit/SKILL.md` |
| signup | Maven Video Skills | `skills/20-maven-video-skills/maven-reels/extras/marketingskills/skills/signup/SKILL.md` |
| site-architecture | Maven Video Skills | `skills/20-maven-video-skills/maven-reels/extras/marketingskills/skills/site-architecture/SKILL.md` |
| sms | Maven Video Skills | `skills/20-maven-video-skills/maven-reels/extras/marketingskills/skills/sms/SKILL.md` |
| social | Maven Video Skills | `skills/20-maven-video-skills/maven-reels/extras/marketingskills/skills/social/SKILL.md` |
| video | Maven Video Skills | `skills/20-maven-video-skills/maven-reels/extras/marketingskills/skills/video/SKILL.md` |
| add | Maven Video Skills | `skills/20-maven-video-skills/maven-reels/extras/remocn/plugins/remocn/skills/add/SKILL.md` |
| changelog | Maven Video Skills | `skills/20-maven-video-skills/maven-reels/extras/remocn/plugins/remocn/skills/changelog/SKILL.md` |
| remocn | Maven Video Skills | `skills/20-maven-video-skills/maven-reels/extras/remocn/plugins/remocn/skills/remocn/SKILL.md` |
| studio | Maven Video Skills | `skills/20-maven-video-skills/maven-reels/extras/remocn/plugins/remocn/skills/studio/SKILL.md` |
| video | Maven Video Skills | `skills/20-maven-video-skills/maven-reels/extras/remocn/plugins/remocn/skills/video/SKILL.md` |
| maven-toon | Maven Video Skills | `skills/20-maven-video-skills/maven-toon/SKILL.md` |
| what-if-free-skill | Maven Video Skills | `skills/20-maven-video-skills/what-if-free-skill/SKILL.md` |
| resolui-motion-sound | Maven Video Skills + Resolui | `skills/20-maven-video-skills/resolui-motion-sound/SKILL.md` |
