import csv
import json
import re
import tempfile
import unittest
from pathlib import Path

from research_validation.annotation import agreement_matrix, calculate
from research_validation.data import ROOT,load


class AnnotationTests(unittest.TestCase):
    def test_known_agreement_examples(self):
        # Synthetic unit-test matrices only; never used as research annotations.
        perfect=agreement_matrix([['promotional']*3,['preventive']*3])
        self.assertEqual(perfect['fleiss_kappa'],1)
        partial=agreement_matrix([['promotional','promotional','preventive'],['preventive','preventive','promotional']])
        self.assertAlmostEqual(partial['fleiss_kappa'],-1/3)
        self.assertIsNone(agreement_matrix([['promotional']*3])['fleiss_kappa'])
        with self.assertRaises(ValueError):agreement_matrix([['promotional','preventive']])

    def test_packets_do_not_expose_original_ids_or_answers(self):
        root=ROOT/'research_audit/annotations/round1'
        expected=set(json.loads((root/'manifest.json').read_text())['neutral_ids'])
        orders=[]
        for r in ['rater_1','rater_2','rater_3']:
            html=(root/r/'index.html').read_text(encoding='utf-8')
            for original in load()['ids']:self.assertNotIn(original,html)
            for forbidden in ['main_label','search_target','p_promotional','ai_ann2','key.csv','original_text']:
                self.assertNotIn(forbidden,html)
            ids=json.loads(re.search(r'const IDS=(\[.*?\]), RATER=',html).group(1))
            self.assertEqual(set(ids),expected);self.assertEqual(len(ids),112);orders.append(ids)
            with (root/r/'responses_template.csv').open(newline='') as f:
                self.assertTrue(all(not x['label'] for x in csv.DictReader(f)))
        self.assertNotEqual(orders[0],orders[1]);self.assertNotEqual(orders[1],orders[2])

    def test_blank_templates_cannot_generate_agreement(self):
        root=ROOT/'research_audit/annotations/round1'
        files=[root/r/'responses_template.csv' for r in ['rater_1','rater_2','rater_3']]
        with tempfile.TemporaryDirectory() as t:
            out=Path(t)/'result'
            with self.assertRaisesRegex(ValueError,'agreement pending'):calculate(root,files,out)
            self.assertFalse(out.exists())


if __name__=='__main__':unittest.main()
