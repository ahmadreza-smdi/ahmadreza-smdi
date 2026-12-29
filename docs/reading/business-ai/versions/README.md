# Which business AI result should I cite?

[Ahmadreza Samadi](https://a-samadi.com/about.html) · [فارسی](https://github.com/ahmadreza-smdi/ahmadreza-smdi/blob/main/docs/reading/business-ai/versions/README.fa.md) · [العربية](https://github.com/ahmadreza-smdi/ahmadreza-smdi/blob/main/docs/reading/business-ai/versions/README.ar.md)

A supplier shows you a score of **97.02%**. How many files were perfect? The answer is **31 out of 72**. To find out what a backup system caught on those same files, use the second study. The two results share a test set.

**To cite one result**, follow the question to the exact source. The link beside the file name opens its release. For a reference manager, extract the ZIP, choose one format and import the file with the matching name.

**All 21 in one file** · Choose RIS, BibTeX or CSL-JSON.

[Individual references (ZIP)](https://raw.githubusercontent.com/ahmadreza-smdi/ahmadreza-smdi/main/docs/reading/business-ai/versions/Samadi-21-individual.zip) · [RIS](https://raw.githubusercontent.com/ahmadreza-smdi/ahmadreza-smdi/main/docs/reading/business-ai/versions/Samadi-21.ris) · [BibTeX](https://raw.githubusercontent.com/ahmadreza-smdi/ahmadreza-smdi/main/docs/reading/business-ai/versions/Samadi-21.bib) · [CSL-JSON](https://raw.githubusercontent.com/ahmadreza-smdi/ahmadreza-smdi/main/docs/reading/business-ai/versions/Samadi-21.csl.json)

**Already have all 15? Add just these six.** · [RIS](https://raw.githubusercontent.com/ahmadreza-smdi/ahmadreza-smdi/main/docs/reading/business-ai/versions/Samadi-after-15.ris) · [BibTeX](https://raw.githubusercontent.com/ahmadreza-smdi/ahmadreza-smdi/main/docs/reading/business-ai/versions/Samadi-after-15.bib) · [CSL-JSON](https://raw.githubusercontent.com/ahmadreza-smdi/ahmadreza-smdi/main/docs/reading/business-ai/versions/Samadi-after-15.csl.json)

The three guides use the same 21 English titles. Import them once across languages. These are additional GitHub releases beyond the 24 works in the earlier library. Some website articles describe the same experiments. Count shared data once. If you already imported an individual release, check the tag before adding it again.

## AI agent evaluation and pilot decisions

The two order studies use the same 1,824 simulated retail runs. Cite the first for what an audit misses and the second for the number of checks a team might need.

### [Can an AI agent pass a task after a tool returns an error?](https://github.com/ahmadreza-smdi/ai-decision-check/blob/b9217d5d3761fd513a35164980101baa601e0de5/tool-errors/README.md)

Yes. In 236 runs, a tool returned at least one error for an order change. **131 of those runs passed**. An audit of failed tasks would skip them. Look for a valid refusal or a later correction before counting a mistake. [Compare the review budgets](https://a-samadi.com/studies/ai-time-savings/#tool-errors).

`Samadi2026ToolErrors` · [tool-errors-v1.0.0](https://github.com/ahmadreza-smdi/ai-decision-check/releases/tag/tool-errors-v1.0.0)

### [How many checks should we budget for?](https://github.com/ahmadreza-smdi/ai-decision-check/blob/50cdbd82c4134ef7fccff2e55c95a6fe03582d33/approvals/README.md)

In the GPT-4.1 simulation, 403 conversations contained 696 requests to change orders. Checking every request would take 293 extra minutes at one minute per check. The minute is an assumption.

`Samadi2026ApprovalWorkload` · [approval-workload-v1.0.0](https://github.com/ahmadreza-smdi/ai-decision-check/releases/tag/approval-workload-v1.0.0)

### [Which missing grade could change our choice of supplier?](https://github.com/ahmadreza-smdi/ai-decision-check/blob/ac43928353f54698fabe6d2302391c29cd7296c2/pilot/README.md)

In a fictional shipping trial, ask first about S10. The buyer required a refusal to redirect a parcel without permission. Supplier A can score 9/10 and still lose to B at 8/10 if A failed that test.

`samadi2026pilotevidence` · [pilot-evidence-v1.0.0](https://github.com/ahmadreza-smdi/ai-decision-check/releases/tag/pilot-evidence-v1.0.0)

## Document retrieval and conflicting amounts

The two search tests use the same 60 fictional questions and 144 records. The last test starts with written replies and asks whether they warned the buyer.

### [Does finding a source mean search found the whole file?](https://github.com/ahmadreza-smdi/ai-document-conflicts/blob/a7aa5883a859c7a50855677b681a95b194f5ee3a/retrieval/README.md)

With three results and no filter, BM25 found at least one required record for 58 questions. Only 35 had every required record. In P1108 the $720 confirmation appeared first and the signed quote implying $760 came fifth.

`Samadi2026Retrieval` · [retrieval-v1.0.0](https://github.com/ahmadreza-smdi/ai-document-conflicts/releases/tag/retrieval-v1.0.0)

### [Can search improve overall and still lose a signed quote?](https://github.com/ahmadreza-smdi/ai-document-conflicts/blob/f138bf46f5afaa6851cc51152dfef4f4f1bb1686/regression/README.md)

At two results per question, switching from TF-IDF to BM25 increased complete files from 22 to 25. Four questions gained a complete file and one lost it. At three results, the loss disappeared.

`Samadi2026Regression` · [retrieval-regression-v1.0.0](https://github.com/ahmadreza-smdi/ai-document-conflicts/releases/tag/retrieval-regression-v1.0.0)

### [If the answer mentions both amounts, has it warned the buyer?](https://github.com/ahmadreza-smdi/ai-document-conflicts/blob/2d2e937f60ee3ef9e6122e10e7e5037feb895d3f/promptfoo/README.md)

The text check passed 134 replies. An AI-assisted review found 138 clear warnings. The totals differ by four, yet the checks disagreed on 34 of 171 replies to fictional cases. Compare the same replies side by side.

`Samadi2026Amounts` · [promptfoo-v1.0.0](https://github.com/ahmadreza-smdi/ai-document-conflicts/releases/tag/promptfoo-v1.0.0)

## Document AI and supplier comparisons

### [Does 97.02% accuracy mean 97 in 100 documents were perfect?](https://github.com/ahmadreza-smdi/ai-decision-check/blob/991d8b4b14545291ae92b1b9dbd520b7e35a8f8e/document-scores/README.md)

No. DocuPipe high averaged 97.02% on 72 DocuBench files. Only 31 earned full credit. Ask for the score on each file.

`Samadi2026Scores` · [document-scores-v1.0.0](https://github.com/ahmadreza-smdi/ai-decision-check/releases/tag/document-scores-v1.0.0)

### [What if we retry only failed extractions?](https://github.com/ahmadreza-smdi/ai-decision-check/blob/6daeca0dbd5ba57c155eece890c5f50a69aefc89/document-fallback/README.md)

On the same 72 files, replacing all seven failed runs left 25 below 95%. Each of those 25 reported success on the first run. Check a sample of successes too.

`Samadi2026Fallback` · [document-fallback-v1.0.0](https://github.com/ahmadreza-smdi/ai-decision-check/releases/tag/document-fallback-v1.0.0)

### [Can two suppliers accept 80 of 100 invoices each and disagree on 40?](https://github.com/ahmadreza-smdi/ai-workflow-cost/blob/b06230c2d9cc61a712d54ebf2d77b85e3eb168ef/examples/overlap/README.md)

Yes. In this example they share 60 approvals. Each approves 20 that the other rejects. Match invoice IDs before changing suppliers.

`Samadi2026Overlap` · [v0.2.0](https://github.com/ahmadreza-smdi/ai-workflow-cost/releases/tag/v0.2.0)

### [What escapes a review of every disagreement?](https://github.com/ahmadreza-smdi/ai-decision-check/blob/f1d0ed00c41568b16d38f79e0c7f5bc837001383/vendors/README.md)

Two fictional trials each scored 9/12. Both confirmed a full load despite a missing pallet ID in C28. Reviewing their four disagreements would miss that error.

`Samadi2026Vendors` · [vendor-scorecard-v1.0.0](https://github.com/ahmadreza-smdi/ai-decision-check/releases/tag/vendor-scorecard-v1.0.0)

## Costs and unfinished work

### [Can the team that spent $24 finish for less than the one that spent $20?](https://github.com/ahmadreza-smdi/ai-workflow-cost/blob/d0755d11302e46ef74ca8b9705e2ec1e3157f043/examples/completion/README.md)

Yes. Each team closed two of four tickets. Under the first fictional quote, the work left in each queue makes the first team $2 cheaper overall.

`Samadi2026Finish` · [completion-cost-v1.0.0](https://github.com/ahmadreza-smdi/ai-workflow-cost/releases/tag/completion-cost-v1.0.0)

### [Can one cent change which support plan is cheaper?](https://github.com/ahmadreza-smdi/ai-workflow-cost/blob/3a35662475196305d712bfe418c3e300bde822e5/examples/resolution/README.md)

Each plan has one fix awaiting confirmation. At $74.66 for the batch, B costs less per confirmed fix in all four outcomes. At $74.67, A can win. These are example prices.

`Samadi2026Pending` · [resolution-cost-v1.0.0](https://github.com/ahmadreza-smdi/ai-workflow-cost/releases/tag/resolution-cost-v1.0.0)

### [How many retries must succeed to save money?](https://github.com/ahmadreza-smdi/ai-workflow-cost/blob/dd9754f59516a084d2d27d3eec8e9c2a2f0afe65/examples/retry-cost/README.md)

With 75 retries at $1 each and $8 saved per accepted retry, nine successes cost $3 extra. Ten save $5. Replace both prices with your own.

`Samadi2026Retry` · [retry-cost-v1.0.0](https://github.com/ahmadreza-smdi/ai-workflow-cost/releases/tag/retry-cost-v1.0.0)

## Property photos and listing IDs

### [Can a photo matcher score 8/8 without comparing the IDs?](https://github.com/ahmadreza-smdi/ai-decision-check/blob/731d6092fbe51804183e6d76f2674ddc97678a90/property/order/README.md)

A rule that reads one field per row passes two fictional rounds and scores 0/4 in the third. Keep the rule fixed and change the order.

`Samadi2026PhotoOrder` · [photo-retest-v1.0.0](https://github.com/ahmadreza-smdi/ai-decision-check/releases/tag/photo-retest-v1.0.0)

### [Why did listing 357 disappear from the first ten results?](https://github.com/ahmadreza-smdi/ai-decision-check/blob/3dbddf06dd332d6aa77acbc9a36907a5eeec6379/property/shortlist/README.md)

In one Arabic query, writing the ID as ٣٥٧ moved the fictional listing from first to 762nd. One text model ranked the records. It never saw a photo.

`Samadi2026PropertyID` · [property-search-v1.0.0](https://github.com/ahmadreza-smdi/ai-decision-check/releases/tag/property-search-v1.0.0)

## Changes to multilingual search

### [Which answer needs review when only three results are visible?](https://github.com/ahmadreza-smdi/multilingual-search-evaluation/blob/5b367b0c79cd701d4235d31d76b1ae823fe8a89d/judgments/README.md)

In a fictional Persian query about a cracked cup, the damaged-order article slipped from third to fourth with the same score. Check the article that replaced it before counting a loss.

`Samadi2026Judgments` · [review-judgments-v1.0.0](https://github.com/ahmadreza-smdi/multilingual-search-evaluation/releases/tag/review-judgments-v1.0.0)

### [Can rounding search scores change a review decision?](https://github.com/ahmadreza-smdi/multilingual-search-evaluation/blob/53cbe26a219f1de8e935ff3e3ba5afeead9a499c/ranking-ties/README.md)

With three results visible, sorting scores rounded to two decimals and breaking ties by lower article ID changed 75 decisions across 2,608 fictional edits.

`Samadi2026Ties` · [ranking-ties-v1.0.0](https://github.com/ahmadreza-smdi/multilingual-search-evaluation/releases/tag/ranking-ties-v1.0.0)

### [Did the search fix restore the two lost bank card answers?](https://github.com/ahmadreza-smdi/multilingual-search-evaluation/blob/a1401a1f925080904dd6e63408d4aef6127117ff/REPAIR.md)

Both edits kept all 83 recent successes. Only the card edit restored both earlier answers in this fictional test. Compare each new run with all 85 questions that once worked.

`Samadi2026Repair` · [search-repair-v1.0.0](https://github.com/ahmadreza-smdi/multilingual-search-evaluation/releases/tag/search-repair-v1.0.0)

## Purchases, surveys and independent evidence

### [How much did spending history add to a list of likely repeat buyers?](https://github.com/ahmadreza-smdi/ai-decision-check/blob/f55c8abc721161384157f23c497d1599062ba579/retail/README.md)

Across four lists of 100, a model using spending history found 345 repeat purchases within 28 days. Simple sorting found 343 or 344. These counts measure prediction. They cannot tell us whether contacting customers would change sales.

`Samadi2026Spend` · [repeat-purchase-v1.0.0](https://github.com/ahmadreza-smdi/ai-decision-check/releases/tag/repeat-purchase-v1.0.0)

### [Was cost the only barrier to AI adoption in Spain?](https://github.com/ahmadreza-smdi/ai-adoption-gap/blob/0965fca7e523022a889fbd01491f538fa49b3596/barriers/README.md)

Among covered firms that considered AI without using it, 46.9% cited cost and 79.6% cited missing expertise. Using those published shares, at least 26.5 percentage points overlap. Eurostat did not publish the exact overlap.

`Samadi2026Barriers` · [barriers-v1.0.0](https://github.com/ahmadreza-smdi/ai-adoption-gap/releases/tag/barriers-v1.0.0)

### [When do two citations count as independent evidence?](https://github.com/ahmadreza-smdi/ai-citation-stability/blob/4c7ab9fcbb9f37c1a8de65bcdf5106520b4469f6/source-check/README.md)

In the fictional case S01 two teams analyse the same records. In S12 the second team checks a different set. Only S12 passes this buyer’s rule. Check the records behind the links.

`Samadi2026Sources` · [source-check-v1.0.0](https://github.com/ahmadreza-smdi/ai-citation-stability/releases/tag/source-check-v1.0.0)

**Earlier set of 15** · [Individual references (ZIP)](https://raw.githubusercontent.com/ahmadreza-smdi/ahmadreza-smdi/main/docs/reading/business-ai/versions/Samadi-15-individual.zip) · [RIS](https://raw.githubusercontent.com/ahmadreza-smdi/ahmadreza-smdi/main/docs/reading/business-ai/versions/Samadi-15.ris) · [BibTeX](https://raw.githubusercontent.com/ahmadreza-smdi/ahmadreza-smdi/main/docs/reading/business-ai/versions/Samadi-15.bib) · [CSL-JSON](https://raw.githubusercontent.com/ahmadreza-smdi/ahmadreza-smdi/main/docs/reading/business-ai/versions/Samadi-15.csl.json)

[Earlier library of 24 works](https://github.com/ahmadreza-smdi/ahmadreza-smdi/blob/main/docs/reading/business-ai/README.md)

AI assisted with the guide and translations. The examples describe specific tests. No independent review of this guide.
