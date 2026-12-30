# How to audit an AI model update by support topic

[Ahmadreza Samadi](https://a-samadi.com/about.html) · [English](README.md) · [فارسی](README.fa.md) · [العربية](README.ar.md)

## Read the result

Fix the set of requests, one correct topic per request and a common vocabulary. Compare the earlier and replacement predictions on each ID. Count a loss only if the earlier prediction was correct and the new one is wrong. Count a fix only for the reverse. The difference in the number correct equals fixes minus losses.

Group by the correct topic. This keeps the denominator fixed when a prediction moves between teams. Mark topics with fewer, equal or more correct predictions. To simulate a review that looks only at topics with declining accuracy, sum the losses in those topics. Subtract this from all losses to get the number that review misses.

The declining topics accounted for 79 of 110 losses in this replay. The remaining 31 were spread across 20 other topics. The scores tell you which groups declined, but identifying individual losses needs paired outcomes. These are counts of cases a review rule would exclude, with no assumption that a reviewer catches every included error. No live support operation was involved.

- [coverage.csv](coverage.csv) reports the directions separately for each sample. Topics with losses counts categories containing at least one previously correct case that became wrong. Each sample has 77 reference topics.
- [missed.csv](missed.csv) lists only topics with at least one loss and a flat or higher score. Each row describes the whole topic, including its correct totals, losses and fixes. No customer messages or identifiers are published here.
- Use the sample named `all` for the primary counts. For `unique_wording`, remove every test row whose lowercase sequence of ASCII words and numbers appears more than once in the test set. Recalculate the direction after removing those rows. This sensitivity check overlaps the original sample. Do not add the two samples together.

## Run on your own comparisons

Download [review.py](review.py). Python 3.10 or later is sufficient. There are no package installs, network calls or persistent outputs. Use de-identified files in a private folder. The detailed output can contain case IDs or topic names. Keep it private too.

    python3 review.py before.csv after.csv --show-ids
    python3 review.py before.csv after.csv --json

Both CSVs must start with the exact header `id,truth,prediction`. IDs use 1 to 100 ASCII letters, digits, dots, underscores or hyphens. Leading zeroes matter. Labels contain 1 to 160 characters, with no surrounding whitespace or control characters. The script compares labels literally. Check vocabulary, annotation quality, case selection and the meaning of abstentions yourself. Omitted cases in both files are invisible. Reconcile each file against the original request list before use.

A changed answer key or different ID sets stop comparison. The script cannot validate a shared but incorrect answer key. Lower, same and higher describe correct totals within each reference topic. The optional JSON includes per-topic counts. Adding `--show-ids` includes the IDs of all losses and the subset the rule misses. Do not use the script to grade open-ended answers without an agreed single label.

## Reproduce the public counts

1. Save [the exact earlier topic counts](https://raw.githubusercontent.com/ahmadreza-smdi/ai-workflow-cost/d765eea794148e5e821ec764cb6315280cc055b6/examples/negative-flips/topics.csv) as `topics.csv`. The [pinned source](https://github.com/ahmadreza-smdi/ai-workflow-cost/blob/d765eea794148e5e821ec764cb6315280cc055b6/examples/negative-flips/topics.csv) comes from an earlier comparison of two multinomial naïve Bayes classifiers trained on 10,003 English requests. The older classifier here uses words and adjacent word pairs. The replacement uses words only. The test set has 40 requests for each of 77 topics. See the [earlier method](https://github.com/ahmadreza-smdi/ai-workflow-cost/blob/d765eea794148e5e821ec764cb6315280cc055b6/examples/negative-flips/METHOD.md) for model settings, data checksums and instructions to rebuild predictions from the original dataset.
2. Place the files in this folder together with the unchanged input. From that directory run the following commands. The first checks the input digest and both result files byte for byte. The second runs the offline tests including all 243 possible predictions on a five-request shop example. Use the last command to create a fresh output directory.

        python3 rebuild.py topics.csv
        python3 -m unittest -v test_review
        python3 rebuild.py topics.csv --out my-results

This is an exploratory regrouping of previously examined data. It shares the same test examples with the linked study. The interpretation of the results assumes a common answer key and only describes these versions. Prepared with AI assistance, without external replication or independent review.

## Credits

Cite [Ahmadreza Samadi for the regrouping and checklist](citation.bib) and the original dataset authors separately. [Iñigo Casanueva, Tadas Temčinas, Daniela Gerz, Matthew Henderson and Ivan Vulić (2020)](https://aclanthology.org/2020.nlp4convai-1.5/) released [BANKING77](https://github.com/PolyAI-LDN/task-specific-datasets/tree/57ec275d8078af65b7731c2a98be812d844a6d6b/banking_data) under [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/). The input was tokenized, classified and aggregated. Here I grouped the aggregates by direction and counted excluded losses. The five fictional rows are from the [prior example](https://github.com/ahmadreza-smdi/ai-workflow-cost/blob/d765eea794148e5e821ec764cb6315280cc055b6/examples/negative-flips/README.md). For negative flips in model updates see [Yan et al.](https://arxiv.org/abs/2011.09161).

You may download and run these scripts locally. The [repository notice](../../../../LICENSE) remains in force. The source dataset and [earlier example](EXAMPLE-LICENSE.txt) retain their existing terms.
