"""Synthetic unit inputs only; never write research labels or score a real holdout."""
import json
from pathlib import Path
import tempfile
import unittest
from unittest.mock import patch
import numpy as np

from research_validation.prospective_stats import report,wilson
from research_validation import prospective as p
from research_validation.prospective_media import frame_indices

class StatisticsTests(unittest.TestCase):
    def test_wilson_known_all_correct(self):
        lo,hi=wilson(15,15);self.assertAlmostEqual(lo,.7961166989641514);self.assertAlmostEqual(hi,1)
    def test_abstentions_count_as_errors(self):
        r=report([0,1],[-1,1],['a','b'])
        self.assertEqual(r['accuracy'],.5);self.assertEqual(r['macro_f1'],.5)
        self.assertEqual(r['coverage'],.5);self.assertEqual(r['n_abstentions'],1)
        self.assertEqual(r['confusion_rows_true_prev_promo_columns_prev_promo_abstain'],[[0,0,1],[0,1,0]])
    def test_group_dependence_and_reproducibility(self):
        args=([0,0,1,1],[0,1,1,1],['a','a','b','b'])
        a=report(*args);b=report(*args)
        self.assertEqual(a,b);self.assertIsNone(a['uncertainty']['accuracy_wilson95'])
        self.assertEqual(a['n_groups'],2);self.assertGreater(a['uncertainty']['class_missing_resamples'],0)
    def test_perfect_intervals_explicitly_degenerate(self):
        r=report([0,1],[0,1],['a','b'])
        self.assertTrue(r['uncertainty']['degenerate'])
    def test_invalid_statistics_inputs(self):
        with self.assertRaises(ValueError):report([],[],[])
        with self.assertRaises(ValueError):report([0,1],[0,2],['a','b'])
    def test_full_failure_denominator(self):
        r=report([0,1],[-1,-1],['a','b'])
        self.assertEqual((r['accuracy'],r['macro_f1'],r['coverage']),(0,0,0))

class ProspectiveGates(unittest.TestCase):
    def test_frame_indices(self):
        self.assertEqual(frame_indices(20),[2,6,10,14,18])
        with self.assertRaises(ValueError):frame_indices(4)
    def test_path_escape(self):
        with tempfile.TemporaryDirectory() as t:
            with self.assertRaises(ValueError):p.inside(t,'../escape')
    def test_empty_approvals_cannot_freeze(self):
        with tempfile.TemporaryDirectory() as t:
            root=Path(t);p.write_json(root/'draft.json',{})
            with self.assertRaisesRegex(ValueError,'Missing human evidence'):p.freeze(root)
            self.assertFalse((root/'freeze.json').exists())
    def test_unchangeable_output_json(self):
        with tempfile.TemporaryDirectory() as t:
            f=Path(t)/'test.json';p.write_json(f,{'unit_test':True})
            with self.assertRaises(FileExistsError):p.write_json(f,{})
    def test_policy_rejects_changed_threshold(self):
        from research_validation.prospective_media import POLICY,REVISION
        policy=dict(frame_policy=POLICY,clip_revision=REVISION,mode='fused',threshold=.6)
        with self.assertRaisesRegex(ValueError,'threshold'):p.policy_check(policy)
    def test_registered_run_rejects_new_directory(self):
        with tempfile.TemporaryDirectory() as t:
            root=Path(t);(root/'prediction_run.json').write_text('{}')
            with patch.object(p,'validate',return_value=({}, {}, {}, {})):
                with self.assertRaises(FileExistsError):p.predict(root,root/'new')
            self.assertFalse((root/'new').exists())
    def test_inference_failure_exports_abstention_without_labels(self):
        # Mock gate only in this unit test; no CLI bypass and no human bundle created.
        with tempfile.TemporaryDirectory() as t:
            base=Path(t);(base/'freeze.json').write_text('UNIT TEST ONLY')
            row=dict(video_file='fixture.mp4');(base/'fixture.mp4').write_bytes(b'UNIT TEST ONLY')
            frozen=dict(model_sha256=p.sha(p.MODEL),files={},code_sha256={n:p.sha(p.ROOT/n) for n in p.CODE})
            with patch.object(p,'validate',return_value=(frozen,{'mode':'image_only'},{'N0000000000':row},{})),patch.object(p,'load_model',return_value=object()),patch.object(p,'infer_one',side_effect=ValueError('test decode failure')):
                p.predict(base,base/'out')
            doc=p.read_json(base/'out/predictions.json')
            self.assertEqual(doc['predictions'][0]['status'],'abstain')
            self.assertIsNone(doc['predictions'][0]['p_promotional'])
            self.assertNotIn('true_label',doc['predictions'][0])
            with np.load(base/'out/features.npz',allow_pickle=False) as z:self.assertEqual(z['emb'].shape,(0,768))
    def test_text_method_must_be_declared(self):
        from research_validation.prospective_media import POLICY,REVISION
        from research_validation.prospective_stats import SPEC
        policy=dict(frame_policy=POLICY,clip_revision=REVISION,mode='fused',threshold=.5,statistics=SPEC,text_method='made_up')
        with self.assertRaisesRegex(ValueError,'provenance'):p.policy_check(policy)

    def test_score_export_and_nan_rejection_on_toy_predictions(self):
        # Unit-test-only in-memory labels; no human annotations or real evaluation.
        with tempfile.TemporaryDirectory() as t:
            base=Path(t);(base/'freeze.json').write_text('UNIT TEST ONLY');run=base/'run';run.mkdir()
            np.savez(run/'features.npz',emb=np.zeros((2,768)))
            frozen=dict(model_sha256='unit',frozen_at_utc='2020-01-01T00:00:00+00:00',runtime={'packages':{'numpy':np.__version__}})
            manifest={'N0000000000':{'group_id':'g1'},'N0000000001':{'group_id':'g2'}}
            labels={i:{'label':label} for i,label in zip(manifest,['preventive','promotional'])}
            package=dict(schema='prospective_predictions_v1',mode='fused',freeze_sha256=p.sha(base/'freeze.json'),model_sha256='unit',created_at_utc='2021-01-01T00:00:00+00:00',
                features_sha256=p.sha(run/'features.npz'),predictions=[dict(neutral_id=i,status='ok',p_promotional=q) for i,q in zip(manifest,[.5,.8])])
            p.write_json(base/'prediction_run.json',dict(out=str(run),freeze_sha256=package['freeze_sha256']))
            p.write_json(run/'predictions.json',package)
            with patch.object(p,'validate',return_value=(frozen,{'mode':'fused'},manifest,labels)):
                p.score(base,run/'predictions.json',base/'score')
                self.assertEqual(p.read_json(base/'score/metrics.json')['accuracy'],1)
                self.assertEqual(len(p.rows(base/'score/individual_predictions.csv')),2)
                with self.assertRaises(FileExistsError):p.score(base,run/'predictions.json',base/'score')
                package['predictions'][0]['p_promotional']=float('nan')
                (run/'predictions.json').write_text(json.dumps(package))
                with self.assertRaisesRegex(ValueError,'probability'):p.score(base,run/'predictions.json',base/'invalid')
                self.assertFalse((base/'invalid').exists())

    def test_changed_frozen_file_rejected_before_inference(self):
        # Exercise integrity layer independently of human-evidence semantics.
        with tempfile.TemporaryDirectory() as t:
            base=Path(t);(base/'unit_input.txt').write_text('fixture')
            config=dict(schema='prospective_v1',approved_at_utc='2020-01-01T00:00:00+00:00',frozen_at_utc='2021-01-01T00:00:00+00:00',
                files={'unit_input.txt':p.sha(base/'unit_input.txt')},model_path=str(p.MODEL),model_sha256=p.sha(p.MODEL),
                code_sha256={n:p.sha(p.ROOT/n) for n in p.CODE},historical_register_sha256=p.sha(p.ROOT/'ad_dataset/annotations/ads.csv'),
                historical_media_manifest_sha256=p.sha(p.ROOT/'research_audit/media_restore_v1/source_manifest.json'))
            p.write_json(base/'freeze.json',config)
            with patch.object(p,'evidence',return_value=({}, {}, {}, ['unit_input.txt'])):
                p.validate(base,check_runtime=False)
                (base/'unit_input.txt').write_text('changed fixture')
                with self.assertRaisesRegex(ValueError,'Frozen evidence changed'):p.validate(base,check_runtime=False)

    def test_known_historical_and_internal_group_overlap_rejected(self):
        base=dict(video_sha256='unit-test-not-a-real-video',source_url='https://example.invalid/test',brand_family='Rajnigandha',campaign='UNIT TEST ONLY',group_id='g1')
        with self.assertRaisesRegex(ValueError,'historical brand'):p.known_overlap_check({'N0000000000':base})
        base['brand_family']='UNIT TEST NEW BRAND';other={**base,'group_id':'g2'}
        with self.assertRaisesRegex(ValueError,'different groups'):p.known_overlap_check({'N0000000000':base,'N0000000001':other})
        other['group_id']='g1';p.known_overlap_check({'N0000000000':base,'N0000000001':other})

if __name__=='__main__':unittest.main()
