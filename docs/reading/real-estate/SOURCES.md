# Which property sales went to review?

[Ahmadreza Samadi](https://a-samadi.com/about.html) · 30 December 2026 · [Article finder](README.md) · [فارسی](README.fa.md) · [العربية](README.ar.md)

**If the same rule selects the next 16 files, will it pick the same sales?** I simulated two review queues using 157 historical sales in Taiwan. In one, I selected the first 29 files by distance. In the other, I used price range. I kept each initial selection and added 16 files from the remaining sales by price range. The two sets of 16 had no sales in common.

| Rule for the first 29 | Large errors in the first 29 | Large errors in the next 16 by price range | Large errors in all 45 |
|---|---:|---:|---:|
| Distance | 13 | 5 | 18 |
| Price range | 9 | 6 | 15 |

For example, sale 221 ranked first by price range and fourteenth by distance in its period. It joined the **next** 16 after a distance start. After a price range start it was already in the **first** 29. The comparison above concerns only the additional files. The full lists of 45 do overlap.

## Reproduce the comparison

1. Save [compare.py](compare.py) and [review-capacity.csv](review-capacity.csv) in one folder.
2. Run `python3 compare.py` with Python 3.10 or later. It uses the standard library, reads the local file and prints CSV.
3. Compare the output with [which-sales.csv](which-sales.csv). Filter to one tie rule at a time. Compare sale IDs in the two groups of 16. The 64 rows cover two scenarios under each of two tie rules.

Within each of four periods, take the first 20% of files and expand to 30%, rounding both counts down. Keep the initial choices fixed. For the added places, take the remaining sales with the largest range of prices per unit area among the five nearest earlier sales. A distance start gives priority to the largest distance to the fifth neighbour. A price range start uses the range rule from the beginning. Hold the estimates fixed at the median unit price of those five earlier sales.

A large error means an absolute gap of at least 20% of the recorded sale price per unit area. Across all 157 sales there were 37. The same 5 and 6 counts and zero overlap held with smaller IDs first and with larger IDs first for ties. Individual IDs can differ.

## What to cite

- For the **overlap calculation**, cite Ahmadreza Samadi (2026), *Which property sales went to review?* [Study reference](overlap.ris). This is an exploratory follow-up to known results, prepared with AI assistance and without independent review.
- For the **original rankings**, see the [pinned analysis and assumptions](https://github.com/ahmadreza-smdi/ai-decision-check/blob/7c6285cb913ab121813df8bb55e24603bd4deab0/property/extra-reviews/README.md) and [row selections](https://github.com/ahmadreza-smdi/ai-decision-check/blob/7c6285cb913ab121813df8bb55e24603bd4deab0/property/extra-reviews/files.csv).
- For **the underlying data**, cite I-Cheng Yeh (2018), [Real Estate Valuation](https://doi.org/10.24432/C5J30W), UCI Machine Learning Repository. [Original record](https://archive.ics.uci.edu/dataset/477/real+estate+valuation+data+set). The input here is a historical subset with computed estimates, distances, ranks, error flags and selection groups. It matches [the earlier input](https://github.com/ahmadreza-smdi/ai-decision-check/blob/7c6285cb913ab121813df8bb55e24603bd4deab0/property/extra-reviews/review-capacity.csv). The new output lists the added files, their positions and error flags under both starts and tie rules. Both CSV files are available under [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/).

The counts describe the files selected for review. They do not measure corrections, reviewer costs, present-day property values or performance in other markets.
