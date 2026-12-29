"""Find and verify research tables. Run the booking example without network access."""
import argparse
from collections import defaultdict
import csv
from hashlib import sha256
from itertools import permutations
import json
from pathlib import Path
import sys

HERE = Path(__file__).resolve().parent
RULES = ('first', 'again', 'unique', 'receipt')
COLUMNS = ['first', 'again', 'unique', 'receipt', 'runs', 'step_rows', 'different_rules',
           'different_confirmations', 'different_passes', 'different_saved', 'different_unsupported']


def load():
    data = json.loads((HERE / 'datapackage.json').read_text(encoding='utf-8'))
    return data['resources']


def find(resources, text):
    needle = text.casefold()
    for item in resources:
        terms = [item['name'], item['path'].rsplit('/', 1)[-1], *item['rowMeaning'].values()]
        terms.extend(field['name'] for field in item['schema']['fields'])
        terms.extend(src['title'] for src in item['sources'])
        if any(needle in v.casefold() for v in terms):
            yield item


def identify(resources, filename):
    # Identity here means matching bytes in this specific snapshot.
    h = sha256()
    with filename.open('rb') as src:
        for chunk in iter(lambda: src.read(65536), b''):
            h.update(chunk)
    digest = 'sha256:' + h.hexdigest()
    return [t for t in resources if t['hash'] == digest]


def booking_inputs(resources):
    parts = []
    for stem in ('outcomes', 'steps'):
        file = HERE / (stem + '.csv')
        matches = identify(resources, file)
        if len(matches) != 1 or matches[0]['name'] != 'ai-booking-confirmations-' + stem:
            raise ValueError('The booking example needs the exact published ' + file.name)
        with file.open(encoding='utf-8', newline='') as stream:
            parts.append(list(csv.DictReader(stream, strict=True)))
    return parts


def group_runs(outcomes, steps):
    """Match events by the complete run key. Require the initial empty calendar."""
    results = {}
    events = defaultdict(dict)
    for row in outcomes:
        k = row['order'], row['rule']
        if k in results or row['initial'] or row['rule'] not in RULES:
            raise ValueError('Duplicate run or unexpected booking condition')
        results[k] = row
    for event in steps:
        key = event['order'], event['rule']
        pos = int(event['position'])
        if key not in results or pos in events[key]:
            raise ValueError('Unmatched or duplicate event')
        events[key][pos] = event
    orders = {k[0] for k in results}
    if set(results) != {(o, r) for o in orders for r in RULES} or not orders:
        raise ValueError('Each order must have all four rules')
    summaries = {}
    for pair, row in results.items():
        run = events[pair]
        if set(run) != set(range(1, 9)):
            raise ValueError('Each run needs positions 1 through 8')
        ordered = [run[i] for i in range(1, 9)]
        if ''.join(e['viewer'] for e in ordered) != pair[0]:
            raise ValueError('Check the viewer order')
        saved, replied, confirmed = set(), set(), set()
        for event in ordered:
            person = event['viewer']
            if event['step'] == 'save' and event['result'] == 'saved':
                saved.add(person)
            if set(event['saved_after']) != saved:
                raise ValueError('A saved state conflicts with the event history')
            if event['step'] == 'reply':
                if person in replied or event['result'] not in ('yes', 'no'):
                    raise ValueError('Invalid reply')
                replied.add(person)
                if event['result'] == 'yes':
                    confirmed.add(person)
        facts = (confirmed, len(saved) == 1 and confirmed == saved, saved, bool(confirmed - saved))
        expected = (set(row['confirmed']), bool(int(row['correct'])), set(row['saved']),
                    bool(int(row['unsupported_yes'])))
        if replied != {'A', 'B'} or facts != expected:
            raise ValueError('Rebuilt booking disagrees with the outcome')
        summaries[pair] = facts
    return summaries


def relabel(outcomes, steps):
    """For each intended rule, look up the event history under the displayed source rule."""
    facts = group_runs(outcomes, steps)
    for perm in permutations(RULES):
        source = dict(zip(RULES, perm))
        mismatches = [0] * 4
        wrong = 0
        for (order, rule), expected in facts.items():
            wrong += rule != source[rule]
            observed = facts[order, source[rule]]
            for i, (left, right) in enumerate(zip(expected, observed)):
                mismatches[i] += left != right
        yield [*perm, len(facts), len(steps), wrong, *mismatches]


def references(item, language):
    """Use one real study edition per source, falling back only when necessary."""
    for choice in dict.fromkeys((language, 'en', 'fa', 'ar')):
        path = '' if choice == 'en' else choice + '/'
        selected = [s for s in item['sources']
                    if s['path'].startswith('https://a-samadi.com/' + path + 'studies/')]
        if selected:
            return selected
    raise ValueError('Missing source edition')


def citation(item, language):
    """A reference to the study and table. Consult the study for upstream data credits."""
    lines = []
    for source in references(item, language):
        lines.extend(['Ahmadreza Samadi · ' + source['title'], source['path']])
    lines.extend([item['path'], item['hash']])
    return '\n'.join(lines)





def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--lang', choices=['en', 'fa', 'ar'], default='en', help='Row description language')
    mode = parser.add_mutually_exclusive_group(required=True)
    mode.add_argument('--find', metavar='TEXT', help='Search column names, titles and row descriptions')
    mode.add_argument('--identify', type=Path, metavar='FILE', help='Match file contents, even if renamed')
    mode.add_argument('--booking', action='store_true', help='Write all 24 booking rule assignments as CSV')
    mode.add_argument('--cite', metavar='ID', help='Print the source for one exact table ID')
    args = parser.parse_args()
    resources = load()
    if args.cite is not None:
        matches = [t for t in resources if t['name'] == args.cite]
        if len(matches) != 1:
            print('Use one exact table ID from --find.', file=sys.stderr)
            return 1
        print(citation(matches[0], args.lang))
        return 0
    if args.booking:
        writer = csv.writer(sys.stdout, lineterminator='\n')
        writer.writerow(COLUMNS)
        writer.writerows(relabel(*booking_inputs(resources)))
        return 0
    hits = (identify(resources, args.identify) if args.identify is not None
            else list(find(resources, args.find)))
    if not hits:
        print('No match in this edition.', file=sys.stderr)
        return 1
    for t in hits:
        print(t['name'], t['recordCount'], t['rowMeaning'][args.lang], sep=' | ')
        print(t['path'])
        print(', '.join(field['name'] for field in t['schema']['fields']))
        for source in references(t, args.lang):
            print(source['path'])
    return 0


if __name__ == '__main__':
    try:
        sys.exit(main())
    except (OSError, ValueError, KeyError, csv.Error) as exc:
        sys.exit(str(exc))
