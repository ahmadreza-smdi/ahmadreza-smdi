# How to use the question finder

[Ahmadreza Samadi](https://a-samadi.com/about.html) · 30 December 2026

Start with the business decision. If a buyer needs to compare two vendors, try “supplier”. If the question is how to choose cases for human review, try “review” and compare what the two lists missed. For costs, look for “retry” and “cost” separately. Open the source and read its units, population and limitations before quoting a number.

## What was counted

I checked the English, Persian and Arabic study and tool pages at a-samadi.com whose paths end in a single directory after /studies/ or /tools/. I excluded category indexes, individual .html pages and deeper paths. I counted H2 to H4 headings inside the main content that contain a question mark in either script. The page title gives context when the same question appears in multiple studies.

| Language | Pages checked | Pages with questions | Headings | Single | Shared | Page |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| English | 40 | 39 | 174 | 143 | 14 | 17 |
| فارسی | 38 | 37 | 180 | 144 | 17 | 19 |
| العربية | 33 | 33 | 164 | 141 | 18 | 5 |
| Total | 111 | 109 | 518 | 428 | 49 | 41 |

The 518 entries contain 511 distinct heading strings. The same wording can belong to several pages. Translations also count separately. These counts describe the index only. They say nothing about search volume or independent use.

## Read the CSV

Each row holds the language, question, page title, source URL and link scope. The three worked examples come first in each language. Other rows follow page URL order and then reading order.

I used the nearest ID on the heading or an enclosing element below the main or article boundary. I checked the section existed exactly once and contained the heading on the public page at publication time. Links can change.

- **single** takes you to a section with one indexed question. The question may appear below other text.
- **shared** takes you to a section with several indexed questions.
- **page** opens the page at the top. Search the page for the words in the question.

Use the source page when citing an answer. The CSV records where a heading appeared. It does not evaluate the evidence behind the answer.

## Two ways to open a source in version 1.1

The CSV keeps the original addresses for citations. The reader offers a second way to reach 41 headings without a section and 49 in shared sections. Each of these 90 questions occurred once in its page body in the checked snapshot. The main link adds a [text fragment](https://developer.mozilla.org/en-US/docs/Web/URI/Reference/Fragment/Text_fragments) containing the published heading to the original address. The search words you typed stay in the reader.

Opening a source launches a new tab. A compatible browser can scroll to that text and highlight it. The plain link keeps the page or section address. Use it with Find on the page if your browser ignores the request or the text has changed. Only the 90 ambiguous links get this option. Some of the other headings also appear in navigation on the same page, making an exact phrase a poor substitute for a section ID.

The package checks the encoded text, unique match in the saved page, fallback destination and link markup. These checks do not confirm scrolling in any specific browser.

## Rebuild or check the reader

Extract the ZIP for direct use. Open Find.html in a browser and select your language. A search checks whether all entered words occur in the heading or title within that language, allowing partial matches. It ignores case and common Arabic diacritics, treats Arabic and Persian letter variants alike, and matches all three digit sets. Changing languages clears the search and filter. There is no automatic translation.

For the source version, use Python 3.10 or later in this folder with the included CSV.

```sh
python3 -m unittest -v test_reader
python3 make_reader.py
```

The second command creates Find.html and refuses to replace an existing file. The build reads the CSV and reader template locally. It makes no requests to the live website. Selecting a result or the author link opens a public web page.

Prepared with AI assistance. The translations and examples have no independent review.
