import importlib.util
import json
import pathlib
import sys
import tempfile
import threading
import unittest
import urllib.error
import urllib.request

from research_validation.data import ROOT,load

sys.path.insert(0,str(ROOT/'baselines'))
import web_demo
from predict_text import predict


class DemoTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.server=web_demo.ThreadingHTTPServer(('127.0.0.1',0),web_demo.H)
        cls.thread=threading.Thread(target=cls.server.serve_forever,daemon=True);cls.thread.start()
        cls.base=f'http://127.0.0.1:{cls.server.server_port}'

    @classmethod
    def tearDownClass(cls):
        cls.server.shutdown();cls.server.server_close();cls.thread.join()

    def request(self,path,data=None,headers=None):
        req=urllib.request.Request(self.base+path,data=data,headers=headers or {})
        try:
            with urllib.request.urlopen(req,timeout=60) as r:return r.status,r.read()
        except urllib.error.HTTPError as e:
            with e:return e.code,e.read()

    def test_real_stored_predictions_and_corrected_summary(self):
        status,body=self.request('/api/summary');self.assertEqual(status,200);s=json.loads(body)
        self.assertEqual(len(s['test_ads']),15)
        self.assertAlmostEqual(s['cv']['image']['f1'],.9145722853059677)
        self.assertAlmostEqual(s['corrected']['tfidf+clip']['macro_f1_mean'],.9735135023976221)
        for a in s['test_ads']:
            self.assertEqual(a['prediction_mode'],'stored')
            self.assertEqual(a['has_video'],(web_demo.VID/(a['id']+'.mp4')).is_file())
        self.assertEqual(self.request('/api/ad?id=invalid')[0],404)
        self.assertEqual(self.request('/video/missing.mp4')[0],404)
        self.assertEqual(self.request('/')[0],200);self.assertEqual(self.request('/offline')[0],200)

    def test_live_text_matches_actual_existing_model(self):
        d=load()
        for ad in ['A_0004','B_0028']:
            text=d['texts']['tfidf'][d['ids'].index(ad)]
            status,body=self.request('/api/text',json.dumps({'text':text}).encode(),{'Content-Type':'application/json'})
            self.assertEqual(status,200);actual=json.loads(body);expected=predict(text)
            self.assertEqual(actual['prediction_mode'],'live text-only')
            self.assertEqual(actual['pred'],expected['pred']);self.assertEqual(actual['p'],expected['p'])

    def test_invalid_and_missing_input(self):
        for payload in [b'{',b'{}',b'{"text":" "}',b'[]']:
            self.assertEqual(self.request('/api/text',payload)[0],400)
        self.assertEqual(self.request('/api/text',b'x'*20001)[0],400)
        if not web_demo.availability()['live_video']:
            status,body=self.request('/api/upload',b'test bytes, not a research video')
            self.assertEqual(status,503);self.assertIn('unavailable',json.loads(body)['error'])

    def test_range_and_runtime_video_detection(self):
        # Byte-stream fixture only; not a playable research video or a model test.
        original=web_demo.VID
        with tempfile.TemporaryDirectory() as t:
            try:
                web_demo.VID=pathlib.Path(t);self.assertFalse(web_demo.ad_payload('A_0024')['has_video'])
                (web_demo.VID/'A_0024.mp4').write_bytes(b'0123456789')
                self.assertTrue(web_demo.ad_payload('A_0024')['has_video'])
                self.assertEqual(self.request('/video/A_0024.mp4',headers={'Range':'bytes=2-4'}),(206,b'234'))
                self.assertEqual(self.request('/video/A_0024.mp4',headers={'Range':'bytes=-3'}),(206,b'789'))
                self.assertEqual(self.request('/video/A_0024.mp4',headers={'Range':'bytes=99-100'})[0],416)
            finally:web_demo.VID=original

    def test_portable_script_syntax_and_no_drive_literal(self):
        import ast
        for p in (ROOT/'scripts').glob('*.py'):
            s=p.read_text(encoding='utf-8');ast.parse(s,filename=str(p))
            self.assertNotIn('E:/Research_FF',s);self.assertNotIn('E:\\Research_FF',s)


if __name__=='__main__':unittest.main()
