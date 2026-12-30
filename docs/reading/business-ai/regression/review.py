"""Find previously correct cases hidden by flat or rising topic scores. Python 3.10+."""
import argparse
import csv
import json
from pathlib import Path
import re

import unicodedata

GROUPS = ('lower', 'same', 'higher')
HERE = Path(__file__).resolve().parent


def read(path):
    data = {}
    with Path(path).open(encoding='utf-8-sig', newline='') as stream:
        reader = csv.reader(stream, strict=True)
        if next(reader, []) != ['id', 'truth', 'prediction']:
            raise ValueError('Expected the header id,truth,prediction')
        for row in reader:
            if len(row) != 3 or not re.fullmatch(r'[A-Za-z0-9._-]{1,100}', row[0]):
                raise ValueError(f'Check column count and case ID at line {reader.line_num}')
            case, truth, pred = row
            if case in data:
                raise ValueError(f'Duplicate case ID at line {reader.line_num}')
            for label in (truth, pred):
                if (not label or label.strip() != label or len(label) > 160
                        or any(unicodedata.category(c) in ('Cc', 'Cs', 'Co', 'Cn')
                               or (unicodedata.category(c) == 'Cf' and c != '\u200c')
                               for c in label)):
                    raise ValueError(f'Invalid topic label at line {reader.line_num}')
            data[case] = truth, pred
    if not data:
        raise ValueError('No cases to compare')
    return data


def direction(a, b):
    return 'higher' if b > a else 'lower' if b < a else 'same'


def group_topics(rows):
    counts = ('cases', 'old_correct', 'new_correct', 'losses', 'fixes')
    out = []
    for group in GROUPS:
        part = [r for r in rows if direction(r['old_correct'], r['new_correct']) == group]
        out.append(dict(direction=group, topics=len(part),
                        topics_with_losses=sum(r['losses'] > 0 for r in part),
                        **{k: sum(row[k] for row in part) for k in counts}))
    return out


def compare(before, after, show_ids=False):
    old, new = read(before), read(after)
    if old.keys() != new.keys():
        raise ValueError('Case IDs differ. Resolve missing or extra cases first.')
    by_topic = {}
    lost = []
    for case in sorted(old):
        truth, a = old[case]
        check, b = new[case]
        if check != truth:
            raise ValueError('Reference labels changed. Use one answer key.')
        bucket = by_topic.setdefault(truth, dict(topic=truth, cases=0, old_correct=0,
                                                 new_correct=0, losses=0, fixes=0))
        bucket['cases'] += 1
        bucket['old_correct'] += a == truth
        bucket['new_correct'] += b == truth
        bucket['losses'] += a == truth != b
        bucket['fixes'] += a != truth == b
        if a == truth != b:
            lost.append(case)
    topics = [by_topic[k] for k in sorted(by_topic)]
    groups = group_topics(topics)
    hidden = [key for key in lost
              if by_topic[old[key][0]]['new_correct'] >= by_topic[old[key][0]]['old_correct']]
    report = dict(cases=len(old), losses=len(lost), missed_if_only_lower=len(hidden),
                  groups=groups, topics=topics)
    if show_ids:
        report.update(lost_ids=lost, missed_ids=hidden)
    return report


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('files', nargs='*', type=Path, help='Before and after CSVs in this order')
    parser.add_argument('--show-ids', action='store_true', help='Include local loss IDs in output')
    parser.add_argument('--json', action='store_true', help='Include one row per reference topic')
    args = parser.parse_args()
    if len(args.files) not in (0, 2):
        parser.error('Supply two files, or none to use the fictional example.')
    files = args.files or [HERE / 'before.csv', HERE / 'after.csv']
    try:
        result = compare(*files, show_ids=args.show_ids)
    except (OSError, ValueError, csv.Error) as err:
        parser.exit(2, f'Comparison stopped. {err}\n')
    if args.json:
        print(json.dumps(result, indent=2))
        return
    print('Your files' if args.files else 'Fictional example')
    print(f"Matched cases {result['cases']}. Previously correct answers lost {result['losses']}.")
    print(f"Reviewing only topics with lower scores misses {result['missed_if_only_lower']}.")
    for row in result['groups']:
        print(f"{row['direction']:>6} | topics {row['topics']} | "
              f"{row['old_correct']} to {row['new_correct']} correct | "
              f"losses {row['losses']} | fixes {row['fixes']}")
    if args.show_ids:
        print('All loss IDs', json.dumps(result['lost_ids']))
        print('Missed IDs', json.dumps(result['missed_ids']))


if __name__ == '__main__':
    main()
