
---
title: "فرهنگ جامع گویش بختیاری"
subtitle: "Comprehensive Dictionary of the Bakhtiari Dialect"
author: " Habibi- Badi hamidreza"
lang: fa
dir: rtl
---

# معرفی پروژه {#intro}

«فرهنگ جامع گویش بختیاری» نخستین پلتفرم دیجیتال جامع برای مستندسازی، حفظ و انتشار گویش بختیاری است.
این پروژه با همکاری ۱۹ گویشور بومی از بیش از ۹ منطقه، بیش از ۲٬۳۶۵ مدخل واژگانی با آوانگاری IPA،
صرف افعال، فولکلور غنی و آرشیو صوتی استاندارد ELAR را در ۳۱ فصل و ۳ پیوست سازمان داده است.

::: en
The Comprehensive Dictionary of the Bakhtiari Dialect is the first comprehensive digital platform
for documenting, preserving and disseminating the Bakhtiari dialect.
:::

# زیرساخت فنی {#infra}

- API اختصاصی
- پایگاه داده ۱۸ جدوله
- هوش مصنوعی مبتنی بر RAG + LoRA
- PWA و اپلیکیشن موبایل

# استانداردهای علمی {#standards}

| استاندارد | مقدار |
|---|---|
| LMF / TEI / CLDF | پشتیبانی کامل |
| Glottolog | bakh1245 |
| ISO 639-3 | bqi |
| مجوز | CC-BY-4.0 |

# بروزرسانی پروژه {#updates}

| بخش | وضعیت |
|---|---|
| مدخل‌های واژگانی | ۲٬۳۶۵ مدخل با آوانگاری IPA |
| آرشیو صوتی ELAR | [تعداد] فایل |
| فولکلور | [تعداد] مورد |
| زیرساخت | API فعال، PWA، اپ موبایل |
| ثبت یونسکو | در حال آماده‌سازی |

# تصحیح و مستندسازی مدخل‌ها {#corrections}

واژه‌های «دَرَک» و «دِلَک» در گویش بختیاری به معنای «فهمیدن و درک کردن» نیستند.
معادل کارکردی «درک کردن» در بختیاری «دَسگیر آویدَن» است.

### دَرَک / darak {.entry}

`/daˈrak/` — «چوب»، به‌ویژه چوب بلوط. کنایه: **بی‌دَرَک** — نپخته و کم‌تجربه.

::: warn
⚠ هم‌ریخت گمراه‌کننده با فارسی «درک» (فهم). معنای «فهمیدن» ندارد.
:::

### دِلَک / delak {.entry}

`/deˈlak/` — سپر و محافظ؛ تکیه‌گاه؛ نوعی پوشاک محلی زنان بختیاری.

::: warn
⚠ هم‌ریخت گمراه‌کننده با فارسی «درک». معنای «فهمیدن» ندارد.
:::

### دَسگیر آویدَن / dasgir âvidan {.entry}

`/dæsˈgir ɒːviˈdæn/` — متوجه شدن، درک کردن. مثال: «دَسگیرِت آوید؟» — «متوجه شدی؟»

# یادداشت فنی پایگاه داده {#db-note}

در جدول `lexeme` سه مدخل جدا نگه داشته شوند؛ در جدول `sense` صفت `false_friend=1` ثبت شود.
در TEI از `<note type="false-friend">` استفاده شود.

# کتاب‌نامه {#refs}

- Anonby, E. & Asadi, A. (2014). *Bakhtiari: A Vanishing Iranian Language*. Carleton University.
- Lecoq, P. (1989). Les dialectes du sud-ouest de l'Iran. In *Compendium Linguarum Iranicarum*.
- TEI Consortium (2024). *TEI P5 Guidelines*.
- Forkel, R. et al. (2018). CLDF. *Scientific Data* 5, 180205.
- UNESCO (2003). *Convention for the Safeguarding of ICH*.
