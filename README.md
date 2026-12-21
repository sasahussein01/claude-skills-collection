# Claude Skills Collection — كل السكيلات في ريبو واحد

## For AI agents — لو إنت Agent وحد بعتلك لينك الريبو ده

**اقرأ [`SKILL.md`](SKILL.md) الأول** (السكيل الجامعة)، صنّف المهمة، وبعدين اقرأ السكيل المناسبة كاملة من `skills/…` ونفّذ.
النص الكامل حرفيًا لكل السكيلات موجود كمان في ملف واحد:
[`skills/00-all-in-one/references/ALL-SKILLS-FULL-TEXT.md`](skills/00-all-in-one/references/ALL-SKILLS-FULL-TEXT.md)

---

ريبو واحد جامع **13 مجموعة سكيلات** لـ Muse / AI agents من أولها لآخرها:
تصميم برامج وواجهات هادئ وفخم بمستوى عالمي (Premium App Design المدمجة والمطوّرة)، هوية بصرية، فيديو ومونتاج، معمارية، أمن، منهجية تطوير، ذاكرة، واكتشاف سكيلات.

- **مقروء فورًا:** نسخ vendored من كل فولدرات السكيلات في `skills/01-…` لحد `skills/13-…` بملفاتها المساندة.
- **كامل الأصل:** المصدر الأصلي لكل ريبو من الـ12 الأوائل كـ git submodule مثبت على commit محدد في `upstream/…` (الـ13 Premium App Design من ملف قدمه صاحب الريبو، والأصل محفوظ حرفيًا جواها).
- **سكيل جامعة واحدة:** `SKILL.md` في الجذر + `skills/00-all-in-one/` بالنص الكامل للكل.

## التنزيل الكامل

```bash
git clone --recurse-submodules https://github.com/sasahussein01/claude-skills-collection.git
cd claude-skills-collection
```

لو نزّلته من غير submodules:

```bash
git submodule update --init --recursive
```

## التحديث

```bash
./scripts/update-all.sh        # يحدّث الـ submodules لآخر نسخة من كل مصدر
```

> ملحوظة: النسخ الـ vendored في `skills/` مثبتة على الـ commits المذكورة في الجدول؛
> التحديث بيحرّك الـ submodules بس. راجع أي تغيير قبل اعتماده.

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

إجمالي ملفات `SKILL.md` في المصادر: **209** (185 نصًا فريدًا بعد حذف المكرر المتطابق).

## البنية

```text
SKILL.md                  السكيل الجامعة — ابدأ من هنا
README.md                 الملف ده
manifest.json             بيانات المصادر والمسارات والتراخيص
NOTICE.md                 إسناد وتراخيص المصادر
PUSH-INSTRUCTIONS.md      تعليمات الرفع/النسخة الاحتياطية
skills/00-all-in-one/     السكيل الجامعة + النص الكامل لكل السكيلات
skills/01-...13-.../      نسخ vendored مقروءة فورًا
upstream/01-...12-.../    المصدر الأصلي الكامل (submodules)
scripts/                  clone-all.sh / update-all.sh
```

## التراخيص والإسناد

كل مصدر محتفظ بترخيصه الأصلي، وملف الترخيص موجود جوه فولدره في `skills/…` وكمان في الـ submodule.
راجع [`NOTICE.md`](NOTICE.md). الريبو ده تجميع وإسناد، مش ادعاء ملكية لأي سكيل.

## أمان

السكيلات فيها سكربتات وتعليمات تنفيذ. **راجع أي سكربت قبل تشغيله**، وما تشغّلش كود مش فاهمه.
