import copy
import json
import sys
import unittest

import numpy as np

from research_validation.data import ROOT, load, verify_original_artifacts
from research_validation.evaluate import historical_folds, score, validate_folds
from research_validation.groups import connected_groups, corrected_splits


class HistoricalTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.data = load()

    def test_original_inputs_exact(self):
        sys.path.insert(0, str(ROOT/'baselines'))
        import image_fusion_baseline as original
        d=self.data
        self.assertEqual(d['ids'],[a['ad_id'] for a in original.ads])
        self.assertEqual(d['texts']['tfidf'],original.text)
        np.testing.assert_array_equal(d['image'],original.X_img)
        np.testing.assert_array_equal(d['y'],original.y)
        self.assertEqual(d['groups'],list(original.g))

    def test_protected_artifacts_unchanged(self):
        self.assertGreater(verify_original_artifacts(),20)

    def test_historical_folds_and_majority(self):
        d=self.data;manifest=historical_folds(d);validate_folds(manifest,d)
        scores=[]
        for f in manifest['folds']:
            y=d['y'];tr=f['train_indices'];te=f['test_indices']
            pred=np.full(len(te),np.bincount(y[tr],minlength=2).argmax())
            scores.append(score(y[te],pred)['macro_f1'])
        saved=json.loads((ROOT/'baselines/results_text.json').read_text())['majority']['cv']['macro_f1_mean']
        self.assertAlmostEqual(float(np.mean(scores)),saved,places=12)

    def test_changed_inputs_and_overlap_rejected(self):
        d=self.data;manifest=historical_folds(d)
        wrong=copy.deepcopy(manifest);wrong['input_sha256']={}
        with self.assertRaisesRegex(AssertionError,'Inputs changed'):validate_folds(wrong,d)
        wrong=copy.deepcopy(manifest);wrong['folds'][0]['train_indices']+=wrong['folds'][0]['test_indices'][:1]
        with self.assertRaises(AssertionError):validate_folds(wrong,d)

    def test_metrics_known_confusion(self):
        m=score([0,0,1,1],[0,1,1,1])
        self.assertEqual(m['confusion_rows_true_prev_promo'],[[1,1],[0,2]])
        self.assertEqual(m['acc'],.75)
        self.assertAlmostEqual(m['macro_f1'],(2/3+.8)/2)


class CorrectedTests(unittest.TestCase):
    def test_upstream_shuffle_regression_100_seeds(self):
        # Published regression dataset from scikit-learn PR #32540.
        y=np.array([0]*12+[1]*6)
        groups=np.array([1,1,3,3,3,4,5,5,5,5,7,7,2,2,6,6,8,8])
        for seed in range(100):
            sizes=[]
            for tr,te in corrected_splits(y,groups,n_splits=3,seed=seed):
                self.assertFalse(set(groups[tr])&set(groups[te]))
                np.testing.assert_allclose(np.bincount(y[tr])/len(tr),[2/3,1/3])
                np.testing.assert_allclose(np.bincount(y[te])/len(te),[2/3,1/3])
                sizes.append(len(te))
            self.assertLessEqual(np.ptp(sizes),1)

    def test_transitive_alias_campaign_duplicate_and_unknown(self):
        def ad(i,b='',c='',v=''):return dict(ad_id=i,brand=b,campaign_id=c,youtube_video_id=v)
        ads=[ad('x','Alias','C1'),ad('y','Brand','C2'),ad('z','Other','C2'),ad('w'),ad('u','unknown'),ad('v','not_applicable')]
        groups,_=connected_groups(ads,{'brand_aliases':{'alias':'brand'},'duplicate_pairs':[['z','w']]})
        self.assertEqual(len(set(groups[:4])),1)
        self.assertEqual(len(set(groups)),3)

    def test_youtube_id_case_sensitive(self):
        ads=[dict(ad_id='x',brand='',campaign_id='',youtube_video_id='AbC'),dict(ad_id='y',brand='',campaign_id='',youtube_video_id='abc')]
        self.assertEqual(len(set(connected_groups(ads,{} )[0])),2)

    def test_real_groups_separation_coverage_and_determinism(self):
        d=load();groups,_=connected_groups(d['ads']);g=np.array(groups)
        wills={groups[i] for i,a in enumerate(d['ads']) if a['brand']=='Wills'}
        dilbagh={groups[i] for i,a in enumerate(d['ads']) if 'Dilbagh' in a['brand']}
        self.assertEqual(len(wills),1);self.assertEqual(len(dilbagh),1)
        for seed in range(5):
            a=list(corrected_splits(d['y'],g,seed=seed));b=list(corrected_splits(d['y'],g,seed=seed));seen=[]
            for (tr,te),(tr2,te2) in zip(a,b):
                np.testing.assert_array_equal(te,te2);self.assertFalse(set(g[tr])&set(g[te]))
                self.assertEqual(set(d['y'][tr]),{0,1});self.assertEqual(set(d['y'][te]),{0,1});seen.extend(te)
            self.assertEqual(sorted(seen),list(range(len(d['ids']))))


if __name__=='__main__':unittest.main()
