"""Rebuild the local question finder from the public CSV. Python 3.10+."""
import csv
import json
from pathlib import Path
import re
from collections import Counter

HERE = Path(__file__).resolve().parent
LANGUAGES = {"en": "", "fa": "fa/", "ar": "ar/"}


def read(folder=HERE):
    with (folder / "questions.csv").open("r", encoding="utf-8-sig", newline="") as src:
        items = list(csv.DictReader(src))
    if not items:
        raise ValueError("The question list is empty")
    counts = Counter(item["url"] for item in items)
    seen = set()
    for i, item in enumerate(items, start=2):
        lang = item["language"]
        if lang not in LANGUAGES:
            raise ValueError(f"Unknown language on row {i}")
        pattern = r"https://a-samadi\.com/" + LANGUAGES[lang] + r"(?:tools|studies)/[a-z0-9-]+/(?:#[a-z0-9-]+)?"
        url = item["url"]
        if not re.fullmatch(pattern, url):
            raise ValueError(f"Unexpected URL on row {i}")
        expected = "page" if "#" not in url else ("shared" if counts[url] > 1 else "single")
        if item["scope"] != expected:
            raise ValueError(f"Unexpected destination type on row {i}")
        for key in ("title", "question"):
            text = item[key]
            if not text.strip() or text.lstrip()[0] in "=+-@" or any(ord(c) < 32 for c in text):
                raise ValueError(f"Empty or invalid text on row {i}")
        identity = (url, item["question"])
        if identity in seen:
            raise ValueError(f"Duplicate on row {i}")
        seen.add(identity)
    return items


def render(folder=HERE):
    data = json.dumps(read(folder), ensure_ascii=False, separators=(",", ":"))
    data = data.replace("<", r"\u003c").replace(">", r"\u003e").replace("&", r"\u0026")
    source = (folder / "reader.in").read_text(encoding="utf-8")
    if source.count("DATA_HERE") != 1:
        raise ValueError("Missing or repeated data placeholder")
    return source.replace("DATA_HERE", data)


if __name__ == "__main__":
    result = render()
    with (HERE / "Find.html").open("x", encoding="utf-8", newline="\n") as out:
        out.write(result)
    print("Created Find.html")
