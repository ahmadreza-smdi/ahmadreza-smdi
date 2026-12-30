# Ahmadreza Samadi

**I build and test AI for business decisions.**

I’m a technology entrepreneur in Dubai, Co-Founder & CTO at [Appraiva](https://a-samadi.com/work/appraiva.html) and Co-Founder & CEO of [Royal Abraj Group](https://a-samadi.com/work/royal-abraj.html).

[Website](https://a-samadi.com/) · [Business AI evaluation tools](https://a-samadi.com/tools/) · [ابزارهای ارزیابی هوش مصنوعی](https://a-samadi.com/fa/tools/) · [أدوات تقييم الذكاء الاصطناعي](https://a-samadi.com/ar/tools/)

**Which correct answers disappear after an AI model upgrade?**

I replayed 3,080 English BANKING77 support requests with two classifiers. The replacement got 15 more right overall. It fixed 125 mistakes and lost 110 correct routes. Reviewing only topics where accuracy fell would miss **31 of those 110 losses**.

[AI regression testing checklist and code](https://github.com/ahmadreza-smdi/ahmadreza-smdi/blob/main/docs/reading/business-ai/regression/README.md) · [بررسی خطاهای مدل جدید](https://github.com/ahmadreza-smdi/ahmadreza-smdi/blob/main/docs/reading/business-ai/regression/README.fa.md) · [اختبار أخطاء النموذج الجديد](https://github.com/ahmadreza-smdi/ahmadreza-smdi/blob/main/docs/reading/business-ai/regression/README.ar.md)

## Signature ideas

- **Buying AI?** [Start with the decision](https://a-samadi.com/writing/start-with-the-decision.html). [Bring seven questions to the pilot](https://a-samadi.com/tools/ai-pilot-checklist/#files). [Ask for results by case](https://a-samadi.com/tools/compare-ai-models/#supplier).

- **Managing support?** Decide [where the AI must stop](https://a-samadi.com/writing/ai-human-review-real-estate.html). [Can 90.0% miss a 90% target?](https://github.com/ahmadreza-smdi/ai-workflow-cost/tree/support-target-v1.0.0/examples/target)

- **Comparing offers?** [Cost per accepted result](https://a-samadi.com/writing/ai-cost-per-verified-result.html) includes failures and review time. [Estimate your cost](https://a-samadi.com/tools/ai-agent-cost-calculator/).

## Selected work

**Which errors would you stop seeing?**

In my [replay of 157 property sales in Taiwan](https://github.com/ahmadreza-smdi/ai-decision-check/blob/review-switch-v1.0.0/review-switch/README.md), two rules each selected 45 estimates for review. Each list held 15 errors of at least 20%. Only seven errors overlapped. Switching rules would drop eight errors from review and add eight others.

[Compare two lists offline](https://github.com/ahmadreza-smdi/ai-decision-check/releases/download/review-switch-v1.0.0/Samadi-Review-Switch.html).

**How many retries worked?** In two simulated telecom trials, 72 tasks failed on the first run. Matching by task ID showed that seven passed on the second run. Pairing rows by position incorrectly suggested 22. [See how the bill changed](https://a-samadi.com/studies/ai-retry-cost/#pairing) · [هزینهٔ تلاش دوباره](https://a-samadi.com/fa/studies/ai-retry-cost/#pairing) · [تكلفة إعادة المحاولة](https://a-samadi.com/ar/studies/ai-retry-cost/#pairing)

I prepared these examples and studies with AI assistance. They include no company results.

<details>
<summary>Compare review lists before switching systems</summary>

[Try three outcomes with missing labels](https://a-samadi.com/tools/compare-review-queues/) · [Cite this property result and the UCI data (RIS)](https://raw.githubusercontent.com/ahmadreza-smdi/ai-decision-check/main/references/by-result/queues-property.ris)

فارسی · احمدرضا صمدی · [سه مثال بازبینی](https://a-samadi.com/fa/tools/compare-review-queues/) · [مطالعهٔ ملک](https://github.com/ahmadreza-smdi/ai-decision-check/blob/review-switch-v1.0.0/review-switch/README.fa.md)

العربية · أحمدرضا صمدي · [ثلاث حالات للمراجعة](https://a-samadi.com/ar/tools/compare-review-queues/) · [دراسة العقارات](https://github.com/ahmadreza-smdi/ai-decision-check/blob/review-switch-v1.0.0/review-switch/README.ar.md)

**After an upgrade, which files stopped reaching a reviewer?** In my fictional [AI vendor scorecard](https://github.com/ahmadreza-smdi/ai-decision-check/blob/review-overlap-v1.0.0/vendors/upgrade/README.md), two systems agree to reject a property claim even though the verified photo supports it. Find D75 and trace why it left the queue. [فارسی](https://github.com/ahmadreza-smdi/ai-decision-check/blob/review-overlap-v1.0.0/vendors/upgrade/README.fa.md) · [العربية](https://github.com/ahmadreza-smdi/ai-decision-check/blob/review-overlap-v1.0.0/vendors/upgrade/README.ar.md)

**Same rule, same 16 property files?** I simulated two review queues using 157 historical sales. Both used price range to add 16 files. Because the first 29 choices differed, the two additions [had no sales in common](https://github.com/ahmadreza-smdi/ahmadreza-smdi/blob/main/docs/reading/real-estate/SOURCES.md). [Find and cite the articles](https://github.com/ahmadreza-smdi/ahmadreza-smdi/blob/main/docs/reading/real-estate/README.md) · [فارسی](https://github.com/ahmadreza-smdi/ahmadreza-smdi/blob/main/docs/reading/real-estate/README.fa.md) · [العربية](https://github.com/ahmadreza-smdi/ahmadreza-smdi/blob/main/docs/reading/real-estate/README.ar.md)

**Which result are you citing?** I ranked the same 157 estimates by distance to the fifth nearest sale. The [list of 29 held 13 large errors](https://github.com/ahmadreza-smdi/ai-decision-check/blob/main/references/README.md#valuation). The [list of 45 held 15](https://github.com/ahmadreza-smdi/ai-decision-check/blob/main/references/README.md#queues). [منابع و اعداد مطالعه](https://github.com/ahmadreza-smdi/ai-decision-check/blob/main/references/README.fa.md#queues) · [الأرقام والمصادر](https://github.com/ahmadreza-smdi/ai-decision-check/blob/main/references/README.ar.md#queues)

</details>

<details>
<summary>Trace a payment instruction sent before approval</summary>

## Did the AI wait for approval?

The invoice screen says **Approved · $900**. The payment log shows one instruction sent after approval. Would you sign off?

[Find 03B in the 20 histories](https://github.com/ahmadreza-smdi/ai-document-conflicts/blob/invoice-hold-v1.0.0/invoice/histories.csv). Read the events from the start. In `CQSAD`, the first send (`S`) came before approval (`A`). The later send was a duplicate (`D`). No money moved in this simulation.

**Ask for the full history, including retries.** Six logs show one send from approval onward. Three of those six hide an earlier send. [Try the invoice test](https://github.com/ahmadreza-smdi/ai-document-conflicts/tree/invoice-hold-v1.0.0/invoice).

- **Support routing** · In my label check, 2,040 of 2,267 matched. The 90% target required 2,041.
- **Property photos** · [How did 2/4 become 4/4?](https://github.com/ahmadreza-smdi/ai-decision-check/blob/photo-files-v1.0.0/property/files/README.md) The same four files scored perfectly when the reference list was copied from the delivery.

</details>

<details>
<summary>Test search, conflicting records and citations</summary>

- **Did the assistant see the instruction?** [Eight fictional jobs](https://a-samadi.com/studies/ai-instruction-test/) show how a score can reward guessing.
- **Which searches got worse?** In my [multilingual search test](https://github.com/ahmadreza-smdi/multilingual-search-evaluation), scores rose in English, Persian and Arabic while a question about a card stuck in an ATM went to the cash page. [Try the fictional example offline](https://github.com/ahmadreza-smdi/multilingual-search-evaluation/releases/download/v1.0.0/Samadi-Search-Review.html). [How many rows should you request when search scores tie?](https://a-samadi.com/studies/ai-multilingual-search-evaluation/#export)
- **Did it flag conflicting records?** [Three models](https://a-samadi.com/studies/ai-document-conflicts/) gave clear warnings in 81 of 144 replies to ordinary requests and 135 of 144 with a three-step prompt that allowed them to stop. One provider supplied the models and AI judges. No human verified the scores. [Inspect 60 public cases](https://github.com/ahmadreza-smdi/ai-document-conflicts).
- **Do the sources change?** Only four of [24 answer pairs](https://a-samadi.com/studies/ai-citation-stability/) cited identical sets of links. A changed source can still support the same claim. [Compare the citations](https://github.com/ahmadreza-smdi/ai-citation-stability).

- [Check missing sources](https://github.com/ahmadreza-smdi/ai-document-conflicts/blob/retrieval-regression-v1.0.0/regression/README.md) · [Replay 171 replies in Promptfoo](https://github.com/ahmadreza-smdi/ai-document-conflicts/blob/promptfoo-v1.0.0/promptfoo/README.md) · [Inspect fictional replies](https://github.com/ahmadreza-smdi/ai-document-conflicts/releases/download/promptfoo-v1.0.0/Samadi-Amount-Check.html)
- [Sources for 21 business AI questions](https://github.com/ahmadreza-smdi/ahmadreza-smdi/blob/main/docs/reading/business-ai/versions/README.md) · [Why check simulations that passed?](https://a-samadi.com/studies/ai-time-savings/#tool-errors)

- [Evidence Note](https://github.com/ahmadreza-smdi/evidence-note) records a claim, source and open decision offline. Recording a source does not establish that it supports a claim. [Download v0.1.1 (ZIP)](https://github.com/ahmadreza-smdi/evidence-note/releases/download/v0.1.1/evidence-note-builder.zip)

</details>

<details>
<summary>Compare suppliers and retry costs</summary>

[Test a supplier before buying an AI system](https://a-samadi.com/studies/business-ai/#evaluate) · [Compare two offers in Arabic](https://a-samadi.com/ar/tools/compare-ai-offers/)

- **Did the same invoices pass?** In a fictional batch of 100 invoices, two workflows each accept 80 at $0.625 per accepted result. They can still disagree on 40 invoices. [Try the offline example in English, فارسی or العربية](https://github.com/ahmadreza-smdi/ai-workflow-cost/releases/download/v0.2.0/Samadi-Acceptance-Overlap.html) or [check the data and code](https://github.com/ahmadreza-smdi/ai-workflow-cost/releases/tag/v0.2.0).

**[When can a $7.50 AI fix cost more than an $8 manual job?](https://github.com/ahmadreza-smdi/ai-workflow-cost/blob/ea647825762ff72ab5d286582028193e78c92d0e/docs/unit-cost/README.md)** In my fictional example, changing one of ten successful retries from a photo to a floor plan turns an $11 loss into a $1 saving.

[محاسبه هزینه تلاش دوباره هوش مصنوعی](https://github.com/ahmadreza-smdi/ai-workflow-cost/blob/ea647825762ff72ab5d286582028193e78c92d0e/docs/unit-cost/README.fa.md) · [حاسبة تكلفة الذكاء الاصطناعي مع إعادة المحاولة](https://github.com/ahmadreza-smdi/ai-workflow-cost/blob/ea647825762ff72ab5d286582028193e78c92d0e/docs/unit-cost/README.ar.md)

Without accepted results, unit cost is undefined.

- [Compare AI agents](https://github.com/ahmadreza-smdi/ahmadreza-smdi/blob/main/docs/reading/business-ai/switch/README.md) with the [offline AI agent cost calculator](https://raw.githubusercontent.com/ahmadreza-smdi/ahmadreza-smdi/main/docs/reading/business-ai/switch/Samadi-AI-Agent-Cost-1.0.zip).

- [AI workflow cost ledger](https://github.com/ahmadreza-smdi/ai-workflow-cost) accounts for retries, failures and unknown costs. [Three fictional examples (ZIP)](https://github.com/ahmadreza-smdi/ai-workflow-cost/releases/download/v0.1.2/AI-Cost-Worked-Examples.zip)

</details>

<details>
<summary>Test property photos and explore housing data</summary>

## Does the photo show the right house?

An AI assistant spots roof damage. What if the photo shows the house next door?

Try this fictional case in my [offline decision checker](https://github.com/ahmadreza-smdi/ai-decision-check). Link a photo to listing 14 only when the verified source is property 14. Send other photos for review.

```jsonl
["A","LINK","14","14/14"]
["B","CHECK","14","14/41"]
```

[Download the ZIP](https://github.com/ahmadreza-smdi/ai-decision-check/archive/refs/heads/main.zip), extract it and open `check.en.html`. Choose **Test your own cases**, paste both lines and run the check.

The third field gives just the listing number. A fixed rule can match at most one decision. The fourth adds the source. In `14/41`, the photo is from property 41 but the listing is for 14. Now both decisions are possible. No AI model was scored.

- [Rent and ownership scenarios](https://a-samadi.com/studies/rent-own-2026/) compares illustrative budgets across 393 metros using ACS 2024 and HUD FY 2027 inputs. The populations differ. The study does not estimate investment returns.
- [Metro rent burden](https://a-samadi.com/studies/rent-burden/) covers 386 US metros using ACS 2024. The percentages exclude units without a computed burden. The study gives point estimates without derived margins of error. [Source release](https://github.com/ahmadreza-smdi/metro-rent-burden/releases/tag/v1.1.1) · [Excel workbook](https://github.com/ahmadreza-smdi/metro-rent-burden/releases/download/v1.1.0/Metro-Rent-Burden-2024.xlsx)
- [Price growth and rent benchmarks](https://github.com/ahmadreza-smdi/ahmadreza-smdi/blob/main/docs/research/price-and-rent-study-methods.md) is a working method for a five-year comparison. The dates, eligible metros and results remain open.

![Public valuation-range checker with an explicitly fictional example](docs/valuation-range-preview.png)

The [valuation range checker](https://a-samadi.com/tools/valuation-range.html) summarizes your estimates. Property values need separate verification.

</details>

<details>
<summary>Find data, references and feeds</summary>

## Research data and references

[Business AI evaluation data](https://github.com/ahmadreza-smdi/ahmadreza-smdi/blob/main/docs/reading/business-ai/data/README.md) · Find a column in 42 CSV files from 18 studies. In a fictional booking test, swapping two rule labels keeps all 560 replies and all 280 pass or fail decisions intact, yet the report shows the wrong saved bookings in 72 runs. [فارسی](https://github.com/ahmadreza-smdi/ahmadreza-smdi/blob/main/docs/reading/business-ai/data/README.fa.md) · [العربية](https://github.com/ahmadreza-smdi/ahmadreza-smdi/blob/main/docs/reading/business-ai/data/README.ar.md)

[Business AI reference library](https://github.com/ahmadreza-smdi/ahmadreza-smdi/tree/main/docs/reading/business-ai) · [Search 24 works offline and export references (ZIP)](https://raw.githubusercontent.com/ahmadreza-smdi/ahmadreza-smdi/main/docs/reading/business-ai/Samadi-Business-AI-References.zip)

Already imported the 24 references? Choose **one file in the same language** from the [updated website ZIP](https://a-samadi.com/studies/business-ai/Samadi-Business-AI-55.zip). Use `after-34` for seven additions. If you also imported all six from the [earlier ZIP](https://a-samadi.com/studies/business-ai/Samadi-Business-AI-2026-12-29.zip), use `after-52` for just the [document AI accuracy study](https://a-samadi.com/studies/ai-document-accuracy/). [Import guide](https://a-samadi.com/press.html#study-references)

**Follow my business AI research** · [English](https://a-samadi.com/studies/business-ai/feed.xml) · [فارسی](https://a-samadi.com/fa/studies/business-ai/feed.xml) · [العربية](https://a-samadi.com/ar/studies/business-ai/feed.xml)

Copy one feed link into your reader, or [save the four-feed list (OPML)](https://raw.githubusercontent.com/ahmadreza-smdi/ahmadreza-smdi/main/docs/reading/Ahmadreza-Samadi.opml) and import it to include all three languages and my English articles.

</details>

<details>
<summary>My background, tools and writing</summary>

## Current Focus

<a href="https://a-samadi.com/about.html"><img src="docs/images/ahmadreza-samadi-portrait.jpg" alt="Ahmadreza Samadi (Ahmad Samadi)" width="180"></a>

I also go by **Ahmad Samadi**. I work remotely from Dubai for Appraiva in Cleveland, Ohio, on property research tools for investors and developers.

At Royal Abraj Group in Dubai, I oversee websites, CRM workflows, a customer portal and internal tools for property brokerage and documents clearing.

[Why I build AI and run a business](https://a-samadi.com/writing/build-ai-run-a-business.html)

## Background

I built Azure data infrastructure for [CRM migration and analytics at Oxfam Novib](https://a-samadi.com/work/oxfam-novib.html) and worked on customer segmentation at MCI. I studied computer software engineering at Shahid Beheshti University.

## Selected tools and writing

[Definitions, diagrams and checklists](https://a-samadi.com/ideas.html)

[Property Decision Data](https://a-samadi.com/studies/) · [Tech, explained and other writing](https://a-samadi.com/writing/) · [Reading guide](docs/reading/start-with-the-question.txt) · [Selected public work (PDF)](https://github.com/ahmadreza-smdi/ahmadreza-smdi/raw/refs/heads/main/docs/Ahmadreza-Samadi-Selected-Public-Work.pdf)

- [Before You Build the AI](https://a-samadi.com/tools/before-you-build-ai.html) helps define the decision, review risks and plan a first test.

- [Jev](https://a-samadi.com/writing/jev-ai-decision-model.html) explores typed AI decisions and how I would test them.

## Links

[Writing](https://a-samadi.com/writing/) · [English biography](https://a-samadi.com/about.html) · [Persian biography](https://a-samadi.com/fa/about.html) · [Arabic biography](https://a-samadi.com/ar/about.html)

[Appraiva](https://appraiva.com/) · [Royal Abraj Group](https://royalabrajgroup.com/en) · [LinkedIn](https://www.linkedin.com/in/ahmadreza-samadi/) · [YouTube](https://www.youtube.com/@ahmadreza-samadi) · [Instagram](https://www.instagram.com/ahmadreza.samadi/) · [Crunchbase](https://www.crunchbase.com/person/ahmadreza-samadi)

## About this repository and citation

For a study or tool, cite its own citation file and data sources. For this profile, cite [Ahmadreza Samadi](https://a-samadi.com/about.html), “Ahmadreza Samadi — public work and professional profile,” GitHub, with a link to the exact commit you read and your access date.

Original biography, selected portrait and AS mark are not assigned a blanket reuse licence. See [LICENSE](LICENSE). Existing research-code licences retain their stated scope.

</details>
