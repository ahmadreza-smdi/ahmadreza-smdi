"""Compare two AI agents after remaining work. Python 3.10+, standard library.

Ahmadreza Samadi · https://a-samadi.com/tools/
All money is in whole cents. No files are written and there are no network calls.
"""
import argparse
import csv
import json
from pathlib import Path
import re
import sys


def amount(text):
    if not re.fullmatch(r'0|[1-9][0-9]{0,8}', text):
        raise ValueError('Use nonnegative whole cents, up to 999999999.')
    return int(text)


def read_pairs(path):
    """One local, pseudonymous ID per task. Both offers must be graded."""
    seen, pairs = set(), []
    with Path(path).open('r', encoding='utf-8-sig', newline='') as stream:
        reader = csv.reader(stream, strict=True)
        if next(reader, None) != ['case_id', 'priority', 'a_accepted', 'b_accepted']:
            raise ValueError('Expected case_id,priority,a_accepted,b_accepted.')
        for line, row in enumerate(reader, 2):
            if len(row) != 4:
                raise ValueError(f'Row {line} needs four fields.')
            key, priority, a, b = row
            if not re.fullmatch(r'[A-Za-z0-9][A-Za-z0-9._-]{0,63}', key) or key in seen:
                raise ValueError(f'Row {line} needs a unique simple ID.')
            if priority not in ('urgent', 'routine') or a not in ('0', '1') or b not in ('0', '1'):
                raise ValueError(f'Row {line} needs urgent or routine and two 0/1 grades.')
            seen.add(key)
            pairs.append((priority, int(a), int(b)))
    if not pairs:
        raise ValueError('At least one graded case is required.')
    return pairs


def compare(pairs, bill_a, bill_b, routine, urgent):
    """Bills cover all attempts and review. Manual completion is still unpaid."""
    if any(type(n) is not int or n < 0 for n in (bill_a, bill_b, routine, urgent)):
        raise ValueError('Specify four nonnegative costs in whole cents.')
    if not pairs:
        raise ValueError('At least one graded case is required.')
    counts = dict(cases=len(pairs), accepted_a=0, accepted_b=0, lost=0, gained=0,
                  urgent_lost=0, urgent_gained=0, urgent_open_a=0, urgent_open_b=0)
    cost = {'routine': routine, 'urgent': urgent}
    total_a, total_b = bill_a, bill_b
    for priority, a, b in pairs:
        if priority not in cost or type(a) is not int or type(b) is not int or {a, b} - {0, 1}:
            raise ValueError('Check the priority and grades.')
        counts['accepted_a'] += a
        counts['accepted_b'] += b
        counts['lost'] += a > b
        counts['gained'] += b > a
        if priority == 'urgent':
            counts['urgent_lost'] += a > b
            counts['urgent_gained'] += b > a
            counts['urgent_open_a'] += 1 - a
            counts['urgent_open_b'] += 1 - b
        total_a += cost[priority] * (1 - a)
        total_b += cost[priority] * (1 - b)
    delta = total_b - total_a
    return dict(**counts, bill_a=bill_a, bill_b=bill_b, routine=routine, urgent=urgent,
                total_a=total_a, total_b=total_b, b_minus_a=delta,
                lower_total='B' if delta < 0 else 'A' if delta > 0 else 'tie')


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('csv', help='One row per task with both grades')
    for key in ('bill-a', 'bill-b', 'routine', 'urgent'):
        parser.add_argument('--' + key, required=True, type=amount, metavar='CENTS')
    args = parser.parse_args()
    try:
        result = compare(read_pairs(args.csv), args.bill_a, args.bill_b, args.routine, args.urgent)
    except (OSError, ValueError, csv.Error) as exc:
        print(f'Could not compare the offers. {exc}', file=sys.stderr)
        return 2
    print(json.dumps(result, indent=2))
    return 0


if __name__ == '__main__':
    sys.exit(main())
