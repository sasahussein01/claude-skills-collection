# تعليمات الرفع والاستخدام

الريبو اتعمل خلاص على GitHub (private):
**https://github.com/sasahussein01/claude-skills-collection**

وملف الـ zip (`claude-skills-collection.zip`) نسخة احتياطية / offline من نفس الريبو شاملة فولدر `.git`.

## لو عايز ترفع النسخة دي بنفسك من الـ zip

```bash
unzip claude-skills-collection.zip
cd claude-skills-collection
git remote add origin https://github.com/sasahussein01/claude-skills-collection.git
git branch -M main
git push -u origin main
```

> لو الريبو على GitHub فيه commit ابتدائي (README) ورفض الـ push،
> ادفع بـ `git push -u origin main --force-with-lease` بعد ما تتأكد إن مفيش شغل تاني عليه،
> أو ادمج الأول بـ `git pull --rebase origin main`.

## تنزيل كل حاجة كاملة (الـ12 كلهم)

```bash
git clone --recurse-submodules https://github.com/sasahussein01/claude-skills-collection.git
```

كده هينزل: السكيل الجامعة + النسخ المقروءة في `skills/` + المصدر الأصلي الكامل في `upstream/`.

## تبعت اللينك لـ Agent مصمم برامج

ابعتله لينك الريبو وقوله: "اقرأ SKILL.md الأول وبعدين السكيل المناسبة للمهمة ونفّذ".
الريبو مهيأ لكده: جدول توجيه حسب نوع المهمة (تصميم، مونتاج، أمن، تطوير...).
