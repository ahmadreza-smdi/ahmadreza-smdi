# بيانات تقييم الذكاء الاصطناعي في الأعمال · ٤٢ ملف CSV من ١٨ دراسة

[أحمدرضا صمدي](https://a-samadi.com/ar/about.html) · [English](README.md) · [فارسی](README.fa.md)

[العثور على جدول](#tables) · [تنزيل الدليل واختبار الحجز (ZIP)](https://raw.githubusercontent.com/ahmadreza-smdi/ahmadreza-smdi/main/docs/reading/business-ai/data/Samadi-Business-AI-Data-1.1.zip) · [الفهرس بصيغة قابلة للقراءة آلياً](datapackage.json)

## هل يمكن أن تتطابق كل الردود ويخطئ التقرير في ٧٢ حالة حجز؟

نعم. في اختبار الحجز الافتراضي الذي أعدّه أحمدرضا صمدي، قد يعرض التقرير كل الردود وعددها ٥٦٠ ونتائج النجاح والإخفاق لكل التجارب البالغ عددها ٢٨٠ بدقة، ثم يخطئ في تحديد من سُجّل حجزه في ٧٢ تجربة. يحدث ذلك عند تبديل اسمي قاعدتين عند قراءة سجل الأحداث.

**جرّب ترتيباً واحداً.** يريد شخصان الموعد نفسه. في ترتيب `ABABABAB` يتناوبان على معاينة الموعد والتحقق منه ومحاولة حفظه وتلقي الرد. يحصل الاثنان على رد بالإيجاب في كلتا القاعدتين.

| القاعدة | من تلقى تأكيداً؟ | من سُجّل حجزه؟ | ماذا حدث؟ |
|---|---|---|---|
| `again` · تحقق مرتين | كلاهما | كلاهما | قبل التقويم حجزين لموعد واحد. |
| `unique` · حجز واحد | كلاهما | الأول | رفض التقويم حجز الثاني ومع ذلك طُلب منه الحضور. |

في الحالة الأولى يحتاج التقويم إلى منع الحجز الثاني. في الثانية يجب أن يتوقف الرد على قبول الحجز فعلاً. قد تقود الردود المتطابقة الفريق إلى إصلاح الجزء الخطأ.

تنجح كل قاعدة من هاتين القاعدتين في ٣٤ ترتيباً من أصل ٧٠ وترسل ١٠٦ ردود بالإيجاب. تختلف الحجوزات المحفوظة في ٣٦ ترتيباً. ينسب تبديل الاسمين ١٤٠ تجربة إلى القاعدة الخطأ. ويتغير سجل الأشخاص الذين حُفظ حجزهم في ٧٢ تجربة منها، بواقع ٣٦ لكل قاعدة.

**افحص الربط بين الملفين.** اربط كل حدث بالنتيجة باستخدام `order` و`rule` معاً. لكل نتيجة ثمانية أحداث. استخدام `order` وحده يعطي ٨٩٦٠ صفاً بدلاً من ٢٢٤٠. يبقى العدد ٢٢٤٠ عند تبديل الاسمين، لذا قارن أيضاً الحجوزات المحفوظة والردود بالنتيجة لكل تجربة.

[دراسة الحجز الأصلية](https://a-samadi.com/ar/studies/ai-booking-confirmations/) · [كل التبديلات وعددها ٢٤](permutations.csv)

تبيّن الأعمدة الأربعة الأولى القاعدة التي أُخذت منها الأحداث لكل قاعدة مقصودة. هناك حالتان فقط تحفظان كل الردود وقرارات النجاح. الحالة الأصلية وحدها تحفظ أيضاً جميع الحجوزات. وحدة عد الفروق هي التجربة. أُدخلت أخطاء إعداد التقرير عمداً. لم يختبر المثال أي نموذج أو مورّد أو نظام حجز حقيقي.

## استخدام الملفات

فك ضغط ملف ZIP وشغّل الأوامر التالية في المجلد نفسه باستخدام بايثون ٣٫١٠ أو أحدث. يستخدم البرنامج المكتبة القياسية ويعمل دون اتصال بالشبكة.

~~~sh
python3 tables.py --lang ar --find unsupported_yes
python3 tables.py --lang ar --identify outcomes.csv
python3 tables.py --booking
python3 -m unittest -v
~~~

يجد الأمر الأول عموداً. يطابق الثاني محتوى الملف حتى لو تغير اسمه. يعيد الثالث إنتاج المقارنات الأربع والعشرين ويشغّل الأخير الاختبارات. تتضمن الحزمة ملفي الحجز ويمكن تنزيل بقية الجداول من روابطها الأصلية.

<a name="tables"></a>

## أيّ جدول أستخدم لتقدير وقت المراجعة؟

في كل ملف ٤٤ صفاً، ويمثّل كل صف حالة افتراضية. لبحث العقارات استخدم `review-lookup.csv`. في ٩٠٠ سؤال بالفارسية بأرقام مثل 357، وفّر فحص ستة معرّفات على الأكثر لكل سؤال ١٣٬٦٧٠ ثانية مقارنة بفتح كل ملف مباشرة. افترضنا خمس ثوانٍ لفحص المعرّف ودقيقة للرجوع إلى الملف.

لتكلفة إعادة المحاولة استخدم `review-minutes.csv`. عند قبول ثلاثة مخططات وسبع صور تتساوى تكلفة إعادة المحاولة وتكلفة العمل اليدوي بعد ٣٢ دقيقة من المراجعة بأجر ٣٠ دولاراً في الساعة. تزيد دقيقة إضافية تكلفة إعادة المحاولة بنصف دولار. الأوقات والأسعار افتراضية.

للاستشهاد بالمصدر استخدم معرّف الجدول كاملاً. يعرض الأمر عنوان الدراسة ورابطَي الدراسة وملف CSV وبصمة الملف. راجع مصادر البيانات الأصلية في الدراسة.

~~~sh
python3 tables.py --lang ar --cite ai-property-id-search-review-lookup
python3 tables.py --lang ar --cite ai-retry-cost-review-minutes
~~~

## الجداول

قد يمثل الصف تقديراً في مسح أو حدثاً افتراضياً أو مقارنة. جمع أعداد الصفوف بين الملفات يخلط بين وحدات مختلفة. مثلاً، لكل من ملفات القطاعات الثلاثة المسماة `figures.csv` ستة صفوف وأسماء الأعمدة نفسها. تحقق من القطاع أو طابق الملف قبل الاستشهاد به.

### الحجز واختيار المورّد

| ملف CSV | عدد الصفوف | معنى الصف | الدراسة |
|---|---:|---|---|
| [outcomes.csv](https://a-samadi.com/studies/ai-booking-confirmations/outcomes.csv) | 280 | حصيلة ترتيب أحداث وقاعدة حجز | [الدراسة](https://a-samadi.com/ar/studies/ai-booking-confirmations/) |
| [steps.csv](https://a-samadi.com/studies/ai-booking-confirmations/steps.csv) | 2,240 | حدث واحد ضمن تجربة حجز | [الدراسة](https://a-samadi.com/ar/studies/ai-booking-confirmations/) |
| [two-checks.csv](https://a-samadi.com/studies/ai-vendor-scorecard/two-checks.csv) | 672 | فحصان مختاران في حالة افتراضية | [الدراسة](https://a-samadi.com/ar/studies/ai-vendor-scorecard/) |
| [case-coverage.csv](https://a-samadi.com/studies/ai-vendor-scorecard/case-coverage.csv) | 36 | زوج من طلبات المخبز الغائبة | [الدراسة](https://a-samadi.com/ar/studies/ai-vendor-scorecard/) |
| [pilot-outcomes.csv](https://a-samadi.com/studies/ai-vendor-scorecard/pilot-outcomes.csv) | 144 | طلبان غائبان ونتيجتاهما النهائيتان | [الدراسة](https://a-samadi.com/ar/studies/ai-vendor-scorecard/) |
| [answers-en.csv](https://a-samadi.com/studies/ai-instruction-test/answers-en.csv) | 24 | مدخل إنجليزي والإجراء المتوقع | [English](https://a-samadi.com/studies/ai-instruction-test/) |
| [answers-fa.csv](https://a-samadi.com/studies/ai-instruction-test/answers-fa.csv) | 24 | مدخل فارسي والإجراء المتوقع | [فارسی](https://a-samadi.com/fa/studies/ai-instruction-test/) |
| [answers-ar.csv](https://a-samadi.com/studies/ai-instruction-test/answers-ar.csv) | 24 | مدخل عربي والإجراء المتوقع | [الدراسة](https://a-samadi.com/ar/studies/ai-instruction-test/) |

### مراجعة المستندات والاستشهادات

| ملف CSV | عدد الصفوف | معنى الصف | الدراسة |
|---|---:|---|---|
| [breakdown.csv](https://a-samadi.com/studies/ai-document-conflicts/breakdown.csv) | 161 | عدد حسب الحالة وفئة الإجابة | [English](https://a-samadi.com/studies/ai-document-conflicts/) |
| [limits.csv](https://a-samadi.com/studies/ai-summary-missing-clauses/limits.csv) | 4 | التغطية عند حد معين للسجلات | [English](https://a-samadi.com/studies/ai-summary-missing-clauses/) |
| [citations.csv](https://a-samadi.com/studies/ai-citation-stability/citations.csv) | 24 | إجابتان ومصادرهما | [الدراسة](https://a-samadi.com/ar/studies/ai-citation-stability/) |
| [pass-rates.csv](https://a-samadi.com/studies/ai-document-accuracy/pass-rates.csv) | 40 | عدد النجاحات لإعداد وعتبة محددين | [الدراسة](https://a-samadi.com/ar/studies/ai-document-accuracy/) |
| [same-average.csv](https://a-samadi.com/studies/ai-document-accuracy/same-average.csv) | 72 | درجتان افتراضيتان لمستند واحد | [الدراسة](https://a-samadi.com/ar/studies/ai-document-accuracy/) |
| [schema-results.csv](https://a-samadi.com/studies/ai-document-accuracy/schema-results.csv) | 216 | مستند ونظام وفق صيغة مخطط واحدة | [الدراسة](https://a-samadi.com/ar/studies/ai-document-accuracy/) |
| [field-agreement.csv](https://a-samadi.com/studies/ai-document-accuracy/field-agreement.csv) | 432 | مقارنة الحقول حسب المستند والزوج والقاعدة | [الدراسة](https://a-samadi.com/ar/studies/ai-document-accuracy/) |

### البحث وإعلانات العقارات

| ملف CSV | عدد الصفوف | معنى الصف | الدراسة |
|---|---:|---|---|
| [case357.csv](https://a-samadi.com/studies/ai-property-id-search/case357.csv) | 54 | نطاق ترتيب العقار ٣٥٧ في بحث واحد | [الدراسة](https://a-samadi.com/ar/studies/ai-property-id-search/) |
| [from_ascii_10.csv](https://a-samadi.com/studies/ai-property-id-search/from_ascii_10.csv) | 36 | تغير أول عشر نتائج مقارنة بالأرقام اللاتينية | [الدراسة](https://a-samadi.com/ar/studies/ai-property-id-search/) |
| [depths.csv](https://a-samadi.com/studies/ai-property-id-search/depths.csv) | 324 | أعداد النتائج عند إعداد وطول قائمة محددين | [الدراسة](https://a-samadi.com/ar/studies/ai-property-id-search/) |
| [ranks.csv](https://a-samadi.com/studies/ai-property-id-search/ranks.csv) | 48,600 | نطاق ترتيب مصدر ضمن إعداد بحث واحد | [الدراسة](https://a-samadi.com/ar/studies/ai-property-id-search/) |
| [paired_ids.csv](https://a-samadi.com/studies/ai-property-id-search/paired_ids.csv) | 1,800 | ترتيب عقار قبل التغيير وبعده في حالة واحدة | [الدراسة](https://a-samadi.com/ar/studies/ai-property-id-search/) |
| [review-lookup.csv](https://a-samadi.com/studies/ai-property-id-search/review-lookup.csv) | 44 | وقت البحث المفترض حسب لغة السؤال وشكل الأرقام وحدّ النتائج | [الدراسة](https://a-samadi.com/ar/studies/ai-property-id-search/) |
| [listing-covers.csv](https://a-samadi.com/studies/ai-property-id-search/listing-covers.csv) | 12 | ترتيب واحد لصور العقارات | [الدراسة](https://a-samadi.com/ar/studies/ai-property-id-search/) |
| [review-work.csv](https://a-samadi.com/studies/ai-property-id-search/review-work.csv) | 22 | عبء المراجعة حسب اللغة وشكل الأرقام وحد العرض | [الدراسة](https://a-samadi.com/ar/studies/ai-property-id-search/) |
| [same-total.csv](https://a-samadi.com/studies/ai-multilingual-search-evaluation/same-total.csv) | 64 | توزيع واحد للنتائج المتعادلة | [الدراسة](https://a-samadi.com/ar/studies/ai-multilingual-search-evaluation/) |
| [review-order.csv](https://a-samadi.com/studies/ai-multilingual-search-evaluation/review-order.csv) | 60 | وزن الخسارة وموضع السؤال ٠٩٥ | [الدراسة](https://a-samadi.com/ar/studies/ai-multilingual-search-evaluation/) |
| [export-depth.csv](https://a-samadi.com/studies/ai-multilingual-search-evaluation/export-depth.csv) | 5 | أعداد عند طول تصدير واحد | [الدراسة](https://a-samadi.com/ar/studies/ai-multilingual-search-evaluation/) |
| [repair-checks.csv](https://a-samadi.com/studies/ai-multilingual-search-evaluation/repair-checks.csv) | 133 | تعديل مقترح جرى اختباره | [الدراسة](https://a-samadi.com/ar/studies/ai-multilingual-search-evaluation/) |

### الوقت والتكاليف وتكرار الشراء

| ملف CSV | عدد الصفوف | معنى الصف | الدراسة |
|---|---:|---|---|
| [summary.csv](https://a-samadi.com/studies/ai-repeat-purchase/summary.csv) | 3 | نتائج النماذج عند حجم محدد لقائمة العملاء | [الدراسة](https://a-samadi.com/ar/studies/ai-repeat-purchase/) |
| [schedules.csv](https://a-samadi.com/studies/ai-time-savings/schedules.csv) | 20 | جدول العمل وطريقة احتساب الأجر | [الدراسة](https://a-samadi.com/ar/studies/ai-time-savings/) |
| [handoffs.csv](https://a-samadi.com/studies/ai-retry-cost/handoffs.csv) | 11 | مزيج من الإصلاحات المرتفعة والمنخفضة التكلفة | [الدراسة](https://a-samadi.com/ar/studies/ai-retry-cost/) |
| [review-minutes.csv](https://a-samadi.com/studies/ai-retry-cost/review-minutes.csv) | 44 | تكلفة إعادة المحاولة المفترضة حسب مزيج المخططات والصور وإجمالي دقائق المراجعة | [الدراسة](https://a-samadi.com/ar/studies/ai-retry-cost/) |
| [tickets.csv](https://a-samadi.com/studies/ai-cost-per-resolution/tickets.csv) | 24 | مشكلة دعم واحدة في خطة محددة | [الدراسة](https://a-samadi.com/ar/studies/ai-cost-per-resolution/) |
| [seven-quotes.csv](https://a-samadi.com/studies/ai-cost-per-resolution/seven-quotes.csv) | 7 | توزيع واحد للأسعار على المشكلات | [الدراسة](https://a-samadi.com/ar/studies/ai-cost-per-resolution/) |

### استخدام الشركات للذكاء الاصطناعي

| ملف CSV | عدد الصفوف | معنى الصف | الدراسة |
|---|---:|---|---|
| [groups.csv](https://a-samadi.com/studies/business-ai-adoption/groups.csv) | 1,192 | مجموعة في المسح عبر السنوات والاستخدامات | [English](https://a-samadi.com/studies/business-ai-adoption/) |
| [flags.csv](https://a-samadi.com/studies/business-ai-adoption/flags.csv) | 3,024 | تنبيه لمجموعة وعمود | [English](https://a-samadi.com/studies/business-ai-adoption/) |
| [dictionary.csv](https://a-samadi.com/studies/business-ai-adoption/dictionary.csv) | 146 | تعريف رمز واحد | [English](https://a-samadi.com/studies/business-ai-adoption/) |
| [country-waves.csv](https://a-samadi.com/studies/business-ai-adoption/country-waves.csv) | 65 | بلد في جولة مسح واحدة | [English](https://a-samadi.com/studies/business-ai-adoption/) |
| [countries.csv](https://a-samadi.com/studies/ai-adoption-gap/countries.csv) | 28 | منطقة في مقارنة أحجام الشركات | [English](https://a-samadi.com/studies/ai-adoption-gap/) |
| [figures.csv](https://a-samadi.com/studies/ai-real-estate-eu/figures.csv) | 6 | قيمة مسح واحدة في مقارنة العقارات | [الدراسة](https://a-samadi.com/ar/studies/ai-real-estate-eu/) |
| [figures.csv](https://a-samadi.com/studies/ai-construction-eu/figures.csv) | 6 | قيمة مسح واحدة في مقارنة البناء | [الدراسة](https://a-samadi.com/ar/studies/ai-construction-eu/) |
| [figures.csv](https://a-samadi.com/studies/ai-transport-storage-eu/figures.csv) | 6 | قيمة مسح واحدة في مقارنة النقل والتخزين | [الدراسة](https://a-samadi.com/ar/studies/ai-transport-storage-eu/) |
| [eu-ai-share-checks.csv](https://a-samadi.com/studies/eu-ai-share-checks.csv) | 6 | قطاع أو مجموعة مقارنة وغرض واحد | [الدراسة 1](https://a-samadi.com/ar/studies/ai-real-estate-eu/) · [الدراسة 2](https://a-samadi.com/ar/studies/ai-construction-eu/) · [الدراسة 3](https://a-samadi.com/ar/studies/ai-transport-storage-eu/) |

## النطاق ونسب العمل

أعدّ [أحمدرضا صمدي](https://a-samadi.com/ar/about.html) هذا الدليل في ٣٠ ديسمبر ٢٠٢٦ من روابط CSV في ٥٠ نسخة لغوية من ١٨ دراسة تتضمن بيانات وصفية لمجموعات البيانات. لكل عنوان ملف مدخل واحد. تشرح الدراسات المنهج والمصادر والقيود. تشير الروابط إلى النسخة العربية عند توفرها وإلى اللغة المتاحة في الحالات الأخرى. لا تغير ترجمة الدراسة لغة أعمدة الملف.

يسجل [فهرس البيانات](datapackage.json) عدد البايتات وقيمة SHA-256 وصفحات المصادر وأسماء الأعمدة بدقة. تُقرأ الخلايا كنصوص. يستبعد `recordCount` صف العناوين ويشرح `rowMeaning` معنى الصف بثلاث لغات. تنزيل الفهرس وحده لا ينزّل البيانات. قد يعني عدم التطابق وجود نسخة أحدث أو اختلاف نهايات الأسطر فقط. يثبت التطابق هوية الملف فحسب.

استشهد بالدراسة والبيانات الأصلية عند استخدام النتائج. لهذه المقارنة اذكر أحمدرضا صمدي، «بيانات تقييم الذكاء الاصطناعي في الأعمال»، الإصدار ١٫١، مع [رابط الدليل](https://github.com/ahmadreza-smdi/ahmadreza-smdi/blob/main/docs/reading/business-ai/data/README.ar.md) وتاريخ الاطلاع. تبقى شروط المصادر سارية ولا يمنح الفهرس ترخيصاً إضافياً. أُعدّ بمساعدة الذكاء الاصطناعي ودون مراجعة مستقلة.
