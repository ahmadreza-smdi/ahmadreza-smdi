# Which business AI result should I cite?

[Ahmadreza Samadi](https://a-samadi.com/about.html) · [فارسی](https://github.com/ahmadreza-smdi/ahmadreza-smdi/blob/main/docs/reading/business-ai/versions/README.fa.md) · [العربية](https://github.com/ahmadreza-smdi/ahmadreza-smdi/blob/main/docs/reading/business-ai/versions/README.ar.md)

A supplier shows you a score of **97.02%**. How many files were perfect? The answer is **31 out of 72**. To find out what a backup system caught on those same files, use the second study. The two results share a test set.

**To cite one result**, follow the question to the exact source. The link beside the file name opens its release. For a reference manager, extract the ZIP, choose one format and import the file with the matching name.

**All 15 in one file** · Choose RIS, BibTeX or CSL-JSON.

[Individual references (ZIP)](https://raw.githubusercontent.com/ahmadreza-smdi/ahmadreza-smdi/main/docs/reading/business-ai/versions/Samadi-15-individual.zip) · [RIS](https://raw.githubusercontent.com/ahmadreza-smdi/ahmadreza-smdi/main/docs/reading/business-ai/versions/Samadi-15.ris) · [BibTeX](https://raw.githubusercontent.com/ahmadreza-smdi/ahmadreza-smdi/main/docs/reading/business-ai/versions/Samadi-15.bib) · [CSL-JSON](https://raw.githubusercontent.com/ahmadreza-smdi/ahmadreza-smdi/main/docs/reading/business-ai/versions/Samadi-15.csl.json)

The three guides use the same 15 English titles. Import them once across languages. These are additional GitHub releases beyond the 24 works in the earlier library. Some website articles describe the same experiments. Count shared data once. If you already imported an individual release, check the tag before adding it again.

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

[Earlier library of 24 works](https://github.com/ahmadreza-smdi/ahmadreza-smdi/blob/main/docs/reading/business-ai/README.md)

AI assisted with the guide and translations. The examples describe specific tests. No independent review of this guide.
