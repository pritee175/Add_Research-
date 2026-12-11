"""Actual pinned CLIP + saved classifier on a synthetic codec fixture only.

No ad dataset labels, no accuracy claim, no training, no human bundle or final scoring.
"""
from pathlib import Path
import tempfile
import unittest
import numpy as np
from test_prospective_media import make_video
from research_validation.prospective_media import infer_one,load_model,ROOT

class ActualFeatureIntegration(unittest.TestCase):
    def test_real_clip_and_saved_fusion_compatible(self):
        with tempfile.TemporaryDirectory() as t:
            base=Path(t);video=base/'SYNTHETIC_CODEC_FIXTURE.avi';make_video(video)
            model=load_model(ROOT/'baselines/models/model_all.joblib')
            text='Synthetic engineering fixture, no real advertisement or label. ||| Test frame numbers.'
            result,x=infer_one(model,video,text,'fused',base/'frames')
            self.assertEqual(x.shape,(768,));self.assertTrue(np.isfinite(x).all())
            self.assertAlmostEqual(float(np.linalg.norm(x)),1,places=5)
            self.assertEqual(set(result['parts']),{'image','text'})
            self.assertAlmostEqual(result['p_promotional'],(model.p_img(x)+model.p_text(text))/2,places=12)
            self.assertEqual(len(result['frame_evidence']['frames']),5)
            self.assertEqual(len(list((base/'frames').glob('*.png'))),5)
            self.assertTrue(0<=model.predict(None,x)[1]<=1)

if __name__=='__main__':unittest.main()
