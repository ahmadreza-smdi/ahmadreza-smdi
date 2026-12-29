"""Reproduce the two examples and test the counting rule."""
import csv
import json
from itertools import product
from pathlib import Path
import subprocess
import sys
import tempfile
import unittest

from switch_cost import amount, compare, read_pairs

HOME = Path(__file__).resolve().parent
HEADER = 'case_id,priority,a_accepted,b_accepted\n'
COST = (2280, 1800, 100, 300)


class SwitchCostTests(unittest.TestCase):
    def test_examples(self):
        for i, urgent, total, lower in [(1, 5, 5300, 'B'), (2, 6, 5500, 'A')]:
            pairs = read_pairs(HOME / f'pilot-{i}.csv')
            r = compare(pairs, *COST)
            self.assertEqual((r['cases'], r['accepted_a'], r['accepted_b']), (100, 76, 75))
            self.assertEqual((r['lost'], r['gained']), (3, 2))
            self.assertEqual((r['urgent_open_a'], r['urgent_open_b']), (4, urgent))
            self.assertEqual((r['total_a'], r['total_b'], r['lower_total']), (5480, total, lower))

    def test_changed_ids(self):
        def read(i):
            with (HOME / f'pilot-{i}.csv').open(encoding='utf-8') as f:
                return {r['case_id']: r for r in csv.DictReader(f)}
        a, b = read(1), read(2)
        self.assertEqual(a.keys(), b.keys())
        self.assertEqual({k for k in a if a[k] != b[k]}, {'U15', 'R59'})
        for k in a:
            self.assertEqual((a[k]['priority'], a[k]['a_accepted']), (b[k]['priority'], b[k]['a_accepted']))

    def test_all_twelve_scenarios(self):
        with (HOME / 'scenarios.csv').open(encoding='utf-8') as f:
            values = list(csv.DictReader(f))
        self.assertEqual(len(values), 12)
        for (u, v), record in zip(product(range(4), range(3)), values):
            pairs = []
            for group, n, accepted, lost, gained in [
                    ('urgent', 20, 16, u, v), ('routine', 80, 60, 3-u, 2-v)]:
                pairs += [(group, 1, 0)] * lost + [(group, 0, 1)] * gained
                pairs += [(group, 1, 1)] * (accepted-lost)
                pairs += [(group, 0, 0)] * (n-accepted-gained)
            result = compare(pairs, *COST)
            result['routine_open_b'] = 100 - result['accepted_b'] - result['urgent_open_b']
            for key, raw in record.items():
                self.assertEqual(result[key], int(raw))

    def test_exact_tie_at_290(self):
        p = read_pairs(HOME / 'pilot-2.csv')
        for cents, winner in [(289, 'B'), (290, 'tie'), (291, 'A')]:
            self.assertEqual(compare(p, 2280, 1800, 100, cents)['lower_total'], winner)

    def test_small_paired_ledgers(self):
        states = list(product(('urgent', 'routine'), (0, 1), (0, 1)))
        for p in product(states, repeat=4):
            r = compare(p, *COST)
            delta = -480 + sum((a-b)*(300 if t == 'urgent' else 100) for t, a, b in p)
            self.assertEqual(r['b_minus_a'], delta)
            self.assertEqual(r['lost']-r['gained'], r['accepted_a']-r['accepted_b'])
            self.assertEqual(r['urgent_lost']-r['urgent_gained'], r['urgent_open_b']-r['urgent_open_a'])

    def test_empty_and_malformed(self):
        for text in ['', HEADER, HEADER + 'U1,urgent,1,1\nU1,routine,1,0',
                     HEADER + 'U1,urgent,0', HEADER + 'U2,,1,0', HEADER + 'U1,urgent,1,',
                     HEADER + '=A,routine,0,1', HEADER + '_,urgent,0,1',
                     HEADER + 'U1,urgent,01,1', HEADER + 'U1,urgent,0,1,9']:
            with self.subTest(text=text), tempfile.TemporaryDirectory() as td:
                path = Path(td) / 'data.csv'
                path.write_text(text, encoding='utf-8')
                with self.assertRaises(ValueError):
                    read_pairs(path)

    def test_zero_and_invalid_costs(self):
        self.assertEqual(amount('0'), 0)
        self.assertEqual(compare([('urgent', 0, 0)], 0, 0, 0, 0)['lower_total'], 'tie')
        for bad in ['1.2', '1e2', '1000000000', '-3', '0020', '']:
            with self.assertRaises(ValueError):
                amount(bad)
        for bad in [-1, None, False, 2.3]:
            with self.assertRaises(ValueError):
                compare([('routine', 1, 1)], 1, 2, bad, 0)
        with self.assertRaises(ValueError):
            compare([], *COST)

    def test_command_line(self):
        args = [sys.executable, '-B', 'switch_cost.py', 'pilot-2.csv',
                '--bill-a', '2280', '--bill-b', '1800', '--routine', '100', '--urgent', '300']
        r = subprocess.run(args, cwd=HOME, capture_output=True, check=True)
        self.assertEqual(json.loads(r.stdout)['b_minus_a'], 20)
        bad = subprocess.run(args[:-1] + ['-100'], cwd=HOME, capture_output=True)
        self.assertNotEqual(bad.returncode, 0)
        self.assertFalse(bad.stdout)


if __name__ == '__main__':
    unittest.main()
