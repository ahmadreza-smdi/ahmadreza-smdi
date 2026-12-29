# Which AI agent costs less once every request is finished?

[Ahmadreza Samadi](https://a-samadi.com/about.html) · AI agent evaluation · 29 December 2026 · [فارسی](README.fa.md) · [العربية](README.ar.md)

In this fictional pilot, B costs 24 cents per accepted result and A costs 30. B saves $1.80 when five urgent requests need manual work. With six urgent requests left, B costs 20 cents more than A. The acceptance counts stay at 76 for A and 75 for B.

**[Try the offline calculator (ZIP)](https://raw.githubusercontent.com/ahmadreza-smdi/ahmadreza-smdi/main/docs/reading/business-ai/switch/Samadi-AI-Agent-Cost-1.0.zip)** · [AI evaluation tools and the original cost example](https://a-samadi.com/tools/#example)

Fictional example with AI assistance. No independent review.

## What stays fixed?

Both agents handle the same 100 requests, 20 urgent and 80 routine. Review costs 50 cents a minute. A makes 120 attempts at 4 cents each plus 36 minutes of review. B makes 100 attempts at 6 cents plus 24 minutes. The resulting bills already include retries and review.

A person finishes each rejected request once. In the example, this costs an extra 100 cents for a routine request and 300 for an urgent one. The additional work starts after the original review.

| Offer | Accepted | Bill | Open urgent | Open routine | Total |
|---|---:|---:|---:|---:|---:|
| A | 76 | 2280 | 4 | 20 | 5480 |
| B, first file | 75 | 1800 | 5 | 20 | 5300 |
| B, second file | 75 | 1800 | 6 | 19 | 5500 |

Money in cents. Total includes finishing all open requests.

## Which two rows change the answer?

Compare U15 and R59. In the second file B leaves U15 for a person and accepts R59 instead. A stays unchanged. In each file the agents agree on 73 acceptances. B loses three cases that A accepted and gains two that A rejected.

[pilot-1.csv](pilot-1.csv) · [pilot-2.csv](pilot-2.csv)

## How to check the break-even point

In the second file B leaves two more urgent requests and one fewer routine request than A. The 480-cent saving plus the 100 cents saved on routine work covers 580 cents for the two extra urgent requests. At 290 cents each the offers tie. At 289 B costs less. At 291 A costs less.

For each offer, add the bill, the cost of finishing urgent requests and the cost of finishing routine requests. The smaller total costs less under these assumptions.

Ask the supplier for the number of open cases by priority, using the same requests, cutoff and acceptance rule. The original task list is needed to verify coverage. A lower total does not settle a safety or deadline requirement.

## Check your own paired results

Extract the ZIP. Open Switch-en.html for the example or run the commands below with Python 3.10 or later. Each CSV row represents a distinct task. Use local IDs only. Check both suppliers against your original list before joining the results. A case omitted from both files cannot be detected from their join.

```sh
python3 switch_cost.py pilot-1.csv --bill-a 2280 --bill-b 1800 --routine 100 --urgent 300
python3 switch_cost.py pilot-2.csv --bill-a 2280 --bill-b 1800 --routine 100 --urgent 300
python3 -m unittest -v
```

For a new comparison supply both bills and the two manual completion costs in whole cents. Mark accepted as 1 and rejected as 0. Keep missing grades out of both categories until resolved. A negative b_minus_a favours B. Do not count manual work already in the bills a second time.

```csv
case_id,priority,a_accepted,b_accepted
U15,urgent,1,0
R59,routine,1,1
```

This example assumes all remaining tasks are finished, each at a fixed cost by priority. It omits migration costs, delay and any quality difference after completion. The twelve rows are feasible count combinations with three losses and two gains. They have no assigned probabilities.

**Inputs and source code** · [pilot-1.csv](pilot-1.csv) · [pilot-2.csv](pilot-2.csv) · [scenarios.csv](scenarios.csv) · [switch_cost.py](switch_cost.py) · [test_switch_cost.py](test_switch_cost.py)

## Cite the example

Ahmadreza Samadi (2026). [Which AI agent costs less once every request is finished?](https://github.com/ahmadreza-smdi/ahmadreza-smdi/blob/main/docs/reading/business-ai/switch/README.md) (1.0). GitHub.

[BibTeX](Samadi-Switch.bib) · [RIS](Samadi-Switch.ris) · [CSL JSON](Samadi-Switch.csl.json)
