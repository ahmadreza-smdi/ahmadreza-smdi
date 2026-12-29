# داده‌های ارزیابی هوش مصنوعی در کسب‌وکار · ۴۲ فایل CSV از ۱۸ پژوهش

[احمدرضا صمدی](https://a-samadi.com/fa/about.html) · [English](README.md) · [العربية](README.ar.md)

[یافتن جدول](#tables) · [دانلود راهنما و آزمون رزرو (ZIP)](https://raw.githubusercontent.com/ahmadreza-smdi/ahmadreza-smdi/main/docs/reading/business-ai/data/Samadi-Business-AI-Data-1.1.zip) · [فهرست ماشین‌خوان](datapackage.json)

## چطور ممکن است همهٔ پاسخ‌ها درست ثبت شده باشند اما گزارش ۷۲ رزرو اشتباه باشد؟

در آزمون فرضی رزرو احمدرضا صمدی، گزارش می‌تواند هر ۵۶۰ پاسخ و نتیجهٔ قبولی یا رد هر ۲۸۰ اجرا را درست نشان دهد اما در ۷۲ اجرا، افراد ثبت‌شده در تقویم را اشتباه گزارش کند. کافی است هنگام خواندن رویدادها نام دو قاعده جابه‌جا شود.

**یک ترتیب را امتحان کنید.** دو نفر یک وقت مشترک می‌خواهند. در ترتیب `ABABABAB` دو نفر به نوبت وقت را می‌بینند، دوباره بررسی می‌کنند، برای ثبت آن اقدام می‌کنند و پاسخ می‌گیرند. در هر دو قاعده هر دو نفر پاسخ مثبت می‌گیرند.

| قاعده | چه کسی پاسخ مثبت گرفت؟ | رزرو چه کسی ثبت شد؟ | مشکل چه بود؟ |
|---|---|---|---|
| `again` · دو بار بررسی | هر دو | هر دو | تقویم برای یک وقت دو رزرو پذیرفت. |
| `unique` · فقط یک رزرو | هر دو | نفر اول | تقویم رزرو نفر دوم را نپذیرفت اما به او گفتند بیاید. |

در حالت اول باید تعداد رزروهای یک وقت محدود شود. در حالت دوم پاسخ باید به نتیجهٔ ثبت در تقویم وابسته باشد. از روی پاسخ‌ها به تنهایی ممکن است تیم سراغ اصلاح اشتباه برود.

هر قاعده از این دو، در ۳۴ مورد از ۷۰ ترتیب رویداد قبول می‌شود و ۱۰۶ پاسخ مثبت می‌دهد. در ۳۶ ترتیب، رزروهای ثبت‌شده متفاوت‌اند. جابه‌جایی نام دو قاعده ۱۴۰ اجرا را به قاعدهٔ اشتباه نسبت می‌دهد. در ۷۲ اجرا، یعنی ۳۶ مورد برای هر قاعده، فهرست افراد ثبت‌شده تغییر می‌کند.

**اتصال فایل‌ها را بررسی کنید.** هر رویداد را با دو ستون `order` و `rule` به نتیجه وصل کنید. هر نتیجه هشت رویداد دارد. استفاده از `order` به تنهایی به جای ۲۲۴۰ ردیف، ۸۹۶۰ ردیف می‌دهد. با جابه‌جایی نام‌ها هنوز ۲۲۴۰ ردیف داریم. افراد ثبت‌شده و پاسخ‌های پایانی هر اجرا را هم با نتیجه مقایسه کنید.

[پژوهش اصلی رزرو](https://a-samadi.com/fa/studies/ai-booking-confirmations/) · [هر ۲۴ حالت انتساب قواعد](permutations.csv)

چهار ستون اول نشان می‌دهند برای هر قاعده از رویدادهای کدام قاعده استفاده شده است. فقط دو حالت همهٔ پاسخ‌ها و نتایج قبولی را حفظ می‌کنند. از این دو، فقط حالت اصلی همهٔ رزروهای ثبت‌شده را هم حفظ می‌کند. اختلاف‌ها بر حسب تعداد اجرا هستند. خطاها را برای آزمایش ساختیم. هیچ مدل یا فروشنده یا سامانهٔ رزرو واقعی ارزیابی نشده است.

## استفاده از فایل‌ها

فایل ZIP را استخراج کنید. در همان پوشه با پایتون نسخهٔ ۳٫۱۰ یا جدیدتر دستورهای زیر را اجرا کنید. برنامه فقط از کتابخانهٔ استاندارد استفاده می‌کند و به شبکه وصل نمی‌شود.

~~~sh
python3 tables.py --lang fa --find unsupported_yes
python3 tables.py --lang fa --identify outcomes.csv
python3 tables.py --booking
python3 -m unittest -v
~~~

دستور اول یک ستون را پیدا می‌کند. دومی بایت‌های فایل ذخیره‌شده را حتی پس از تغییر نام تطبیق می‌دهد. سومی ۲۴ مقایسه را بازسازی می‌کند و آخری آزمون‌ها را اجرا می‌کند. دو فایل رزرو در بسته هستند. بقیهٔ جدول‌ها را از پیوندهای اصلی دریافت کنید.

<a name="tables"></a>

## کدام جدول برای سنجش زمان بازبینی مناسب است؟

هر دو فایل ۴۴ ردیف دارند و هر ردیف یک حالت فرضی را نشان می‌دهد. برای جست‌وجوی ملک از `review-lookup.csv` استفاده کنید. در ۹۰۰ پرسش فارسی با ارقامی مثل 357، بررسی حداکثر شش شناسه در مجموع ۱۳٬۶۷۰ ثانیه کمتر از مراجعهٔ مستقیم به همهٔ پرونده‌ها زمان می‌برد. برای هر شناسه پنج ثانیه و برای هر مراجعه به پرونده یک دقیقه در نظر گرفتیم.

برای هزینهٔ تلاش دوباره از `review-minutes.csv` استفاده کنید. وقتی سه نقشه و هفت عکس پذیرفته می‌شوند، با ۳۲ دقیقه بازبینی و دستمزد ساعتی ۳۰ دلار، هزینهٔ تلاش دوباره و کار دستی برابر است. با یک دقیقه بازبینی بیشتر، تلاش دوباره نیم دلار گران‌تر می‌شود. زمان‌ها و قیمت‌ها فرضی‌اند.

برای ارجاع، شناسهٔ دقیق جدول را وارد کنید. دستور زیر عنوان پژوهش، پیوند پژوهش و فایل CSV و اثر انگشت فایل را نمایش می‌دهد. منابع اصلی داده را هم در متن پژوهش بررسی کنید.

~~~sh
python3 tables.py --lang fa --cite ai-property-id-search-review-lookup
python3 tables.py --lang fa --cite ai-retry-cost-review-minutes
~~~

## جدول‌ها

هر ردیف ممکن است برآورد یک پیمایش، یک رویداد فرضی یا یک مقایسه باشد. جمع زدن تعداد ردیف‌های فایل‌های متفاوت معنای واحدی ندارد. برای نمونه هر سه فایل بخشی با نام `figures.csv` شش ردیف و نام ستون‌های یکسان دارند. پیش از استناد، بخش اقتصادی یا تطابق فایل را بررسی کنید.

### رزرو و انتخاب فروشنده

| فایل CSV | تعداد ردیف | معنای هر ردیف | پژوهش |
|---|---:|---|---|
| [outcomes.csv](https://a-samadi.com/studies/ai-booking-confirmations/outcomes.csv) | 280 | نتیجهٔ نهایی یک ترتیب رویداد و قاعده | [پژوهش](https://a-samadi.com/fa/studies/ai-booking-confirmations/) |
| [steps.csv](https://a-samadi.com/studies/ai-booking-confirmations/steps.csv) | 2,240 | یک رویداد از اجرای رزرو | [پژوهش](https://a-samadi.com/fa/studies/ai-booking-confirmations/) |
| [two-checks.csv](https://a-samadi.com/studies/ai-vendor-scorecard/two-checks.csv) | 672 | دو بررسی منتخب در یک سناریوی فرضی | [پژوهش](https://a-samadi.com/fa/studies/ai-vendor-scorecard/) |
| [case-coverage.csv](https://a-samadi.com/studies/ai-vendor-scorecard/case-coverage.csv) | 36 | یک جفت سفارش حذف‌شدهٔ نانوایی | [پژوهش](https://a-samadi.com/fa/studies/ai-vendor-scorecard/) |
| [pilot-outcomes.csv](https://a-samadi.com/studies/ai-vendor-scorecard/pilot-outcomes.csv) | 144 | سفارش‌های حذف‌شده با دو نتیجهٔ نهایی | [پژوهش](https://a-samadi.com/fa/studies/ai-vendor-scorecard/) |
| [answers-en.csv](https://a-samadi.com/studies/ai-instruction-test/answers-en.csv) | 24 | ورودی انگلیسی و اقدام مورد انتظار | [English](https://a-samadi.com/studies/ai-instruction-test/) |
| [answers-fa.csv](https://a-samadi.com/studies/ai-instruction-test/answers-fa.csv) | 24 | ورودی فارسی و اقدام مورد انتظار | [پژوهش](https://a-samadi.com/fa/studies/ai-instruction-test/) |
| [answers-ar.csv](https://a-samadi.com/studies/ai-instruction-test/answers-ar.csv) | 24 | ورودی عربی و اقدام مورد انتظار | [العربية](https://a-samadi.com/ar/studies/ai-instruction-test/) |

### بررسی سند و استناد

| فایل CSV | تعداد ردیف | معنای هر ردیف | پژوهش |
|---|---:|---|---|
| [breakdown.csv](https://a-samadi.com/studies/ai-document-conflicts/breakdown.csv) | 161 | تعداد در یک وضعیت و دستهٔ پاسخ | [پژوهش](https://a-samadi.com/fa/studies/ai-document-conflicts/) |
| [limits.csv](https://a-samadi.com/studies/ai-summary-missing-clauses/limits.csv) | 4 | پوشش در یک سقف تعداد رکورد | [پژوهش](https://a-samadi.com/fa/studies/ai-summary-missing-clauses/) |
| [citations.csv](https://a-samadi.com/studies/ai-citation-stability/citations.csv) | 24 | یک جفت پاسخ و منابع آن‌ها | [پژوهش](https://a-samadi.com/fa/studies/ai-citation-stability/) |
| [pass-rates.csv](https://a-samadi.com/studies/ai-document-accuracy/pass-rates.csv) | 40 | تعداد قبولی برای یک تنظیم و آستانه | [پژوهش](https://a-samadi.com/fa/studies/ai-document-accuracy/) |
| [same-average.csv](https://a-samadi.com/studies/ai-document-accuracy/same-average.csv) | 72 | دو امتیاز فرضی برای یک سند | [پژوهش](https://a-samadi.com/fa/studies/ai-document-accuracy/) |
| [schema-results.csv](https://a-samadi.com/studies/ai-document-accuracy/schema-results.csv) | 216 | سند و سامانه در یک نسخه از طرح‌واره | [پژوهش](https://a-samadi.com/fa/studies/ai-document-accuracy/) |
| [field-agreement.csv](https://a-samadi.com/studies/ai-document-accuracy/field-agreement.csv) | 432 | مقایسهٔ فیلدها برای سند، جفت و قاعده | [پژوهش](https://a-samadi.com/fa/studies/ai-document-accuracy/) |

### جست‌وجو و آگهی‌های ملک

| فایل CSV | تعداد ردیف | معنای هر ردیف | پژوهش |
|---|---:|---|---|
| [case357.csv](https://a-samadi.com/studies/ai-property-id-search/case357.csv) | 54 | بازهٔ رتبهٔ ملک ۳۵۷ در یک جست‌وجو | [پژوهش](https://a-samadi.com/fa/studies/ai-property-id-search/) |
| [from_ascii_10.csv](https://a-samadi.com/studies/ai-property-id-search/from_ascii_10.csv) | 36 | تغییر ده نتیجهٔ اول در مقایسه با ارقام لاتین | [پژوهش](https://a-samadi.com/fa/studies/ai-property-id-search/) |
| [depths.csv](https://a-samadi.com/studies/ai-property-id-search/depths.csv) | 324 | شمارش نتایج در یک تنظیم و طول فهرست | [پژوهش](https://a-samadi.com/fa/studies/ai-property-id-search/) |
| [ranks.csv](https://a-samadi.com/studies/ai-property-id-search/ranks.csv) | 48,600 | بازهٔ رتبه برای یک منبع و تنظیم جست‌وجو | [پژوهش](https://a-samadi.com/fa/studies/ai-property-id-search/) |
| [paired_ids.csv](https://a-samadi.com/studies/ai-property-id-search/paired_ids.csv) | 1,800 | رتبهٔ قبل و بعد برای یک ملک و حالت | [پژوهش](https://a-samadi.com/fa/studies/ai-property-id-search/) |
| [review-lookup.csv](https://a-samadi.com/studies/ai-property-id-search/review-lookup.csv) | 44 | زمان فرضی جست‌وجو به تفکیک زبان پرسش، نوع رقم و سقف تعداد نتایج | [پژوهش](https://a-samadi.com/fa/studies/ai-property-id-search/) |
| [listing-covers.csv](https://a-samadi.com/studies/ai-property-id-search/listing-covers.csv) | 12 | یک چیدمان عکس‌های ملک | [پژوهش](https://a-samadi.com/fa/studies/ai-property-id-search/) |
| [review-work.csv](https://a-samadi.com/studies/ai-property-id-search/review-work.csv) | 22 | حجم بررسی در یک زبان، شکل رقم و سقف نمایش | [پژوهش](https://a-samadi.com/fa/studies/ai-property-id-search/) |
| [same-total.csv](https://a-samadi.com/studies/ai-multilingual-search-evaluation/same-total.csv) | 64 | یک حالت توزیع نتایج مساوی | [پژوهش](https://a-samadi.com/fa/studies/ai-multilingual-search-evaluation/) |
| [review-order.csv](https://a-samadi.com/studies/ai-multilingual-search-evaluation/review-order.csv) | 60 | وزن زیان و جایگاه پرسش ۰۹۵ | [پژوهش](https://a-samadi.com/fa/studies/ai-multilingual-search-evaluation/) |
| [export-depth.csv](https://a-samadi.com/studies/ai-multilingual-search-evaluation/export-depth.csv) | 5 | شمارش در یک اندازهٔ خروجی | [پژوهش](https://a-samadi.com/fa/studies/ai-multilingual-search-evaluation/) |
| [repair-checks.csv](https://a-samadi.com/studies/ai-multilingual-search-evaluation/repair-checks.csv) | 133 | یک ویرایش پیشنهادی آزمایش‌شده | [پژوهش](https://a-samadi.com/fa/studies/ai-multilingual-search-evaluation/) |

### زمان، هزینه و خرید دوباره

| فایل CSV | تعداد ردیف | معنای هر ردیف | پژوهش |
|---|---:|---|---|
| [summary.csv](https://a-samadi.com/studies/ai-repeat-purchase/summary.csv) | 3 | نتایج مدل‌ها برای یک اندازهٔ فهرست مشتریان | [پژوهش](https://a-samadi.com/fa/studies/ai-repeat-purchase/) |
| [schedules.csv](https://a-samadi.com/studies/ai-time-savings/schedules.csv) | 20 | برنامهٔ زمانی و روش محاسبهٔ دستمزد | [پژوهش](https://a-samadi.com/fa/studies/ai-time-savings/) |
| [handoffs.csv](https://a-samadi.com/studies/ai-retry-cost/handoffs.csv) | 11 | ترکیبی از اصلاحات گران و ارزان | [پژوهش](https://a-samadi.com/fa/studies/ai-retry-cost/) |
| [review-minutes.csv](https://a-samadi.com/studies/ai-retry-cost/review-minutes.csv) | 44 | هزینهٔ فرضی تلاش دوباره بر اساس ترکیب نقشه‌ها و عکس‌ها و مجموع دقایق بازبینی | [پژوهش](https://a-samadi.com/fa/studies/ai-retry-cost/) |
| [tickets.csv](https://a-samadi.com/studies/ai-cost-per-resolution/tickets.csv) | 24 | یک مسئلهٔ پشتیبانی در یک طرح | [پژوهش](https://a-samadi.com/fa/studies/ai-cost-per-resolution/) |
| [seven-quotes.csv](https://a-samadi.com/studies/ai-cost-per-resolution/seven-quotes.csv) | 7 | یک حالت تخصیص قیمت به مسائل | [پژوهش](https://a-samadi.com/fa/studies/ai-cost-per-resolution/) |

### استفاده از هوش مصنوعی در بنگاه‌ها

| فایل CSV | تعداد ردیف | معنای هر ردیف | پژوهش |
|---|---:|---|---|
| [groups.csv](https://a-samadi.com/studies/business-ai-adoption/groups.csv) | 1,192 | گروه پیمایش به تفکیک سال و کاربرد | [پژوهش](https://a-samadi.com/fa/studies/business-ai-adoption/) |
| [flags.csv](https://a-samadi.com/studies/business-ai-adoption/flags.csv) | 3,024 | هشدار برای یک گروه و ستون | [پژوهش](https://a-samadi.com/fa/studies/business-ai-adoption/) |
| [dictionary.csv](https://a-samadi.com/studies/business-ai-adoption/dictionary.csv) | 146 | تعریف یک کد | [پژوهش](https://a-samadi.com/fa/studies/business-ai-adoption/) |
| [country-waves.csv](https://a-samadi.com/studies/business-ai-adoption/country-waves.csv) | 65 | کشور در یک دور پیمایش | [پژوهش](https://a-samadi.com/fa/studies/business-ai-adoption/) |
| [countries.csv](https://a-samadi.com/studies/ai-adoption-gap/countries.csv) | 28 | منطقه در مقایسهٔ اندازهٔ بنگاه‌ها | [پژوهش](https://a-samadi.com/fa/studies/ai-adoption-gap/) |
| [figures.csv](https://a-samadi.com/studies/ai-real-estate-eu/figures.csv) | 6 | یک مقدار پیمایش در مقایسهٔ بخش املاک | [پژوهش](https://a-samadi.com/fa/studies/ai-real-estate-eu/) |
| [figures.csv](https://a-samadi.com/studies/ai-construction-eu/figures.csv) | 6 | یک مقدار پیمایش در مقایسهٔ بخش ساخت‌وساز | [پژوهش](https://a-samadi.com/fa/studies/ai-construction-eu/) |
| [figures.csv](https://a-samadi.com/studies/ai-transport-storage-eu/figures.csv) | 6 | یک مقدار پیمایش در مقایسهٔ حمل‌ونقل و انبارداری | [پژوهش](https://a-samadi.com/fa/studies/ai-transport-storage-eu/) |
| [eu-ai-share-checks.csv](https://a-samadi.com/studies/eu-ai-share-checks.csv) | 6 | یک صنعت یا گروه مقایسه و کاربرد | [پژوهش 1](https://a-samadi.com/fa/studies/ai-real-estate-eu/) · [پژوهش 2](https://a-samadi.com/fa/studies/ai-construction-eu/) · [پژوهش 3](https://a-samadi.com/fa/studies/ai-transport-storage-eu/) |

## دامنه و استناد

[احمدرضا صمدی](https://a-samadi.com/fa/about.html) این راهنما را در ۳۰ دسامبر ۲۰۲۶ از پیوندهای CSV در ۵۰ نسخهٔ زبانی از ۱۸ پژوهش دارای فرادادهٔ مجموعه‌داده تهیه کرده است. هر نشانی یک بار آمده است. برای روش، منابع و محدودیت‌ها به صفحهٔ پژوهش مراجعه کنید. در نبود نسخهٔ فارسی، پیوند به زبان موجود است. ترجمهٔ پژوهش زبان ستون‌های اصلی را تغییر نمی‌دهد.

[فهرست داده‌ها](datapackage.json) تعداد بایت‌ها، مقدار SHA-256، صفحه‌های منبع و نام دقیق ستون‌ها را ثبت می‌کند. سلول‌ها متنی‌اند. `recordCount` تعداد ردیف‌های داده بدون سرستون و `rowMeaning` معنای هر ردیف به سه زبان است. دریافت فهرست، داده‌ها را دانلود نمی‌کند. تغییر نسخه یا حتی تغییر پایان خط می‌تواند مانع تطابق شود. تطابق فقط یکسان بودن فایل را نشان می‌دهد.

برای هر یافته به پژوهش و دادهٔ اصلی ارجاع دهید. برای این مقایسه نام احمدرضا صمدی، عنوان «داده‌های ارزیابی هوش مصنوعی در کسب‌وکار»، نسخهٔ ۱٫۱، [پیوند راهنما](https://github.com/ahmadreza-smdi/ahmadreza-smdi/blob/main/docs/reading/business-ai/data/README.fa.md) و تاریخ دسترسی را بیاورید. شرایط منابع اصلی برقرار است و فهرست مجوز تازه‌ای نمی‌دهد. با کمک هوش مصنوعی و بدون بازبینی مستقل تهیه شده است.
