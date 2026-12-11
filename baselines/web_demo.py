"""Local web demo for the promotional-vs-preventive ad classifier (research prototype).
  python baselines/web_demo.py          then open http://127.0.0.1:8765
Historical cards come from demo_data.json; corrected tables come from the completed validation run.
Live text and optional video inference run existing saved models in separate processes.
Temp files go to .tmp/ on the project disk. Nothing is sent over the network."""
import os, sys, json, re, pathlib, subprocess, urllib.parse, tempfile, copy, importlib.util
from http.server import ThreadingHTTPServer, BaseHTTPRequestHandler

B = pathlib.Path(__file__).resolve().parent; ROOT = B.parent
VID = ROOT / 'ad_dataset' / 'videos'; TMP = ROOT / '.tmp'; UP = TMP / 'uploads'
DATA = json.load(open(B / 'web' / 'demo_data.json', encoding='utf-8'))
ADS = DATA.pop('ads'); SUMMARY = DATA

def availability():
    text_missing = [x for x in ('numpy', 'scipy', 'sklearn', 'joblib') if importlib.util.find_spec(x) is None]
    video_missing = text_missing + [x for x in ('torch', 'transformers', 'huggingface_hub', 'cv2', 'PIL') if importlib.util.find_spec(x) is None]
    cache = pathlib.Path(os.environ.get('HF_HOME', str(ROOT / '.hf_cache'))) / 'hub/models--openai--clip-vit-large-patch14/snapshots/32bd64288804d66eefd0ccbe215aa642df71cc41'
    for name in ('model.safetensors','config.json','preprocessor_config.json'):
        if not (cache/name).is_file(): video_missing.append('local CLIP '+name)
    if not (B / 'models/model_all.joblib').is_file():
        text_missing.append('saved classifier'); video_missing.append('saved classifier')
    return dict(live_text=not text_missing, live_video=not video_missing, text_missing=text_missing,
                video_missing=video_missing, video_count=sum((VID / f'{i}.mp4').is_file() for i in ADS))

def ad_payload(i):
    return dict(ADS[i], has_video=(VID / f'{i}.mp4').is_file(), prediction_mode='stored',
                label_provenance='AI-assisted, team-reviewed reference; not independent human ground truth')

def summary_payload():
    result=copy.deepcopy(SUMMARY)
    result['test_ads']=[ad_payload(a['id']) for a in SUMMARY['test_ads']]
    result['availability']=availability()
    history=ROOT/'research_audit/runs/historical_v2/summary.json'
    if history.is_file() and history.with_name('COMPLETE.json').is_file():
        historical=json.loads(history.read_text(encoding='utf-8'))['cv']
        for display,method in dict(majority='majority',transcript='speech',screen='screen',text='tfidf',image='clip',fused='tfidf+clip').items():
            m=historical[method]
            result['cv'][display]=dict(f1=m['macro_f1_mean'],sd=m['macro_f1_sd'],acc=m['acc_mean'])
    path=ROOT/'research_audit/runs/corrected_v1/summary.json'
    if path.is_file() and path.with_name('COMPLETE.json').is_file():
        result['corrected']=json.loads(path.read_text(encoding='utf-8'))['cv']
    return result

class H(BaseHTTPRequestHandler):
    def log_message(self, *a): pass
    def send_json(self, obj, code=200):
        b = json.dumps(obj, ensure_ascii=False).encode('utf-8'); self.send_response(code); self.send_header('Content-Type', 'application/json; charset=utf-8')
        self.send_header('Content-Length', str(len(b))); self.end_headers(); self.wfile.write(b)
    def do_GET(self):
        u = urllib.parse.urlparse(self.path); q = urllib.parse.parse_qs(u.query)
        if u.path in ('/', '/index.html'):
            b = (B / 'web' / 'index.html').read_bytes(); self.send_response(200); self.send_header('Content-Type', 'text/html; charset=utf-8'); self.send_header('Content-Length', str(len(b))); self.end_headers(); self.wfile.write(b)
        elif u.path == '/api/summary': self.send_json(summary_payload())
        elif u.path == '/api/ad':
            ad = q.get('id', [''])[0]
            self.send_json(ad_payload(ad) if ad in ADS else dict(error='unknown ad'), 200 if ad in ADS else 404)
        elif u.path == '/offline':
            f=ROOT/'research_audit/offline_demo.html'
            if not f.is_file(): self.send_error(404); return
            b=f.read_bytes();self.send_response(200);self.send_header('Content-Type','text/html; charset=utf-8');self.send_header('Content-Length',str(len(b)));self.end_headers();self.wfile.write(b)
        elif u.path.startswith('/video/'):
            f = VID / (re.sub(r'[^A-Za-z0-9_]', '', u.path[7:].replace('.mp4', '')) + '.mp4')
            if not f.exists(): self.send_error(404); return
            size = f.stat().st_size; header=self.headers.get('Range','');r = re.fullmatch(r'bytes=(\d*)-(\d*)', header); a, z = 0, size - 1
            if header:
                if not r or not any(r.groups()): self.send_error(416); return
                if r.group(1): a=int(r.group(1)); z=int(r.group(2)) if r.group(2) else size-1
                else: a=max(0,size-int(r.group(2)))
                if a>=size or a>z: self.send_error(416); return
            z = min(z, size - 1); self.send_response(206 if r else 200); self.send_header('Content-Type', 'video/mp4'); self.send_header('Accept-Ranges', 'bytes')
            if r: self.send_header('Content-Range', f'bytes {a}-{z}/{size}')
            self.send_header('Content-Length', str(z - a + 1)); self.end_headers()
            with open(f, 'rb') as fh:
                fh.seek(a); left = z - a + 1
                while left > 0:
                    chunk = fh.read(min(1 << 16, left))
                    if not chunk: break
                    try: self.wfile.write(chunk)
                    except (BrokenPipeError, ConnectionResetError): return
                    left -= len(chunk)
        else: self.send_error(404)
    def do_POST(self):
        u = urllib.parse.urlparse(self.path); q = urllib.parse.parse_qs(u.query)
        if u.path == '/api/text':
            try:
                if not availability()['live_text']: self.send_json(dict(error='CPU classifier dependencies unavailable'),503); return
                length=int(self.headers.get('Content-Length',0))
                if not 0 < length <= 20000: self.send_json(dict(error='Provide text under 20 KB'),400); return
                data=json.loads(self.rfile.read(length))
                if not isinstance(data,dict) or not isinstance(data.get('text'),str) or not data['text'].strip(): self.send_json(dict(error='Non-empty text required'),400); return
                p=subprocess.run([sys.executable,'-B',str(B/'predict_text.py')],input=json.dumps(data),capture_output=True,text=True,encoding='utf-8',timeout=60,cwd=str(ROOT))
                if p.returncode: self.send_json(dict(error='Text prediction failed: '+p.stderr[-200:]),500)
                else: self.send_json(json.loads(p.stdout))
            except (ValueError,TypeError): self.send_json(dict(error='Invalid JSON text request'),400)
            except Exception as e: self.send_json(dict(error=str(e)[:200]),500)
            return
        if u.path != '/api/upload': self.send_error(404); return
        missing=availability()['video_missing']
        if missing: self.send_json(dict(error='Live video unavailable: '+', '.join(missing)+'. Stored examples and the CPU text branch remain available.'),503); return
        ln = int(self.headers.get('Content-Length', 0))
        if ln <= 0 or ln > 300 * 1024 * 1024: self.send_json(dict(error='file missing or larger than 300 MB'), 400); return
        UP.mkdir(parents=True,exist_ok=True)
        with tempfile.NamedTemporaryFile(dir=UP,suffix='.mp4',delete=False) as temp: f=pathlib.Path(temp.name)
        with open(f, 'wb') as fh:
            left = ln
            while left > 0:
                c = self.rfile.read(min(1 << 20, left))
                if not c: break
                fh.write(c); left -= len(c)
        try:
            env = dict(os.environ, TEMP=str(TMP), TMP=str(TMP), HF_HOME=os.environ.get('HF_HOME',str(ROOT / '.hf_cache')), PYTHONIOENCODING='utf-8')
            p = subprocess.run([sys.executable, str(B / 'predict_video.py'), str(f), '--transcript', q.get('transcript', [''])[0], '--screen', q.get('screen', [''])[0]],
                               capture_output=True, text=True, encoding='utf-8', timeout=600, env=env, cwd=str(ROOT))
            line = [l for l in p.stdout.splitlines() if l.startswith('{')]
            if line: self.send_json(json.loads(line[-1]))
            else:
                err = (p.stderr or '')[-300:]
                msg = 'Insufficient memory for video inference; stored examples remain available.' if re.search(r'memory|paging|alloc', err, re.I) else 'Prediction failed: ' + err[-160:]
                self.send_json(dict(error=msg), 500)
        except Exception as e: self.send_json(dict(error='%s: %s' % (type(e).__name__, str(e)[:160])), 500)
        finally:
            try: f.unlink()
            except OSError: pass

if __name__ == '__main__':
    port = int(sys.argv[1]) if len(sys.argv) > 1 else 8765
    print(f'Research demo running at http://127.0.0.1:{port}  (Ctrl+C to stop)', flush=True)
    ThreadingHTTPServer(('127.0.0.1', port), H).serve_forever()
