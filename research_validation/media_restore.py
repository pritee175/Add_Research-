"""Verify supplied originals and copy exact, unambiguous IDs without changing sources."""
import argparse
import csv
import hashlib
import itertools
import json
import re
import shutil
import subprocess
from collections import defaultdict
from pathlib import Path

import cv2
import imageio_ffmpeg
import numpy as np

ROOT = Path(__file__).resolve().parents[1]


def digest(path):
    h = hashlib.sha256()
    with Path(path).open('rb') as f:
        for block in iter(lambda: f.read(1 << 20), b''):
            h.update(block)
    return h.hexdigest()


def frame_hash(frame):
    gray = cv2.cvtColor(frame, cv2.COLOR_BGR2GRAY)
    if float(gray.std()) < 3:
        return None  # Blank/static-color frames are not duplicate evidence.
    dct = cv2.dct(cv2.resize(gray, (32, 32)).astype(np.float32))[:8, :8].flatten()[1:]
    bits = dct > np.median(dct)
    return format(sum(int(b) << i for i, b in enumerate(bits)), '016x')


def recorded_duration(value):
    try:
        result=float(value)
        return result if result>0 else None
    except (ValueError,TypeError):
        return None


def inspect_video(path, ffmpeg):
    probe = subprocess.run([ffmpeg, '-hide_banner', '-i', str(path)], capture_output=True, text=True, encoding='utf-8', errors='replace', timeout=30)
    meta = probe.stderr
    match = re.search(r'Duration: (\d+):(\d+):(\d+(?:\.\d+)?)', meta)
    duration = sum(float(v)*scale for v, scale in zip(match.groups(), (3600,60,1))) if match else None
    audio = re.findall(r'Stream[^\n]*Audio:[^\n]*', meta)
    video = re.findall(r'Stream[^\n]*Video:[^\n]*', meta)
    cap = cv2.VideoCapture(str(path))
    try:
        n = int(cap.get(cv2.CAP_PROP_FRAME_COUNT)); fps = float(cap.get(cv2.CAP_PROP_FPS))
        width = int(cap.get(cv2.CAP_PROP_FRAME_WIDTH)); height = int(cap.get(cv2.CAP_PROP_FRAME_HEIGHT))
        hashes = []
        for fraction in (.1,.3,.5,.7,.9):
            cap.set(cv2.CAP_PROP_POS_FRAMES, int(n*fraction))
            ok, frame = cap.read()
            hashes.append(frame_hash(frame) if ok else None)
        opened = cap.isOpened()
    finally:
        cap.release()
    # Decode the entire first video and every audio stream, not just container headers.
    decoded = subprocess.run([ffmpeg,'-v','error','-xerror','-i',str(path),'-map','0:v:0','-map','0:a?','-f','null','-'], stdout=subprocess.DEVNULL, stderr=subprocess.PIPE, text=True, encoding='utf-8', errors='replace', timeout=600)
    return dict(duration_seconds=duration,audio_streams=audio,video_streams=video,
                frame_count=n,fps=fps,width=width,height=height,phash=hashes,
                full_decode_returncode=decoded.returncode,decode_errors=decoded.stderr,
                decoding_ok=bool(opened and n>0 and fps>0 and decoded.returncode==0 and not decoded.stderr.strip()))


def run(source, out):
    source=Path(source).resolve();out=Path(out);out.mkdir(parents=True,exist_ok=True)
    with (ROOT/'ad_dataset/annotations/ads.csv').open(encoding='utf-8') as f:
        ads={r['ad_id']:r for r in csv.DictReader(f)}
    with (ROOT/'research_audit/annotations/round1/private/key.csv').open(encoding='utf-8') as f:
        required={r['ad_id'] for r in csv.DictReader(f)}
    candidates=defaultdict(list)
    for p in source.rglob('*'):
        if p.is_file() and p.suffix.lower()=='.mp4':candidates[p.stem].append(p)
    ffmpeg=imageio_ffmpeg.get_ffmpeg_exe()
    (out/'ffmpeg_version.txt').write_text(subprocess.run([ffmpeg,'-version'],capture_output=True,text=True).stdout,encoding='utf-8')
    verified=[];unmatched=[]
    completed={}
    log=out/'video_checks.jsonl'
    if log.is_file():
        completed={row['ad_id']:row for row in (json.loads(s) for s in log.read_text(encoding='utf-8').splitlines())}
    dest=ROOT/'ad_dataset/videos';dest.mkdir(parents=True,exist_ok=True)
    needed_bytes=sum(ps[0].stat().st_size for ad,ps in candidates.items() if ad in ads and len(ps)==1 and not (dest/(ad+'.mp4')).exists())
    if shutil.disk_usage(dest).free < needed_bytes:raise RuntimeError('Insufficient space')
    for ad, paths in sorted(candidates.items()):
        if ad not in ads or len(paths)!=1:
            unmatched.append(dict(ad_id=ad,paths=[str(p) for p in paths],reason='unknown_id' if ad not in ads else 'ambiguous_multiple_sources'));continue
        p=paths[0];sha=digest(p)
        if ad in completed and completed[ad]['source_sha256']==sha:
            verified.append(completed[ad]);continue
        record=dict(ad_id=ad,source=str(p),source_bytes=p.stat().st_size,source_sha256=sha,required=ad in required)
        try:record.update(inspect_video(p,ffmpeg))
        except Exception as e:record.update(decoding_ok=False,error=f'{type(e).__name__}: {e}')
        expected=recorded_duration(ads[ad]['duration_seconds']);duration=record.get('duration_seconds')
        mismatch=duration is None or (expected is not None and abs(duration-expected)>max(2,.02*expected))
        record.update(recorded_duration_seconds=expected,duration_mismatch=mismatch)
        record['status']='corrupted_or_undecodable' if not record['decoding_ok'] else 'duration_review' if mismatch else 'verified'
        target=dest/(ad+'.mp4')
        if record['status']=='verified':
            if target.exists():
                if digest(target)!=sha:raise RuntimeError(f'Refusing to overwrite different destination: {target}')
            else:shutil.copy2(p,target)
            if digest(target)!=sha or digest(p)!=sha:raise RuntimeError('Source/destination integrity mismatch')
            record.update(restored_path=str(target),restored_sha256=sha)
        verified.append(record)
        with (out/'video_checks.jsonl').open('a',encoding='utf-8') as f:f.write(json.dumps(record)+'\n')
        print(ad,record['status'],f'{duration}s',f'audio={len(record.get("audio_streams",[]))}',flush=True)
    by_hash=defaultdict(list)
    for r in verified:by_hash[r['source_sha256']].append(r['ad_id'])
    exact=[ids for ids in by_hash.values() if len(ids)>1]
    near=[]
    for a,b in itertools.combinations(verified,2):
        if not a['decoding_ok'] or not b['decoding_ok'] or a['source_sha256']==b['source_sha256']:continue
        da,db=a['duration_seconds'],b['duration_seconds']
        if not da or not db or min(da,db)/max(da,db)<.8:continue
        distances=[(int(x,16)^int(y,16)).bit_count() for x,y in zip(a['phash'],b['phash']) if x is not None and y is not None]
        if len(distances)>=3 and sum(d<=10 for d in distances)>=3 and np.mean(distances)<=10:
            near.append(dict(ad_a=a['ad_id'],ad_b=b['ad_id'],mean_hamming=float(np.mean(distances)),distances=distances,durations=[da,db]))
    ready={r['ad_id'] for r in verified if r['status']=='verified'}
    summary=dict(source=str(source),source_files=len(verified)+sum(len(u['paths']) for u in unmatched),source_bytes=sum(r['source_bytes'] for r in verified),
                 restored=len(ready),required=112,required_restored=len(required&ready),
                 required_missing=sorted(required-set(candidates)),required_not_ready=sorted(required-ready),
                 corrupt=[r['ad_id'] for r in verified if not r['decoding_ok']],duration_review=[r['ad_id'] for r in verified if r['duration_mismatch']],
                 no_audio=[r['ad_id'] for r in verified if not r.get('audio_streams')],unmatched=unmatched,exact_duplicate_groups=exact,near_duplicate_candidates=near,
                 duplicate_method='SHA256 exact bytes; 5 fraction-frame 63-bit pHashes, >=3 comparable frames, >=3 distances <=10 and mean <=10, duration ratio >=0.8. Candidates require human review; not exhaustive.')
    (out/'summary.json').write_text(json.dumps(summary,indent=2),encoding='utf-8')
    (out/'source_manifest.json').write_text(json.dumps({r['source']:r['source_sha256'] for r in verified},indent=2),encoding='utf-8')
    print(json.dumps(summary,indent=2))


if __name__=='__main__':
    ap=argparse.ArgumentParser();ap.add_argument('--source',required=True);ap.add_argument('--out',required=True)
    a=ap.parse_args();run(a.source,a.out)
