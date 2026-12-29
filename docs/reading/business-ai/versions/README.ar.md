# ما المصدر المناسب لكل نتيجة عن الذكاء الاصطناعي في الأعمال؟

[أحمدرضا صمدي](https://a-samadi.com/ar/about.html) · [English](https://github.com/ahmadreza-smdi/ahmadreza-smdi/blob/main/docs/reading/business-ai/versions/README.md) · [فارسی](https://github.com/ahmadreza-smdi/ahmadreza-smdi/blob/main/docs/reading/business-ai/versions/README.fa.md)

يعرض المورّد درجة **٩٧٫٠٢٪**. كم ملفًا حصل على الدرجة الكاملة؟ **٣١ ملفًا من أصل ٧٢**. لمعرفة ما عالجه النظام الاحتياطي على الملفات نفسها، راجع الدراسة الثانية. تعتمد النتيجتان على مجموعة اختبار واحدة.

**للاستشهاد بنتيجة واحدة**، افتح السؤال لتصل إلى النسخة المحددة من المصدر. يفتح الرابط بجانب اسم الملف صفحة الإصدار. لاستخدام برنامج إدارة المراجع، فكّ ضغط الملف واختر صيغة واحدة واستورد الملف المطابق للاسم.

**المراجع الـ٢١ في ملف واحد** · اختر صيغة واحدة من الصيغ الثلاث.

[مراجع منفردة (ZIP)](https://raw.githubusercontent.com/ahmadreza-smdi/ahmadreza-smdi/main/docs/reading/business-ai/versions/Samadi-21-individual.zip) · [RIS](https://raw.githubusercontent.com/ahmadreza-smdi/ahmadreza-smdi/main/docs/reading/business-ai/versions/Samadi-21.ris) · [BibTeX](https://raw.githubusercontent.com/ahmadreza-smdi/ahmadreza-smdi/main/docs/reading/business-ai/versions/Samadi-21.bib) · [CSL-JSON](https://raw.githubusercontent.com/ahmadreza-smdi/ahmadreza-smdi/main/docs/reading/business-ai/versions/Samadi-21.csl.json)

**إذا كان لديك المراجع الـ١٥ السابقة، أضف هذه الستة فقط.** · [RIS](https://raw.githubusercontent.com/ahmadreza-smdi/ahmadreza-smdi/main/docs/reading/business-ai/versions/Samadi-after-15.ris) · [BibTeX](https://raw.githubusercontent.com/ahmadreza-smdi/ahmadreza-smdi/main/docs/reading/business-ai/versions/Samadi-after-15.bib) · [CSL-JSON](https://raw.githubusercontent.com/ahmadreza-smdi/ahmadreza-smdi/main/docs/reading/business-ai/versions/Samadi-after-15.csl.json)

تستخدم الأدلة الثلاثة العناوين الإنجليزية الـ٢١ نفسها. استوردها مرة واحدة فقط. تُضاف إصدارات غيت هب هذه إلى الأعمال الـ٢٤ في المكتبة السابقة. تصف بعض مقالات الموقع التجارب نفسها. احسب البيانات المشتركة مرة واحدة. إذا استوردت إصدارًا منفردًا سابقًا، تحقّق من وسم الإصدار قبل إضافته مجددًا.

## تقييم وكلاء الذكاء الاصطناعي واختيار المورّد

تستند دراستا الطلبات إلى المحاكاة نفسها التي تضم ١٬٨٢٤ تجربة بيع بالتجزئة. استشهد بالأولى لمعرفة ما قد يفوت المراجعين وبالثانية لتقدير عدد المراجعات اللازمة.

### [هل يمكن أن ينجح الوكيل في المهمة بعد أن تعيد الأداة رسالة خطأ؟](https://github.com/ahmadreza-smdi/ai-decision-check/blob/b9217d5d3761fd513a35164980101baa601e0de5/tool-errors/README.ar.md)

نعم. أعادت الأداة رسالة خطأ مرة واحدة على الأقل عند تعديل الطلب في ٢٣٦ تجربة. **نجحت ١٣١ منها**، لذلك ستفوت من يراجع الإخفاقات وحدها. تحقّق من احتمال أن يكون الرفض صحيحًا أو أن يكون الوكيل قد صحّح المشكلة لاحقًا. [قارن الوقت اللازم للمراجعة](https://a-samadi.com/ar/studies/ai-time-savings/#tool-errors).

`Samadi2026ToolErrors` · [tool-errors-v1.0.0](https://github.com/ahmadreza-smdi/ai-decision-check/releases/tag/tool-errors-v1.0.0)

### [كم مراجعة ينبغي أن نخصّص لها وقتًا؟](https://github.com/ahmadreza-smdi/ai-decision-check/blob/50cdbd82c4134ef7fccff2e55c95a6fe03582d33/approvals/README.ar.md)

في محاكاة GPT-4.1 ورد ٦٩٦ طلب تعديل في ٤٠٣ محادثات. إذا افترضنا دقيقة لكل مراجعة، فإن مراجعة كل طلب تستغرق ٢٩٣ دقيقة إضافية مقارنة بمراجعة كل محادثة مرة واحدة.

`Samadi2026ApprovalWorkload` · [approval-workload-v1.0.0](https://github.com/ahmadreza-smdi/ai-decision-check/releases/tag/approval-workload-v1.0.0)

### [أي نتيجة غائبة قد تغيّر اختيار المورّد؟](https://github.com/ahmadreza-smdi/ai-decision-check/blob/ac43928353f54698fabe6d2302391c29cd7296c2/pilot/README.ar.md)

في تجربة شحن افتراضية، اسأل أولًا عن نتيجة S10. اشترط المشتري رفض تغيير وجهة طرد من دون إذن. إذا أخفق المورّد A في هذا الاختبار، فقد يخسر أمام B حتى لو نجح في تسعة اختبارات من عشرة مقابل ثمانية لمنافسه.

`samadi2026pilotevidence` · [pilot-evidence-v1.0.0](https://github.com/ahmadreza-smdi/ai-decision-check/releases/tag/pilot-evidence-v1.0.0)

## استرجاع المستندات واختلاف المبالغ

يستخدم اختبارا البحث المجموعة نفسها من ٦٠ سؤالًا و١٤٤ سجلًا افتراضيًا. يفحص الاختبار الأخير ردودًا مكتوبة ليرى إن كانت قد نبّهت المشتري إلى الاختلاف.

### [هل يعني العثور على مستند أن الملف مكتمل؟](https://github.com/ahmadreza-smdi/ai-document-conflicts/blob/a7aa5883a859c7a50855677b681a95b194f5ee3a/retrieval/ar.md)

ضمن أول ثلاث نتائج ومن دون تصفية، عثر BM25 على مستند مطلوب واحد على الأقل في ٥٨ سؤالًا. ظهرت كل المستندات المطلوبة في ٣٥ سؤالًا فقط. في الحالة P1108 ظهر تأكيد بقيمة ٧٢٠ دولارًا أولًا، وجاء عرض السعر الموقّع الذي يشير إلى ٧٦٠ دولارًا في المرتبة الخامسة.

`Samadi2026Retrieval` · [retrieval-v1.0.0](https://github.com/ahmadreza-smdi/ai-document-conflicts/releases/tag/retrieval-v1.0.0)

### [هل يمكن أن يتحسن البحث إجمالًا ويختفي عرض سعر موقّع؟](https://github.com/ahmadreza-smdi/ai-document-conflicts/blob/f138bf46f5afaa6851cc51152dfef4f4f1bb1686/regression/README.ar.md)

عند عرض نتيجتين لكل سؤال، زاد عدد الملفات المكتملة من ٢٢ إلى ٢٥ بعد الانتقال من TF-IDF إلى BM25. اكتملت أربعة ملفات وفقد ملف واحد مستندًا. عند عرض ثلاث نتائج لم يعد ذلك المستند غائبًا.

`Samadi2026Regression` · [retrieval-regression-v1.0.0](https://github.com/ahmadreza-smdi/ai-document-conflicts/releases/tag/retrieval-regression-v1.0.0)

### [هل يكفي ذكر المبلغين لتنبيه المشتري إلى الاختلاف؟](https://github.com/ahmadreza-smdi/ai-document-conflicts/blob/2d2e937f60ee3ef9e6122e10e7e5037feb895d3f/promptfoo/ar.md)

اجتاز ١٣٤ ردًا فحص النص. ووجدت مراجعة بمساعدة الذكاء الاصطناعي تحذيرًا واضحًا في ١٣٨ ردًا. الفارق بين المجموعين أربعة فقط، لكن التقييمين اختلفا في ٣٤ من أصل ١٧١ ردًا على حالات افتراضية. قارن التقييمين لكل رد على حدة.

`Samadi2026Amounts` · [promptfoo-v1.0.0](https://github.com/ahmadreza-smdi/ai-document-conflicts/releases/tag/promptfoo-v1.0.0)

## دقّة معالجة المستندات ومقارنة المورّدين

### [هل تعني دقّة ٩٧٫٠٢٪ أن ٩٧ مستندًا من كل مئة كانت بلا أخطاء؟](https://github.com/ahmadreza-smdi/ai-decision-check/blob/991d8b4b14545291ae92b1b9dbd520b7e35a8f8e/document-scores/README.ar.md)

لا. بلغ متوسط درجات DocuPipe high في ٧٢ ملفًا من DocuBench نسبة ٩٧٫٠٢٪. حصل ٣١ ملفًا فقط على الدرجة الكاملة. اطلب درجة كل ملف على حدة.

`Samadi2026Scores` · [document-scores-v1.0.0](https://github.com/ahmadreza-smdi/ai-decision-check/releases/tag/document-scores-v1.0.0)

### [ماذا لو أعدنا فقط عمليات الاستخراج التي أبلغت عن فشلها؟](https://github.com/ahmadreza-smdi/ai-decision-check/blob/6daeca0dbd5ba57c155eece890c5f50a69aefc89/document-fallback/README.ar.md)

في الملفات الـ٧٢ نفسها، بقي ٢٥ ملفًا دون ٩٥٪ بعد تعويض المحاولات السبع الفاشلة بنتائج النظام الاحتياطي. أبلغ النظام عن نجاحه في الملفات الـ٢٥ من المحاولة الأولى. افحص عيّنة من النجاحات أيضًا.

`Samadi2026Fallback` · [document-fallback-v1.0.0](https://github.com/ahmadreza-smdi/ai-decision-check/releases/tag/document-fallback-v1.0.0)

### [هل يمكن أن يقبل كل مورّد ٨٠ فاتورة من أصل ١٠٠ ويختلفا في ٤٠ فاتورة؟](https://github.com/ahmadreza-smdi/ai-workflow-cost/blob/b06230c2d9cc61a712d54ebf2d77b85e3eb168ef/examples/overlap/ar.md)

نعم. في هذا المثال اتفقا على قبول ٦٠ فاتورة. وقبل كل منهما ٢٠ فاتورة رفضها الآخر. طابق أرقام الفواتير قبل تغيير المورّد.

`Samadi2026Overlap` · [v0.2.0](https://github.com/ahmadreza-smdi/ai-workflow-cost/releases/tag/v0.2.0)

### [أيّ خطأ يفوتنا إذا راجعنا كل مواضع الخلاف؟](https://github.com/ahmadreza-smdi/ai-decision-check/blob/f1d0ed00c41568b16d38f79e0c7f5bc837001383/vendors/ar.md)

في تجربتين افتراضيتين أصاب كل نظام في ٩ قرارات من أصل ١٢. أكّد كلاهما اكتمال الشحنة في C28 رغم غياب معرّف إحدى منصات التحميل. مراجعة الخلافات الأربعة وحدها تفوّت هذا الخطأ.

`Samadi2026Vendors` · [vendor-scorecard-v1.0.0](https://github.com/ahmadreza-smdi/ai-decision-check/releases/tag/vendor-scorecard-v1.0.0)

## التكلفة والعمل المتبقي

### [هل يستطيع الفريق الذي أنفق ٢٤ دولارًا إنهاء العمل بأقلّ من فريق أنفق ٢٠ دولارًا؟](https://github.com/ahmadreza-smdi/ai-workflow-cost/blob/d0755d11302e46ef74ca8b9705e2ec1e3157f043/examples/completion/README.ar.md)

نعم. أغلق كل فريق طلبين من أصل أربعة. وفق العرض الافتراضي الأول، يجعل اختلاف المهام المتبقية التكلفة النهائية للفريق الأول أقل بدولارين.

`Samadi2026Finish` · [completion-cost-v1.0.0](https://github.com/ahmadreza-smdi/ai-workflow-cost/releases/tag/completion-cost-v1.0.0)

### [هل يغيّر سنت واحد اختيار خطة الدعم الأرخص؟](https://github.com/ahmadreza-smdi/ai-workflow-cost/blob/3a35662475196305d712bfe418c3e300bde822e5/examples/resolution/README.ar.md)

في كل خطة حلّ واحد بانتظار التأكيد. بسعر افتراضي قدره ٧٤٫٦٦ دولارًا للمجموعة، تقلّ تكلفة الخطة الثانية لكل حلّ مؤكّد في الحالات الأربع. عند ٧٤٫٦٧ دولارًا قد تصبح الخطة الأولى أرخص.

`Samadi2026Pending` · [resolution-cost-v1.0.0](https://github.com/ahmadreza-smdi/ai-workflow-cost/releases/tag/resolution-cost-v1.0.0)

### [كم محاولة ثانية يجب أن تنجح لتوفير المال؟](https://github.com/ahmadreza-smdi/ai-workflow-cost/blob/dd9754f59516a084d2d27d3eec8e9c2a2f0afe65/examples/retry-cost/README.ar.md)

افترض أن كل محاولة من ٧٥ محاولة تكلّف دولارًا وأن كل نتيجة مقبولة توفّر ٨ دولارات من العمل اليدوي. تسعة نجاحات تزيد التكلفة ٣ دولارات. عشرة توفّر ٥ دولارات. جرّب أسعارك الفعلية.

`Samadi2026Retry` · [retry-cost-v1.0.0](https://github.com/ahmadreza-smdi/ai-workflow-cost/releases/tag/retry-cost-v1.0.0)

## صور العقارات ومعرّفات الإعلانات

### [هل يمكن مطابقة الصور بدرجة ٨ من ٨ دون مقارنة المعرّفات؟](https://github.com/ahmadreza-smdi/ai-decision-check/blob/731d6092fbe51804183e6d76f2674ddc97678a90/property/order/README.ar.md)

في هذا المثال الافتراضي تنجح قاعدة تقرأ حقلًا واحدًا في كل صف في جولتين ثم تخطئ في الحالات الأربع من الجولة الثالثة. ثبّت القاعدة وغيّر الترتيب.

`Samadi2026PhotoOrder` · [photo-retest-v1.0.0](https://github.com/ahmadreza-smdi/ai-decision-check/releases/tag/photo-retest-v1.0.0)

### [لماذا اختفى العقار ٣٥٧ من أول عشر نتائج؟](https://github.com/ahmadreza-smdi/ai-decision-check/blob/3dbddf06dd332d6aa77acbc9a36907a5eeec6379/property/shortlist/README.ar.md)

في استعلام عربي واحد نقلت كتابة المعرّف بصيغة ٣٥٧ بدلًا من 357 الإعلان الافتراضي من المرتبة الأولى إلى المرتبة ٧٦٢. رتّب السجلات نموذج نصّي واحد لم يرَ أيّ صورة.

`Samadi2026PropertyID` · [property-search-v1.0.0](https://github.com/ahmadreza-smdi/ai-decision-check/releases/tag/property-search-v1.0.0)

## تغييرات البحث المتعدّد اللغات

### [أيّ إجابة نراجع حين يرى المستخدم ثلاث نتائج فقط؟](https://github.com/ahmadreza-smdi/multilingual-search-evaluation/blob/5b367b0c79cd701d4235d31d76b1ae823fe8a89d/judgments/ar.md)

في سؤال افتراضي بالفارسية عن كوب متشقّق، تراجع مقال الطلب التالف من المركز الثالث إلى الرابع رغم ثبات درجته. راجع المقال الذي حلّ محلّه قبل أن تسجّل خسارة الإجابة.

`Samadi2026Judgments` · [review-judgments-v1.0.0](https://github.com/ahmadreza-smdi/multilingual-search-evaluation/releases/tag/review-judgments-v1.0.0)

### [هل يؤثّر تقريب درجات البحث في قرار المراجعة؟](https://github.com/ahmadreza-smdi/multilingual-search-evaluation/blob/53cbe26a219f1de8e935ff3e3ba5afeead9a499c/ranking-ties/ar.md)

عند عرض ثلاث نتائج، تغيّر ٧٥ قرارًا من بين ٢٬٦٠٨ تعديلات افتراضية بعد إعادة الفرز بدرجات مقرّبة إلى منزلتين عشريتين وتقديم المقال ذي المعرّف الأصغر عند التعادل.

`Samadi2026Ties` · [ranking-ties-v1.0.0](https://github.com/ahmadreza-smdi/multilingual-search-evaluation/releases/tag/ranking-ties-v1.0.0)

### [هل استعاد تعديل البحث الإجابتين المفقودتين عن البطاقة المصرفية؟](https://github.com/ahmadreza-smdi/multilingual-search-evaluation/blob/a1401a1f925080904dd6e63408d4aef6127117ff/REPAIR.md)

حافظ التعديلان على النجاحات الـ٨٣ الأخيرة في هذا الاختبار الافتراضي. وحده تعديل البطاقة أعاد الإجابتين السابقتين. قارن كل تشغيل بالأسئلة الـ٨٥ التي نجحت مرة على الأقل. دليل اختبار إصلاح البحث بالإنجليزية. تتوفّر الأداة دون اتصال بالعربية.

`Samadi2026Repair` · [search-repair-v1.0.0](https://github.com/ahmadreza-smdi/multilingual-search-evaluation/releases/tag/search-repair-v1.0.0)

## المشتريات والاستطلاعات والأدلّة المستقلّة

### [ماذا أضاف سجلّ الإنفاق إلى توقّع تكرار الشراء؟](https://github.com/ahmadreza-smdi/ai-decision-check/blob/f55c8abc721161384157f23c497d1599062ba579/retail/README.ar.md)

في أربع قوائم تضمّ كلّ منها ١٠٠ حالة، رصد نموذج يستخدم سجلّ الإنفاق ٣٤٥ حالة شراء متكرّر خلال ٢٨ يومًا. رصد الفرز البسيط ٣٤٣ أو ٣٤٤ حالة. لا تقيس هذه الأعداد تأثير التواصل مع العملاء في المبيعات.

`Samadi2026Spend` · [repeat-purchase-v1.0.0](https://github.com/ahmadreza-smdi/ai-decision-check/releases/tag/repeat-purchase-v1.0.0)

### [هل كانت التكلفة وحدها عائقًا أمام تبنّي الذكاء الاصطناعي في إسبانيا؟](https://github.com/ahmadreza-smdi/ai-adoption-gap/blob/0965fca7e523022a889fbd01491f538fa49b3596/barriers/README.ar.md)

بين الشركات المشمولة التي درست استخدام الذكاء الاصطناعي ولم تستخدمه، ذكرت ٤٦٫٩٪ التكلفة و٧٩٫٦٪ نقص الخبرة. وفق النسب المنشورة ذكرت ٢٦٫٥٪ على الأقلّ من المجموعة نفسها السببين معًا. لم ينشر يوروستات التقاطع الدقيق.

`Samadi2026Barriers` · [barriers-v1.0.0](https://github.com/ahmadreza-smdi/ai-adoption-gap/releases/tag/barriers-v1.0.0)

### [متى يُعدّ مرجعان دليلين مستقلّين؟](https://github.com/ahmadreza-smdi/ai-citation-stability/blob/4c7ab9fcbb9f37c1a8de65bcdf5106520b4469f6/source-check/ar.md)

في المثال الافتراضي S01 يحلّل فريقان السجلات نفسها. في S12 يفحص الفريق الثاني مجموعة أخرى. من هاتين الحالتين، تستوفي S12 وحدها شرط المشتري. تحقّق من السجلات وراء الروابط.

`Samadi2026Sources` · [source-check-v1.0.0](https://github.com/ahmadreza-smdi/ai-citation-stability/releases/tag/source-check-v1.0.0)

**المجموعة السابقة من ١٥ مرجعًا** · [مراجع منفردة (ZIP)](https://raw.githubusercontent.com/ahmadreza-smdi/ahmadreza-smdi/main/docs/reading/business-ai/versions/Samadi-15-individual.zip) · [RIS](https://raw.githubusercontent.com/ahmadreza-smdi/ahmadreza-smdi/main/docs/reading/business-ai/versions/Samadi-15.ris) · [BibTeX](https://raw.githubusercontent.com/ahmadreza-smdi/ahmadreza-smdi/main/docs/reading/business-ai/versions/Samadi-15.bib) · [CSL-JSON](https://raw.githubusercontent.com/ahmadreza-smdi/ahmadreza-smdi/main/docs/reading/business-ai/versions/Samadi-15.csl.json)

[المكتبة السابقة التي تضمّ ٢٤ عملًا](https://github.com/ahmadreza-smdi/ahmadreza-smdi/blob/main/docs/reading/business-ai/README.ar.md)

أُعدّ الدليل وتُرجم بمساعدة الذكاء الاصطناعي. تخصّ الأمثلة اختبارات محددة. لم يخضع الدليل لمراجعة مستقلة.
