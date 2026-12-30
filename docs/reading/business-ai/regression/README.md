# Which errors does an AI regression test miss if you check only falling scores?

[Ahmadreza Samadi](https://a-samadi.com/about.html) · 30 December 2026 · [فارسی](README.fa.md) · [العربية](README.ar.md)

**31 of 110 newly wrong routes would go unchecked.** I compared two simple classifiers on 3,080 English BANKING77 support requests. A review restricted to topics where accuracy fell would include 79 lost answers. Another 7 were in topics with the same score and 24 in topics where accuracy improved.

[Ask a supplier for results by case](https://a-samadi.com/tools/compare-ai-models/#supplier) · [Check your own two CSV files](review.py) · [Get the 20 affected topics](missed.csv)

## How did a better score hide four new mistakes?

For a lost or stolen card, the first model routed 19 of 40 requests correctly. Its replacement got 22 right. Seven requests improved and four went from right to wrong. Look at just the score and you see an improvement of three.

| Topic accuracy | Topics | Lost | Fixed |
| --- | --- | --- | --- |
| Fell | 28 | 79 | 22 |
| Unchanged | 14 | 7 | 7 |
| Rose | 35 | 24 | 96 |
| All | 77 | 110 | 125 |

I grouped requests by their **correct topic**, using the same answer key and IDs before and after the change. A loss is a correct route that becomes wrong, also called a negative flip. A fix is the reverse. Across all topics, 125 fixes minus 110 losses gave 15 more correct routes. The two models can also disagree while both are wrong.

## AI model regression testing checklist for customer support

1. Ask for the same anonymous case IDs, reference topics and predicted topics from both versions. Resolve duplicates, missing predictions and changed reference labels first.
2. Mark every case that used to pass and now fails. Switch the order of the rows in one file to confirm that the result still matches by ID.
3. Group the losses by reference topic. For any topic you agreed to protect, inspect the lost cases even if the topic gained points. Decide on a threshold before you look at the new scores.

## Try a five-case example

Save [review.py](review.py), [before.csv](before.csv) and [after.csv](after.csv) together. With Python 3.10 or later, run the following command offline.

    python3 review.py --show-ids

The fictional shop scores two correct before and three after. Both versions get one of the two order requests right. The request to stop shipment, X1, changes from right to wrong. The corrected request, X4, changes the gift note. Which matters more to the shop?

For your own data the script alone is enough. Use two UTF-8 files with the header `id,truth,prediction`, one nonblank answer per field and one row per ID. Labels are exact and case-sensitive. Use the same vocabulary and one correct topic per request. Keep data local. The script prints counts by default. Use anonymous labels and IDs, especially with the optional detailed output.

    python3 review.py previous.csv candidate.csv --show-ids
    python3 review.py previous.csv candidate.csv --json

[Method, file rules and reproduction](METHOD.md) · [Summary counts](coverage.csv) · [Paired study](https://github.com/ahmadreza-smdi/ai-workflow-cost/blob/d765eea794148e5e821ec764cb6315280cc055b6/examples/negative-flips/README.md) · [Cite this analysis](citation.bib)

## What the result covers

I compared a word and word-pair classifier with one using words alone. This is a follow-up on the same two models and dataset, prepared with AI assistance. Removing all eight rows with repeated normalized wording left 3,072 requests and the same 31 missed losses. These are counts from a benchmark. They do not predict customer harm, the performance of another model or the time a reviewer would need. No independent review.

[Source data and authors](METHOD.md#credits) · [BANKING77, Casanueva et al. (2020)](https://aclanthology.org/2020.nlp4convai-1.5/) · [Negative flips, Yan et al.](https://arxiv.org/abs/2011.09161)
