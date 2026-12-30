"""Verify the frozen public topic table and reconstruct the two result files offline."""
import argparse
import csv
import hashlib
from io import StringIO
from pathlib import Path
from review import direction, group_topics

HERE = Path(__file__).resolve().parent
DIGEST = 'a8b0df50895cdeda507e9d001f775b94fa84a68d17a7e12d70bec20df327419e'


def table(rows):
    out = StringIO()
    w = csv.DictWriter(out, fieldnames=list(rows[0]), lineterminator='\n')
    w.writeheader()
    w.writerows(rows)
    return out.getvalue().encode()


def calculate(raw):
    if hashlib.sha256(raw).hexdigest() != DIGEST:
        raise ValueError('Expected the original byte-for-byte topics.csv from the linked revision')
    data = list(csv.DictReader(StringIO(raw.decode('utf-8'))))
    report, hidden = [], []
    for sample in ['all', 'unique_wording']:
        topics = []
        for r in data:
            if r['sample'] != sample:
                continue
            t = {k: int(r[k]) for k in ('cases', 'old_correct', 'new_correct', 'losses', 'fixes')}
            if t['new_correct'] - t['old_correct'] != t['fixes'] - t['losses']:
                raise ValueError('Counts do not reconcile')
            topics.append(t)
            kind = direction(t['old_correct'], t['new_correct'])
            if kind != 'lower' and t['losses']:
                hidden.append(dict(sample=sample, topic=r['topic'], direction=kind, **t))
        if len(topics) != 77:
            raise ValueError('Missing reference topics')
        report.extend(dict(sample=sample, **row) for row in group_topics(topics))
    return {'coverage.csv': table(report), 'missed.csv': table(hidden)}


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('topics', type=Path, help='Original topics.csv from the linked study')
    parser.add_argument('--out', type=Path, help='Create a new directory instead of comparing files')
    args = parser.parse_args()
    files = calculate(args.topics.read_bytes())
    if args.out:
        args.out.mkdir(exist_ok=False)
        for name, content in files.items():
            (args.out / name).write_bytes(content)
        print('Created', args.out)
    else:
        for name, content in files.items():
            if content != (HERE / name).read_bytes():
                raise SystemExit('Mismatch in ' + name)
        print('Verified both tables and the original source digest.')


if __name__ == '__main__':
    main()
