"""Run with python3 -m unittest -v in the extracted directory."""
from copy import deepcopy
import csv
from itertools import combinations
from pathlib import Path
import tempfile
import unittest

import tables as app


class TableTest(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.resources = app.load()
        cls.results, cls.steps = app.booking_inputs(cls.resources)

    def test_reference_for_every_table(self):
        for item in self.resources:
            for lang in ('en', 'fa', 'ar'):
                text = app.citation(item, lang)
                self.assertIn(item['path'], text.splitlines())
                self.assertTrue(text.endswith(item['hash']))
                prefix = 'https://a-samadi.com/' + ('' if lang == 'en' else lang + '/') + 'studies/'
                selected = [s for s in item['sources'] if s['path'].startswith(prefix)]
                for source in selected or app.references(item, lang):
                    self.assertIn(source, item['sources'])
                    self.assertIn(source['path'], text.splitlines())
                    self.assertIn('Ahmadreza Samadi · ' + source['title'], text.splitlines())

    def test_two_simulations_have_different_units(self):
        lookup, = app.find(self.resources, 'seconds_saved_vs_direct')
        bill, = app.find(self.resources, 'review-minutes.csv')
        self.assertEqual((lookup['recordCount'], bill['recordCount']), (44, 44))
        self.assertIn('saved_usd', [f['name'] for f in bill['schema']['fields']])
        for lang in ('fa', 'ar', 'en'):
            self.assertNotEqual(lookup['rowMeaning'][lang], bill['rowMeaning'][lang])
            self.assertNotEqual(app.citation(lookup, lang), app.citation(bill, lang))

    def test_localized_source_fallback(self):
        item, = app.find(self.resources, 'answers-fa.csv')
        self.assertIn('/fa/studies/', app.citation(item, 'ar'))
        self.assertEqual(len(app.references(item, 'en')), 1)
        with self.assertRaises(ValueError):
            app.references(dict(sources=[]), 'en')



    def test_inventory(self):
        for key in ('name', 'hash', 'path'):
            self.assertEqual(len({t[key] for t in self.resources}), 42)
        self.assertEqual(len(self.resources), 42)
        self.assertEqual(len({s['path'] for t in self.resources for s in t['sources']}), 50)
        for t in self.resources:
            self.assertEqual(set(t['rowMeaning']), {'en', 'fa', 'ar'})
            self.assertTrue(t['path'].startswith('https://a-samadi.com/studies/'))
            self.assertGreater(t['recordCount'], 0)
            self.assertRegex(t['hash'], r'^sha256:[0-9a-f]{64}$')

    def test_search(self):
        for resource in self.resources:
            for q in (resource['name'], *resource['rowMeaning'].values()):
                self.assertIn(resource, app.find(self.resources, q))
        self.assertEqual(len(list(app.find(self.resources, 'figures.csv'))), 3)
        self.assertEqual([x['name'] for x in app.find(self.resources, 'UNSUPPORTED_YES')],
                         ['ai-booking-confirmations-outcomes'])
        self.assertFalse(list(app.find(self.resources, 'nonexistent_field___')))

    def test_identify_by_bytes(self):
        with tempfile.TemporaryDirectory() as td:
            p = Path(td) / 'changed-name'
            raw = (app.HERE / 'steps.csv').read_bytes()
            p.write_bytes(raw)
            self.assertEqual(app.identify(self.resources, p)[0]['recordCount'], 2240)
            p.write_bytes(raw.replace(b',yes,', b',no,', 1))
            self.assertFalse(app.identify(self.resources, p))

    def test_all_orders(self):
        orders = {''.join('A' if pos in selected else 'B' for pos in range(8))
                  for selected in combinations(range(8), 4)}
        self.assertEqual(set(app.group_runs(self.results, self.steps)),
                         {(order, rule) for order in orders for rule in app.RULES})

    def test_same_replies_different_bookings(self):
        facts = app.group_runs(self.results, self.steps)
        self.assertEqual(facts['ABABABAB', 'again'], (set('AB'), False, set('AB'), False))
        self.assertEqual(facts['ABABABAB', 'unique'], (set('AB'), False, {'A'}, True))
        for rule in ('again', 'unique'):
            block = [v for k, v in facts.items() if k[1] == rule]
            self.assertEqual(sum(v[1] for v in block), 34)
            self.assertEqual(sum(len(v[0]) for v in block), 106)

    def test_rebuild_all_permutations(self):
        generated = list(app.relabel(self.results, self.steps))
        self.assertEqual(len(set(tuple(row[:4]) for row in generated)), 24)
        self.assertEqual([r[6:] for r in generated if r[7:9] == [0, 0]],
                         [[0, 0, 0, 0, 0], [140, 0, 0, 72, 72]])
        with (app.HERE / 'permutations.csv').open(encoding='utf-8', newline='') as f:
            self.assertEqual(list(csv.reader(f)), [app.COLUMNS] + [list(map(str, r)) for r in generated])

    def test_row_order_is_irrelevant(self):
        self.assertEqual(list(app.relabel(self.results, self.steps)),
                         list(app.relabel(self.results[::-1], self.steps[::-1])))

    def test_missing_or_duplicate_keys(self):
        for outcomes, events in [(self.results[:-1], self.steps), (self.results * 2, self.steps),
                                 (self.results, self.steps[1:]), (self.results, self.steps * 2)]:
            with self.assertRaises(ValueError):
                app.group_runs(outcomes, events)

    def test_inconsistent_records(self):
        for key, new in [('correct', '0'), ('confirmed', 'AB'), ('saved', 'AB'),
                         ('initial', 'taken'), ('unsupported_yes', '1')]:
            copy = deepcopy(self.results)
            copy[0][key] = new
            with self.assertRaises(ValueError):
                app.group_runs(copy, self.steps)


if __name__ == '__main__':
    unittest.main()
