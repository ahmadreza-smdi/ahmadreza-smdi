"""Reproduce the two property review selections offline. Python 3.10+.

Ahmadreza Samadi, 30 December 2026. Data adapted from I-Cheng Yeh,
Real Estate Valuation (UCI, 2018), doi:10.24432/C5J30W. See SOURCES.md.
Print CSV to standard output. No downloads or file changes.
"""
from collections import defaultdict
import csv
import hashlib
import io
from pathlib import Path
import sys


HERE = Path(__file__).resolve().parent
DIGEST = "a4a928957b858391b29192c9931d5215099a3d9edaf857ff05f09ce78bbc39ec"


def read_rows(raw):
    if hashlib.sha256(raw).hexdigest() != DIGEST:
        raise ValueError("This reproduction uses the published 157-row input. Check the file.")
    return list(csv.DictReader(io.StringIO(raw.decode("utf-8"), newline=""), strict=True))


def select(rows, higher_id=False):
    """Use one tie direction throughout each run and the same slots in each period."""
    periods = defaultdict(list)
    seen = set()
    for r in rows:
        key = int(r["id"])
        unit = int(r["unit_price_x100"])
        if unit <= 0 or key in seen:
            raise ValueError("Check sale IDs and recorded unit prices")
        seen.add(key)
        large = int(5 * abs(int(r["estimate_x100"]) - unit) >= unit)
        if large != int(r["large_error"]):
            raise ValueError("Check error labels against recorded prices")
        periods[r["period"]].append((key, int(r["distance_mm"]), int(r["price_range_x100"]), large))

    result = []
    for period, group in sorted(periods.items()):
        initial = len(group) // 5
        extra = 3 * len(group) // 10 - initial
        def ranked(field):
            return sorted(group, key=lambda x: (-x[field], -x[0] if higher_id else x[0]))
        by_range = ranked(2)
        for label, field in [("distance", 1), ("price_range", 2)]:
            held = {r[0] for r in ranked(field)[:initial]}
            picks = [r for r in by_range if r[0] not in held][:extra]
            for rank, (key, _, _, large) in enumerate(picks, start=1):
                result.append(dict(tie_id="high" if higher_id else "low",
                                   first_rule=label, next_rule="price_range",
                                   period=period, position_in_added=rank,
                                   sale_id=key, large_error=large))
    return result


def compare(rows):
    for high in (False, True):
        group = select(rows, high)
        ids = {}
        for rule, expected in [("distance", 5), ("price_range", 6)]:
            part = [r for r in group if r["first_rule"] == rule]
            ids[rule] = {r["sale_id"] for r in part}
            if len(ids[rule]) != 16 or sum(r["large_error"] for r in part) != expected:
                raise ValueError("Review selection size and error count")
        if ids["distance"] & ids["price_range"]:
            raise ValueError("Review overlap between the two additional lists")
        yield from group


def render():
    rows = read_rows((HERE / "review-capacity.csv").read_bytes())
    records = list(compare(rows))
    stream = io.StringIO()
    writer = csv.DictWriter(stream, fieldnames=list(records[0]), lineterminator="\n")
    writer.writeheader()
    writer.writerows(records)
    return stream.getvalue()


if __name__ == "__main__":
    sys.stdout.buffer.write(render().encode("utf-8"))
