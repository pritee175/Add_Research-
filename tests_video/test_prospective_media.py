"""Clearly synthetic codec fixtures, never added to ad_dataset or reviewer packets."""
import tempfile
from pathlib import Path
import unittest
import cv2
import numpy as np
from research_validation.prospective_media import sample_frames,infer_one,load_model,ROOT
from research_validation.prospective_text import extract

def make_video(path):
    codec='mp4v' if path.suffix=='.mp4' else 'MJPG'
    writer=cv2.VideoWriter(str(path),cv2.VideoWriter_fourcc(*codec),10,(64,48))
    if not writer.isOpened():raise RuntimeError('Synthetic MJPG fixture codec unavailable')
    for i in range(20):
        frame=np.zeros((48,64,3),np.uint8);frame[:]=[i*10,100,240-i*10]
        cv2.putText(frame,str(i),(4,30),cv2.FONT_HERSHEY_SIMPLEX,.5,(255,255,255),1);writer.write(frame)
    writer.release()

class ProspectiveMediaTests(unittest.TestCase):
    def test_existing_ffmpeg_audio_normalization(self):
        import wave
        from research_validation.prospective_media import extract_audio
        with tempfile.TemporaryDirectory() as t:
            source=Path(t)/'SYNTHETIC_PCM.wav';target=Path(t)/'mono.wav'
            with wave.open(str(source),'wb') as w:
                w.setnchannels(2);w.setsampwidth(2);w.setframerate(8000)
                w.writeframes(np.zeros((8000,2),dtype='<i2').tobytes())
            meta=extract_audio(source,target)
            with wave.open(str(target),'rb') as w:
                self.assertEqual((w.getnchannels(),w.getframerate(),w.getnframes()),(1,16000,16000))
            self.assertEqual(meta['channels'],1)
            with self.assertRaises(FileExistsError):extract_audio(source,target)
    def test_repeatable_full_decode_frames(self):
        with tempfile.TemporaryDirectory() as t:
            p=Path(t)/'SYNTHETIC_UNIT_TEST.avi';make_video(p)
            ims,a=sample_frames(p,Path(t)/'first');_,b=sample_frames(p,Path(t)/'second')
            self.assertEqual(a,b);self.assertEqual(len(ims),5)
            self.assertEqual([r['index'] for r in a['frames']],[2,6,10,14,18])
    def test_corrupt_video_rejected(self):
        with tempfile.TemporaryDirectory() as t:
            p=Path(t)/'BROKEN_TEST.avi';p.write_bytes(b'not a video')
            with self.assertRaises(ValueError):sample_frames(p)
    def test_missing_optional_asr_cannot_download(self):
        with tempfile.TemporaryDirectory() as t:
            with self.assertRaises(FileNotFoundError):extract('unused',Path(t)/'out',Path(t)/'missing.pt','missing.exe','eng','en')
            self.assertFalse((Path(t)/'out').exists())
    def test_fused_requires_text_before_extraction(self):
        with self.assertRaisesRegex(ValueError,'requires text'):infer_one(object(),'unused','', 'fused','unused')
    def test_new_packet_and_blank_bundle_use_same_neutral_ids(self):
        from research_validation import prospective as p
        with tempfile.TemporaryDirectory() as t:
            base=Path(t);make_video(base/'SYNTHETIC.mp4')
            row={k:'' for k in p.COLLECTION_FIELDS};row.update(candidate_id='TEST_ONLY',video_file='SYNTHETIC.mp4',rights_basis='Generated codec fixture, not research media')
            p.csv_write(base/'collection.csv',p.COLLECTION_FIELDS,[row])
            p.packet(base/'collection.csv',base/'packet');p.stage(base/'collection.csv',base/'packet',base/'bundle')
            packet=p.read_json(base/'packet/manifest.json');bundle=p.read_json(base/'bundle/packet_manifest.json')
            self.assertEqual(packet,bundle)
            for rater in packet['raters']:
                html=(base/'packet'/rater/'index.html').read_text()
                self.assertNotIn('TEST_ONLY',html);self.assertNotIn('SYNTHETIC',html)
                self.assertTrue(all(r['label']=='' for r in p.rows(base/'packet'/rater/'responses_template.csv')))
            with self.assertRaises(ValueError):p.freeze(base/'bundle')
            self.assertFalse((base/'bundle/freeze.json').exists())

if __name__=='__main__':unittest.main()
