from collections import Counter
import csv
import json
from pathlib import Path
import tempfile
import unittest

from make_reader import read, render


class FinderTests(unittest.TestCase):
    def setUp(self):
        self.items = read()

    def test_counts(self):
        self.assertEqual(len(self.items), 518)
        self.assertEqual(len({x["question"] for x in self.items}), 511)
        self.assertEqual(len({x["url"].split("#")[0] for x in self.items}), 109)
        self.assertEqual(Counter(x["language"] for x in self.items), {"en": 174, "fa": 180, "ar": 164})

    def test_scope(self):
        self.assertEqual(Counter(r["scope"] for r in self.items), {"single": 428, "shared": 49, "page": 41})
        for row in self.items:
            self.assertEqual("#" in row["url"], row["scope"] != "page")

    def test_first_three(self):
        for lang in ("en", "fa", "ar"):
            group = [r for r in self.items if r["language"] == lang]
            self.assertEqual([r["url"].split("#")[-1] for r in group[:3]], ["score-changes", "example", "pairing"])

    def test_highlight_scope(self):
        chosen = [r for r in self.items if r["scope"] != "single"]
        self.assertEqual(len(chosen), 90)
        self.assertEqual(len({(r["url"].split("#")[0], r["question"]) for r in chosen}), 90)
        self.assertEqual(sum("#" in r["url"] for r in chosen), 49)
        self.assertTrue(all(":~:" not in r["url"] for r in self.items))

    def test_round_trip(self):
        raw = render().split('id="data">', 1)[1].split("</script>", 1)[0]
        self.assertEqual(json.loads(raw), self.items)

    def test_invalid_records(self):
        item = self.items[0]
        for field, value in (("language", "it"), ("title", ""), ("question", "=1+1"),
                             ("url", "https://example.org/studies/test/"), ("url", item["url"].replace("/studies/", "/ar/studies/")),
                             ("scope", "page")):
            with self.subTest(field=field, value=value), tempfile.TemporaryDirectory() as tmp:
                folder = Path(tmp)
                with (folder / "questions.csv").open("w", encoding="utf-8", newline="") as stream:
                    writer = csv.DictWriter(stream, fieldnames=item)
                    writer.writeheader()
                    writer.writerow({**item, field: value})
                with self.assertRaises(ValueError):
                    read(folder)


if __name__ == "__main__":
    unittest.main()
