import unittest

import numpy as np

from research_validation.media_restore import frame_hash,recorded_duration


class MediaRegressionTests(unittest.TestCase):
    def test_unknown_duration_metadata_does_not_mark_corruption(self):
        for value in ('unknown','',None,'not_applicable','0'):
            self.assertIsNone(recorded_duration(value))
        self.assertEqual(recorded_duration('30.58'),30.58)

    def test_blank_frames_are_not_duplicate_evidence(self):
        self.assertIsNone(frame_hash(np.zeros((64,64,3),dtype=np.uint8)))

    def test_frame_hash_is_stable(self):
        image=np.random.default_rng(1).integers(0,256,(64,64,3),dtype=np.uint8)
        self.assertEqual(frame_hash(image),frame_hash(image.copy()))


if __name__=='__main__':unittest.main()
