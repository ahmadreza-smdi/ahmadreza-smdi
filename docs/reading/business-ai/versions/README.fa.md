# برای کدام نتیجهٔ هوش مصنوعی در کسب‌وکار به چه منبعی ارجاع بدهم؟

[احمدرضا صمدی](https://a-samadi.com/fa/about.html) · [English](https://github.com/ahmadreza-smdi/ahmadreza-smdi/blob/main/docs/reading/business-ai/versions/README.md) · [العربية](https://github.com/ahmadreza-smdi/ahmadreza-smdi/blob/main/docs/reading/business-ai/versions/README.ar.md)

تأمین‌کننده امتیاز **۹۷٫۰۲ درصد** را نشان می‌دهد. چند فایل امتیاز کامل گرفتند؟ **۳۱ فایل از ۷۲ فایل**. برای بررسی عملکرد سامانهٔ پشتیبان روی همین فایل‌ها، مطالعهٔ دوم را بخوانید. هر دو نتیجه از یک مجموعهٔ آزمون به دست آمده‌اند.

**برای ارجاع به یک نتیجه**، روی پرسش بزنید تا همان نسخهٔ منبع باز شود. پیوند کنار نام فایل به صفحهٔ انتشار می‌رود. برای نرم‌افزار مدیریت منابع، فایل فشرده را باز کنید و از پوشهٔ قالب دلخواه فقط فایل هم‌نام را وارد کنید.

**هر ۱۵ منبع در یک فایل** · یکی از سه قالب را انتخاب کنید.

[منابع جداگانه (ZIP)](https://raw.githubusercontent.com/ahmadreza-smdi/ahmadreza-smdi/main/docs/reading/business-ai/versions/Samadi-15-individual.zip) · [RIS](https://raw.githubusercontent.com/ahmadreza-smdi/ahmadreza-smdi/main/docs/reading/business-ai/versions/Samadi-15.ris) · [BibTeX](https://raw.githubusercontent.com/ahmadreza-smdi/ahmadreza-smdi/main/docs/reading/business-ai/versions/Samadi-15.bib) · [CSL-JSON](https://raw.githubusercontent.com/ahmadreza-smdi/ahmadreza-smdi/main/docs/reading/business-ai/versions/Samadi-15.csl.json)

هر سه راهنما از همان ۱۵ عنوان انگلیسی استفاده می‌کنند. آن‌ها را فقط یک بار وارد کنید. این نسخه‌های گیت‌هاب به مجموعهٔ قبلی ۲۴ اثر اضافه می‌شوند. برخی مقاله‌های وب‌سایت همان آزمایش‌ها را توضیح می‌دهند. داده‌های مشترک را یک بار بشمارید. اگر نسخه‌ای را قبلاً جداگانه وارد کرده‌اید، برچسب انتشار را بررسی کنید.

## دقت پردازش اسناد و مقایسهٔ تأمین‌کنندگان

### [آیا دقت ۹۷٫۰۲ درصد یعنی از هر صد سند، ۹۷ سند بی‌نقص بوده‌اند؟](https://github.com/ahmadreza-smdi/ai-decision-check/blob/991d8b4b14545291ae92b1b9dbd520b7e35a8f8e/document-scores/README.fa.md)

خیر. میانگین امتیاز DocuPipe high در ۷۲ فایل DocuBench برابر با ۹۷٫۰۲ درصد بود. فقط ۳۱ فایل امتیاز کامل گرفتند. امتیاز هر فایل را جداگانه بخواهید.

`Samadi2026Scores` · [document-scores-v1.0.0](https://github.com/ahmadreza-smdi/ai-decision-check/releases/tag/document-scores-v1.0.0)

### [اگر فقط استخراج‌های ناموفق را تکرار کنیم چه می‌شود؟](https://github.com/ahmadreza-smdi/ai-decision-check/blob/6daeca0dbd5ba57c155eece890c5f50a69aefc89/document-fallback/README.fa.md)

در همان ۷۲ فایل، پس از جایگزینی هر هفت اجرای ناموفق با خروجی سامانهٔ پشتیبان، ۲۵ فایل هنوز زیر ۹۵ درصد بودند. اجرای اول برای هر ۲۵ مورد موفقیت گزارش کرده بود. از موارد موفق هم نمونه بگیرید.

`Samadi2026Fallback` · [document-fallback-v1.0.0](https://github.com/ahmadreza-smdi/ai-decision-check/releases/tag/document-fallback-v1.0.0)

### [ممکن است هر دو تأمین‌کننده ۸۰ فاکتور از ۱۰۰ فاکتور را بپذیرند و در ۴۰ مورد اختلاف داشته باشند؟](https://github.com/ahmadreza-smdi/ai-workflow-cost/blob/b06230c2d9cc61a712d54ebf2d77b85e3eb168ef/examples/overlap/fa.md)

بله. در این مثال، ۶۰ تأیید مشترک است و هر طرف ۲۰ فاکتور را می‌پذیرد که طرف دیگر رد می‌کند. پیش از تغییر تأمین‌کننده، شناسهٔ فاکتورها را تطبیق دهید.

`Samadi2026Overlap` · [v0.2.0](https://github.com/ahmadreza-smdi/ai-workflow-cost/releases/tag/v0.2.0)

### [اگر همهٔ اختلاف‌ها را بررسی کنیم، چه خطایی از قلم می‌افتد؟](https://github.com/ahmadreza-smdi/ai-decision-check/blob/f1d0ed00c41568b16d38f79e0c7f5bc837001383/vendors/fa.md)

در دو آزمون فرضی، هر سامانه ۹ پاسخ درست از ۱۲ پاسخ داشت. هر دو در پروندهٔ C28 با وجود نبود شناسهٔ یک پالت، کامل بودن بار را تأیید کردند. بررسی چهار اختلاف این خطا را آشکار نمی‌کند.

`Samadi2026Vendors` · [vendor-scorecard-v1.0.0](https://github.com/ahmadreza-smdi/ai-decision-check/releases/tag/vendor-scorecard-v1.0.0)

## هزینه و کار ناتمام

### [آیا تیمی که ۲۴ دلار خرج کرده می‌تواند کار را ارزان‌تر از تیمی تمام کند که ۲۰ دلار خرج کرده است؟](https://github.com/ahmadreza-smdi/ai-workflow-cost/blob/d0755d11302e46ef74ca8b9705e2ec1e3157f043/examples/completion/README.fa.md)

بله. هر تیم دو درخواست از چهار درخواست را بسته است. با قیمت‌های فرضی پیشنهاد اول، تفاوت کارهای باقی‌مانده باعث می‌شود هزینهٔ نهایی تیم اول ۲ دلار کمتر شود.

`Samadi2026Finish` · [completion-cost-v1.0.0](https://github.com/ahmadreza-smdi/ai-workflow-cost/releases/tag/completion-cost-v1.0.0)

### [آیا یک سنت می‌تواند انتخاب طرح پشتیبانی ارزان‌تر را عوض کند؟](https://github.com/ahmadreza-smdi/ai-workflow-cost/blob/3a35662475196305d712bfe418c3e300bde822e5/examples/resolution/README.fa.md)

در هر طرح، یک مورد منتظر تأیید رفع مشکل است. با قیمت فرضی ۷۴٫۶۶ دلار برای کل کار، هزینهٔ طرح دوم به ازای هر رفع مشکل تأییدشده در هر چهار حالت کمتر است. در ۷۴٫۶۷ دلار، طرح اول می‌تواند ارزان‌تر باشد.

`Samadi2026Pending` · [resolution-cost-v1.0.0](https://github.com/ahmadreza-smdi/ai-workflow-cost/releases/tag/resolution-cost-v1.0.0)

### [برای صرفه‌جویی چند تلاش مجدد باید موفق باشد؟](https://github.com/ahmadreza-smdi/ai-workflow-cost/blob/dd9754f59516a084d2d27d3eec8e9c2a2f0afe65/examples/retry-cost/README.fa.md)

فرض کنید هر یک از ۷۵ تلاش مجدد یک دلار هزینه دارد و هر نتیجهٔ پذیرفته‌شده ۸ دلار از هزینهٔ کار دستی کم می‌کند. با ۹ موفقیت، ۳ دلار بیشتر می‌پردازید. با ۱۰ موفقیت، ۵ دلار صرفه‌جویی می‌کنید. هر دو قیمت را با هزینه‌های خودتان جایگزین کنید.

`Samadi2026Retry` · [retry-cost-v1.0.0](https://github.com/ahmadreza-smdi/ai-workflow-cost/releases/tag/retry-cost-v1.0.0)

## عکس و شناسهٔ ملک

### [آیا تطبیق عکس بدون مقایسهٔ شناسه‌ها می‌تواند امتیاز ۸ از ۸ بگیرد؟](https://github.com/ahmadreza-smdi/ai-decision-check/blob/731d6092fbe51804183e6d76f2674ddc97678a90/property/order/README.fa.md)

در این مثال فرضی، قاعده‌ای که از هر ردیف فقط یک فیلد می‌خواند دو دور اول را بی‌خطا می‌گذراند و در دور سوم صفر از چهار می‌گیرد. قاعده را ثابت نگه دارید و ترتیب را عوض کنید.

`Samadi2026PhotoOrder` · [photo-retest-v1.0.0](https://github.com/ahmadreza-smdi/ai-decision-check/releases/tag/photo-retest-v1.0.0)

### [چرا ملک ۳۵۷ از ده نتیجهٔ اول ناپدید شد؟](https://github.com/ahmadreza-smdi/ai-decision-check/blob/3dbddf06dd332d6aa77acbc9a36907a5eeec6379/property/shortlist/README.fa.md)

در یک جست‌وجوی عربی، تغییر شکل شناسه از 357 به ٣٥٧ رتبهٔ این ملک فرضی را از اول به ۷۶۲ رساند. تنها یک مدل متنی رکوردها را رتبه‌بندی کرد و عکسی ندید.

`Samadi2026PropertyID` · [property-search-v1.0.0](https://github.com/ahmadreza-smdi/ai-decision-check/releases/tag/property-search-v1.0.0)

## تغییرات جست‌وجوی چندزبانه

### [وقتی کاربر فقط سه نتیجه می‌بیند، کدام پاسخ را باید بررسی کرد؟](https://github.com/ahmadreza-smdi/multilingual-search-evaluation/blob/5b367b0c79cd701d4235d31d76b1ae823fe8a89d/judgments/fa.md)

در یک پرسش فرضی فارسی دربارهٔ فنجان ترک‌خورده، مطلب مربوط به سفارش آسیب‌دیده با همان امتیاز از رتبهٔ سوم به چهارم رفت. پیش از ثبت افت کیفیت، مطلب جایگزین را بررسی کنید.

`Samadi2026Judgments` · [review-judgments-v1.0.0](https://github.com/ahmadreza-smdi/multilingual-search-evaluation/releases/tag/review-judgments-v1.0.0)

### [آیا گرد کردن امتیاز جست‌وجو بر تصمیم بازبینی اثر دارد؟](https://github.com/ahmadreza-smdi/multilingual-search-evaluation/blob/53cbe26a219f1de8e935ff3e3ba5afeead9a499c/ranking-ties/fa.md)

در میان ۲٬۶۰۸ ویرایش فرضی با نمایش سه نتیجه، مرتب‌سازی امتیازهای گرد‌شده تا دو رقم اعشار و اولویت دادن به شناسهٔ کوچک‌تر در تساوی، ۷۵ تصمیم را تغییر داد.

`Samadi2026Ties` · [ranking-ties-v1.0.0](https://github.com/ahmadreza-smdi/multilingual-search-evaluation/releases/tag/ranking-ties-v1.0.0)

### [آیا اصلاح جست‌وجو دو پاسخ ازدست‌رفته دربارهٔ کارت بانکی را برگرداند؟](https://github.com/ahmadreza-smdi/multilingual-search-evaluation/blob/a1401a1f925080904dd6e63408d4aef6127117ff/REPAIR.md)

هر دو ویرایش در این آزمون فرضی ۸۳ موفقیت اخیر را حفظ کردند. فقط ویرایش مربوط به کارت، هر دو پاسخ قدیمی را برگرداند. هر اجرا را با تمام ۸۵ پرسشی بسنجید که قبلاً پاسخ درست گرفته‌اند. راهنمای آزمون اصلاح جست‌وجو به انگلیسی است. ابزار آفلاین نسخهٔ فارسی دارد.

`Samadi2026Repair` · [search-repair-v1.0.0](https://github.com/ahmadreza-smdi/multilingual-search-evaluation/releases/tag/search-repair-v1.0.0)

## خرید، نظرسنجی و شواهد مستقل

### [سابقهٔ مبلغ خرید چقدر به پیش‌بینی خرید مجدد کمک کرد؟](https://github.com/ahmadreza-smdi/ai-decision-check/blob/f55c8abc721161384157f23c497d1599062ba579/retail/README.fa.md)

در چهار فهرست صدتایی، مدلی که مبلغ خریدهای قبلی را در نظر می‌گرفت ۳۴۵ مورد خرید مجدد طی ۲۸ روز یافت. مرتب‌سازی ساده ۳۴۳ یا ۳۴۴ مورد یافت. این اعداد اثر تماس با مشتری بر فروش را نشان نمی‌دهند.

`Samadi2026Spend` · [repeat-purchase-v1.0.0](https://github.com/ahmadreza-smdi/ai-decision-check/releases/tag/repeat-purchase-v1.0.0)

### [آیا هزینه تنها مانع پذیرش هوش مصنوعی در اسپانیا بود؟](https://github.com/ahmadreza-smdi/ai-adoption-gap/blob/0965fca7e523022a889fbd01491f538fa49b3596/barriers/README.fa.md)

از شرکت‌های تحت پوشش که استفاده از هوش مصنوعی را بررسی کرده بودند ولی از آن استفاده نمی‌کردند، ۴۶٫۹ درصد به هزینه و ۷۹٫۶ درصد به کمبود تخصص اشاره کردند. با این ارقام، دست‌کم ۲۶٫۵ درصد از همین گروه هر دو دلیل را ذکر کرده‌اند. یورواستات هم‌پوشانی دقیق را منتشر نکرده است.

`Samadi2026Barriers` · [barriers-v1.0.0](https://github.com/ahmadreza-smdi/ai-adoption-gap/releases/tag/barriers-v1.0.0)

### [چه وقت دو ارجاع به معنای دو شاهد مستقل است؟](https://github.com/ahmadreza-smdi/ai-citation-stability/blob/4c7ab9fcbb9f37c1a8de65bcdf5106520b4469f6/source-check/fa.md)

در مثال فرضی S01 دو تیم همان سوابق را تحلیل می‌کنند. در S12 تیم دوم سوابق دیگری را بررسی می‌کند. از این دو فقط S12 معیار خریدار را برآورده می‌کند. سوابق پشت هر پیوند را بررسی کنید.

`Samadi2026Sources` · [source-check-v1.0.0](https://github.com/ahmadreza-smdi/ai-citation-stability/releases/tag/source-check-v1.0.0)

[کتابخانهٔ قبلی با ۲۴ اثر](https://github.com/ahmadreza-smdi/ahmadreza-smdi/blob/main/docs/reading/business-ai/README.fa.md)

هوش مصنوعی در تهیه و ترجمهٔ این راهنما به کار رفته است. مثال‌ها به آزمون‌های مشخصی مربوط می‌شوند. این راهنما بازبینی مستقل نشده است.
