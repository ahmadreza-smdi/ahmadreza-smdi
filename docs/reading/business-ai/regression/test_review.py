"""Run with python3 -m unittest -v test_review, no network or data downloads."""
import csv
from itertools import product
import json
from pathlib import Path
import subprocess
import sys
import tempfile
import unittest

import rebuild
import review

ROOT = Path(__file__).resolve().parent
HEAD = 'id,truth,prediction\n'


class Check(unittest.TestCase):
    def setUp(self):
        temp = tempfile.TemporaryDirectory()
        self.addCleanup(temp.cleanup)
        self.old = Path(temp.name) / 'before.csv'
        self.new = Path(temp.name) / 'after.csv'
        self.old.write_text(HEAD+'A,a,a\nB,a,b\n', encoding='utf-8')
        self.new.write_text(HEAD+'B,a,a\nA,a,b\n', encoding='utf-8')

    def test_shop(self):
        r = review.compare(ROOT/'before.csv', ROOT/'after.csv', True)
        self.assertEqual((r['cases'], r['losses'], r['missed_ids']), (5, 1, ['X1']))

    def test_swapped_order_is_safe(self):
        r = review.compare(self.old, self.new, True)
        self.assertEqual(r['missed_ids'], ['A'])
        self.assertEqual(r['groups'][1]['fixes'], 1)

    def test_all_243_shop_predictions(self):
        truth, old = 'abcab', 'aaabb'
        for new in product('abc', repeat=5):
            text = ''.join(f'X{i+1},{truth[i]},{new[i]}\n' for i in range(5))
            self.new.write_text(HEAD+text, encoding='utf-8')
            r = review.compare(ROOT/'before.csv', self.new, True)
            expected = []
            for group in 'abc':
                ids = {i for i in range(5) if truth[i] == group}
                a = {i for i in ids if old[i] == group}
                b = {i for i in ids if new[i] == group}
                if len(b) >= len(a):
                    expected.extend(f'X{i+1}' for i in a-b)
            self.assertEqual(r['missed_ids'], sorted(expected))
            self.assertEqual(r['missed_if_only_lower'], len(expected))

    def test_correct_stays_correct(self):
        self.assertEqual(review.compare(self.old, self.old)['losses'], 0)

    def test_all_losses_in_one_topic(self):
        self.new.write_text(HEAD+'A,a,b\nB,a,b\n', encoding='utf-8')
        r = review.compare(self.old, self.new, True)
        self.assertEqual((r['lost_ids'], r['missed_ids']), (['A'], []))

    def test_unknown_wrong_to_wrong_stays_out(self):
        self.new.write_text(HEAD+'A,a,a\nB,a,c\n', encoding='utf-8')
        self.assertEqual(review.compare(self.old, self.new)['losses'], 0)

    def test_normal_output_excludes_ids(self):
        r = review.compare(self.old, self.new)
        self.assertNotIn('lost_ids', r)
        self.assertNotIn('missed_ids', r)

    def test_invalid_inputs(self):
        for bad in ['', HEAD, 'truth,id,prediction\na,A,a\n', HEAD+'A,a,a\n',
                    HEAD+'A,a,a\nB,a,b\nC,b,b\n', HEAD+'A,a,a\nA,a,b\n',
                    HEAD+'A,b,a\nB,a,b\n', HEAD+'A,a,\nB,a,b\n',
                    HEAD+'A,a,a \nB,a,b\n', HEAD+'A,a\nB,a,b\n',
                    HEAD+'A,a,a\nB,a,b,x\n', HEAD+'A,a,"b\nB,a,b\n',
                    HEAD+'A,a,a\nB,a,b\u200b\n', HEAD+'A,a,a\nB,a,b\x00\n',
                    HEAD+' A,a,a\nB,a,b\n', HEAD+'A,a,a\nB,a,"a\nb"\n']:
            with self.subTest(bad=bad):
                self.new.write_text(bad, encoding='utf-8')
                with self.assertRaises((csv.Error, ValueError)):
                    review.compare(self.old, self.new)

    def test_localized_labels(self):
        data = HEAD+'001,سفارش‌ها,سفارش‌ها\n1,"طلب, آخر",مرجع\n'
        self.old.write_text(data, encoding='utf-8-sig')
        self.assertEqual(review.compare(self.old, self.old)['cases'], 2)

    def test_empty_groups(self):
        r = review.compare(self.old, self.new)
        self.assertEqual([x['cases'] for x in r['groups']], [0, 2, 0])

    def test_json_script(self):
        t = subprocess.check_output([sys.executable, ROOT/'review.py', '--show-ids', '--json'])
        self.assertEqual(json.loads(t)['missed_ids'], ['X1'])

    def test_cli_partial_input_fails_without_result(self):
        p = subprocess.run([sys.executable, ROOT/'review.py', self.old], capture_output=True)
        self.assertEqual((p.returncode, p.stdout), (2, b''))

    def test_modified_snapshot(self):
        with self.assertRaises(ValueError):
            rebuild.calculate(b'topic,losses\nA,1\n')

    def test_all_groups_and_examples(self):
        with (ROOT/'coverage.csv').open(encoding='utf-8', newline='') as f:
            data = list(csv.DictReader(f))
        with (ROOT/'missed.csv').open(encoding='utf-8', newline='') as f:
            missed = list(csv.DictReader(f))
        for kind, n in [('all', 3080), ('unique_wording', 3072)]:
            triples = [r for r in data if r['sample'] == kind]
            part = [r for r in missed if r['sample'] == kind]
            self.assertEqual([int(v['losses']) for v in triples], [79, 7, 24])
            self.assertEqual(sum(int(v['cases']) for v in triples), n)
            self.assertEqual(len(set(v['topic'] for v in part)), 20)
            self.assertEqual(sum(int(v['losses']) for v in part), 31)
            row, = [v for v in part if v['topic']=='lost_or_stolen_card']
            self.assertEqual([int(row[k]) for k in ('old_correct','new_correct','losses','fixes')],
                             [19,22,4,7])


if __name__ == '__main__':
    unittest.main()
