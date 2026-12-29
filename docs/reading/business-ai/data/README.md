# Business AI evaluation data · 42 CSV files from 18 studies

[Ahmadreza Samadi](https://a-samadi.com/about.html) · [فارسی](README.fa.md) · [العربية](README.ar.md)

[Find a table](#tables) · [Download the guide and booking test (ZIP)](https://raw.githubusercontent.com/ahmadreza-smdi/ahmadreza-smdi/main/docs/reading/business-ai/data/Samadi-Business-AI-Data-1.1.zip) · [Machine-readable catalogue](datapackage.json)

## Can every reply match while 72 booking records are wrong?

Yes. In Ahmadreza Samadi’s fictional booking test, a report can match all 560 replies and all 280 pass or fail decisions while assigning the wrong saved bookings to 72 runs. The mistake is swapping the names of two rules when reading the event log.

**Try one order.** Two people want the same appointment. In `ABABABAB`, they take turns. Each looks, checks, tries to save and gets a reply. Both get a yes under either rule.

| Rule | Who got a yes? | Whose booking was saved? | What failed? |
|---|---|---|---|
| `again` · check twice | A and B | A and B | The calendar accepted two bookings for one slot. |
| `unique` · allow one booking | A and B | A | B was told to come after the calendar rejected the booking. |

The first case needs a limit on bookings. In the second, the reply needs to depend on whether the calendar accepted the booking. The same replies can send the team looking for the wrong fix.

Across 70 event orders, each of these rules passes 34 runs and sends 106 positive replies. They differ on the saved booking in 36 orders. Swapping the labels misattributes 140 runs. In 72 of them the saved visitors change, 36 in each direction.

**Check the link between the files.** Match each step to an outcome on both `order` and `rule`. Each outcome has eight events. Matching on `order` alone yields 8,960 rows instead of 2,240. A label swap keeps 2,240 rows, so also compare the final saved visitors and replies with the outcome for each run.

[Original booking study](https://a-samadi.com/studies/ai-booking-confirmations/) · [All 24 rule assignments](permutations.csv)

The first four columns in the results give the source rule used for each intended rule. Only two assignments preserve every reply and every pass decision. Only the original also preserves every saved booking. Differences count runs. These are deliberately constructed reporting errors. The test did not measure any deployed model, supplier or real booking system.

## Use the files

Extract the ZIP. With Python 3.10 or later, run these commands inside the folder. The program uses the standard library and makes no network requests.

~~~sh
python3 tables.py --lang en --find unsupported_yes
python3 tables.py --lang en --identify outcomes.csv
python3 tables.py --booking
python3 -m unittest -v
~~~

The first command finds a column. The second matches the exact bytes of a saved file, even if renamed. The third reproduces the 24 comparisons. The last runs the tests. The ZIP includes the booking pair. The other tables remain at their original links.

## Which review table answers my question?

Both files have 44 rows, each describing a scenario. For a property search, use `review-lookup.csv`. In 900 fictional Persian queries with digits such as 357, checking up to six IDs saves 13,670 seconds compared with opening every file directly. This assumes five seconds per ID and one minute per file lookup.

For the cost of retrying a failed task, use `review-minutes.csv`. With three floor plans and seven photos recovered, 32 minutes of review at $30 an hour leaves no savings. One more minute puts retries $0.50 over the manual cost. These are assumed times and prices.

For a source reference, use the exact table ID. The command prints the study title, study and CSV links and file checksum. Check the original data credits in the study.

~~~sh
python3 tables.py --lang en --cite ai-property-id-search-review-lookup
python3 tables.py --lang en --cite ai-retry-cost-review-minutes
~~~

## Tables

One row can represent a survey estimate, a simulated event or a comparison. Adding the row counts across files would mix different units. For example, the three sector files named `figures.csv` have identical column names and six records each. Check the sector or use the file match before citing one.

### Booking and vendor decisions

| CSV file | Data rows | What one row represents | Study |
|---|---:|---|---|
| [outcomes.csv](https://a-samadi.com/studies/ai-booking-confirmations/outcomes.csv) | 280 | Final booking state for one event order and rule | [Study](https://a-samadi.com/studies/ai-booking-confirmations/) |
| [steps.csv](https://a-samadi.com/studies/ai-booking-confirmations/steps.csv) | 2,240 | One event in a booking run | [Study](https://a-samadi.com/studies/ai-booking-confirmations/) |
| [two-checks.csv](https://a-samadi.com/studies/ai-vendor-scorecard/two-checks.csv) | 672 | Two selected checks in one fictional scenario | [Study](https://a-samadi.com/studies/ai-vendor-scorecard/) |
| [case-coverage.csv](https://a-samadi.com/studies/ai-vendor-scorecard/case-coverage.csv) | 36 | Pair of omitted bakery orders | [Study](https://a-samadi.com/studies/ai-vendor-scorecard/) |
| [pilot-outcomes.csv](https://a-samadi.com/studies/ai-vendor-scorecard/pilot-outcomes.csv) | 144 | Omitted orders with both final grades | [Study](https://a-samadi.com/studies/ai-vendor-scorecard/) |
| [answers-en.csv](https://a-samadi.com/studies/ai-instruction-test/answers-en.csv) | 24 | English test input and expected action | [Study](https://a-samadi.com/studies/ai-instruction-test/) |
| [answers-fa.csv](https://a-samadi.com/studies/ai-instruction-test/answers-fa.csv) | 24 | Persian test input and expected action | [فارسی](https://a-samadi.com/fa/studies/ai-instruction-test/) |
| [answers-ar.csv](https://a-samadi.com/studies/ai-instruction-test/answers-ar.csv) | 24 | Arabic test input and expected action | [العربية](https://a-samadi.com/ar/studies/ai-instruction-test/) |

### Document review and citations

| CSV file | Data rows | What one row represents | Study |
|---|---:|---|---|
| [breakdown.csv](https://a-samadi.com/studies/ai-document-conflicts/breakdown.csv) | 161 | Count for a condition and response category | [Study](https://a-samadi.com/studies/ai-document-conflicts/) |
| [limits.csv](https://a-samadi.com/studies/ai-summary-missing-clauses/limits.csv) | 4 | Coverage at one record limit | [Study](https://a-samadi.com/studies/ai-summary-missing-clauses/) |
| [citations.csv](https://a-samadi.com/studies/ai-citation-stability/citations.csv) | 24 | Pair of answers and their sources | [Study](https://a-samadi.com/studies/ai-citation-stability/) |
| [pass-rates.csv](https://a-samadi.com/studies/ai-document-accuracy/pass-rates.csv) | 40 | Pass counts at one configuration and threshold | [Study](https://a-samadi.com/studies/ai-document-accuracy/) |
| [same-average.csv](https://a-samadi.com/studies/ai-document-accuracy/same-average.csv) | 72 | Two fictional scores for one document | [Study](https://a-samadi.com/studies/ai-document-accuracy/) |
| [schema-results.csv](https://a-samadi.com/studies/ai-document-accuracy/schema-results.csv) | 216 | Document and system under one schema dialect | [Study](https://a-samadi.com/studies/ai-document-accuracy/) |
| [field-agreement.csv](https://a-samadi.com/studies/ai-document-accuracy/field-agreement.csv) | 432 | Field comparisons by document, pair and rule | [Study](https://a-samadi.com/studies/ai-document-accuracy/) |

### Search and listings

| CSV file | Data rows | What one row represents | Study |
|---|---:|---|---|
| [case357.csv](https://a-samadi.com/studies/ai-property-id-search/case357.csv) | 54 | Rank interval for listing 357 in one search | [Study](https://a-samadi.com/studies/ai-property-id-search/) |
| [from_ascii_10.csv](https://a-samadi.com/studies/ai-property-id-search/from_ascii_10.csv) | 36 | Top ten changes for one comparison with ASCII digits | [Study](https://a-samadi.com/studies/ai-property-id-search/) |
| [depths.csv](https://a-samadi.com/studies/ai-property-id-search/depths.csv) | 324 | Search counts at one list length and setting | [Study](https://a-samadi.com/studies/ai-property-id-search/) |
| [ranks.csv](https://a-samadi.com/studies/ai-property-id-search/ranks.csv) | 48,600 | Rank interval for one source and search setting | [Study](https://a-samadi.com/studies/ai-property-id-search/) |
| [paired_ids.csv](https://a-samadi.com/studies/ai-property-id-search/paired_ids.csv) | 1,800 | Before and after ranks for one listing and variant | [Study](https://a-samadi.com/studies/ai-property-id-search/) |
| [review-lookup.csv](https://a-samadi.com/studies/ai-property-id-search/review-lookup.csv) | 44 | Simulated lookup time by query language, digit style and result limit | [Study](https://a-samadi.com/studies/ai-property-id-search/) |
| [listing-covers.csv](https://a-samadi.com/studies/ai-property-id-search/listing-covers.csv) | 12 | One arrangement of listing photos | [Study](https://a-samadi.com/studies/ai-property-id-search/) |
| [review-work.csv](https://a-samadi.com/studies/ai-property-id-search/review-work.csv) | 22 | Review workload for a language, digit style and display limit | [Study](https://a-samadi.com/studies/ai-property-id-search/) |
| [same-total.csv](https://a-samadi.com/studies/ai-multilingual-search-evaluation/same-total.csv) | 64 | One allocation of tied results | [Study](https://a-samadi.com/studies/ai-multilingual-search-evaluation/) |
| [review-order.csv](https://a-samadi.com/studies/ai-multilingual-search-evaluation/review-order.csv) | 60 | Loss weight and position of question 095 | [Study](https://a-samadi.com/studies/ai-multilingual-search-evaluation/) |
| [export-depth.csv](https://a-samadi.com/studies/ai-multilingual-search-evaluation/export-depth.csv) | 5 | Counts at one export length | [Study](https://a-samadi.com/studies/ai-multilingual-search-evaluation/) |
| [repair-checks.csv](https://a-samadi.com/studies/ai-multilingual-search-evaluation/repair-checks.csv) | 133 | One candidate edit tested | [Study](https://a-samadi.com/studies/ai-multilingual-search-evaluation/) |

### Time, costs and repeat purchases

| CSV file | Data rows | What one row represents | Study |
|---|---:|---|---|
| [summary.csv](https://a-samadi.com/studies/ai-repeat-purchase/summary.csv) | 3 | Model results for one customer list size | [Study](https://a-samadi.com/studies/ai-repeat-purchase/) |
| [schedules.csv](https://a-samadi.com/studies/ai-time-savings/schedules.csv) | 20 | Schedule and billing method | [Study](https://a-samadi.com/studies/ai-time-savings/) |
| [handoffs.csv](https://a-samadi.com/studies/ai-retry-cost/handoffs.csv) | 11 | Mix of expensive and inexpensive fixes | [Study](https://a-samadi.com/studies/ai-retry-cost/) |
| [review-minutes.csv](https://a-samadi.com/studies/ai-retry-cost/review-minutes.csv) | 44 | Simulated retry bill by mix of floor plans and photos and total review minutes | [Study](https://a-samadi.com/studies/ai-retry-cost/) |
| [tickets.csv](https://a-samadi.com/studies/ai-cost-per-resolution/tickets.csv) | 24 | One support issue under one plan | [Study](https://a-samadi.com/studies/ai-cost-per-resolution/) |
| [seven-quotes.csv](https://a-samadi.com/studies/ai-cost-per-resolution/seven-quotes.csv) | 7 | One assignment of prices to issues | [Study](https://a-samadi.com/studies/ai-cost-per-resolution/) |

### Business AI adoption

| CSV file | Data rows | What one row represents | Study |
|---|---:|---|---|
| [groups.csv](https://a-samadi.com/studies/business-ai-adoption/groups.csv) | 1,192 | Survey group across years and uses | [Study](https://a-samadi.com/studies/business-ai-adoption/) |
| [flags.csv](https://a-samadi.com/studies/business-ai-adoption/flags.csv) | 3,024 | Warning for a group and column | [Study](https://a-samadi.com/studies/business-ai-adoption/) |
| [dictionary.csv](https://a-samadi.com/studies/business-ai-adoption/dictionary.csv) | 146 | Definition of one code | [Study](https://a-samadi.com/studies/business-ai-adoption/) |
| [country-waves.csv](https://a-samadi.com/studies/business-ai-adoption/country-waves.csv) | 65 | Country in one survey wave | [Study](https://a-samadi.com/studies/business-ai-adoption/) |
| [countries.csv](https://a-samadi.com/studies/ai-adoption-gap/countries.csv) | 28 | Geography in the firm size comparison | [Study](https://a-samadi.com/studies/ai-adoption-gap/) |
| [figures.csv](https://a-samadi.com/studies/ai-real-estate-eu/figures.csv) | 6 | Real estate comparison, one survey value | [Study](https://a-samadi.com/studies/ai-real-estate-eu/) |
| [figures.csv](https://a-samadi.com/studies/ai-construction-eu/figures.csv) | 6 | Construction comparison, one survey value | [Study](https://a-samadi.com/studies/ai-construction-eu/) |
| [figures.csv](https://a-samadi.com/studies/ai-transport-storage-eu/figures.csv) | 6 | Transport and storage comparison, one survey value | [Study](https://a-samadi.com/studies/ai-transport-storage-eu/) |
| [eu-ai-share-checks.csv](https://a-samadi.com/studies/eu-ai-share-checks.csv) | 6 | One industry or comparison group and purpose | [Study 1](https://a-samadi.com/studies/ai-real-estate-eu/) · [Study 2](https://a-samadi.com/studies/ai-construction-eu/) · [Study 3](https://a-samadi.com/studies/ai-transport-storage-eu/) |

## Scope and credit

[Ahmadreza Samadi](https://a-samadi.com/about.html) compiled this guide on 30 December 2026. It covers distinct CSV addresses linked from 50 language editions of 18 business AI studies with dataset metadata. The study links describe the method, sources and limitations. The links for each table follow the selected language when available. The language of a study does not change the original columns.

The [data package](datapackage.json) lists byte counts, SHA-256 values, source pages and exact column names. It keeps cells as text. `recordCount` excludes the header. `rowMeaning` describes a record in three languages. Downloading the catalogue alone does not download the data. A mismatch can indicate a newer version or even a change in line endings. A match establishes file identity only.

Cite the original study and upstream data for any finding. For this comparison credit Ahmadreza Samadi, *Business AI evaluation data*, version 1.1, with the [guide](https://github.com/ahmadreza-smdi/ahmadreza-smdi/blob/main/docs/reading/business-ai/data/README.md) and the date accessed. Preserve the terms of each source. This catalogue grants no additional licence. Prepared with AI assistance, without independent review.
