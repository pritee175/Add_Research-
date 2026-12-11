"""Resolve duration discrepancies against original Git-tracked visual evidence."""
import argparse
import csv
import json
import re
import shutil
from pathlib import Path

import cv2
import numpy as np

from .media_restore import ROOT,digest,frame_hash


def compare(ad):
    source=ROOT/'videos'/(ad+'.mp4')
    with (ROOT/'ad_dataset/annotations/frames.csv').open(encoding='utf-8') as f:
        rows=[r for r in csv.DictReader(f) if r['ad_id']==ad]
    results=[];cap=cv2.VideoCapture(str(source))
    try:
        for row in rows:
            ref=ROOT/'.tmp/media_reference_frames'/row['frame_file']
            if not ref.is_file():continue
            second=float(row['second'] or re.search(r't([\d.]+)s',row['frame_file']).group(1))
            image=cv2.imread(str(ref));cap.set(cv2.CAP_PROP_POS_MSEC,second*1000);ok,frame=cap.read()
            if not ok:results.append(dict(second=second,decoded=False));continue
            frame=cv2.resize(frame,(image.shape[1],image.shape[0]))
            a,b=frame_hash(image),frame_hash(frame)
            distance=(int(a,16)^int(b,16)).bit_count() if a and b else None
            mae=float(np.abs(cv2.cvtColor(image,cv2.COLOR_BGR2GRAY).astype(float)-cv2.cvtColor(frame,cv2.COLOR_BGR2GRAY)).mean())
            results.append(dict(second=second,decoded=True,reference=str(ref.relative_to(ROOT)),reference_sha256=digest(ref),phash_hamming=distance,gray_mae=mae))
    finally:cap.release()
    # Conservative multi-frame corroboration; retains all measurements for human review.
    strong=[r for r in results if r.get('decoded') and r['phash_hamming'] is not None and r['phash_hamming']<=8 and r['gray_mae']<=15]
    corroborated=len(strong)>=3 and len(strong)>=.6*len(results)
    return dict(ad_id=ad,source_sha256=digest(source),frames=results,content_corroborated=corroborated)


def main(ids,restore):
    results=[compare(ad) for ad in ids]
    checks={r['ad_id']:r for r in (json.loads(s) for s in (ROOT/'research_audit/media_restore_v1/video_checks.jsonl').read_text().splitlines())}
    for r in results:
        r['restored_after_reference_check']=False
        if restore and r['content_corroborated'] and checks[r['ad_id']]['decoding_ok']:
            source=ROOT/'videos'/(r['ad_id']+'.mp4');target=ROOT/'ad_dataset/videos'/source.name
            if target.exists() and digest(target)!=r['source_sha256']:raise RuntimeError('Different destination; refusing overwrite')
            if not target.exists():shutil.copy2(source,target)
            if digest(target)!=r['source_sha256']:raise RuntimeError('Copy hash mismatch')
            r['restored_after_reference_check']=True
    out=ROOT/'research_audit/media_restore_v1/reference_identity.json'
    existing=json.loads(out.read_text()) if out.is_file() else {}
    existing.update({r['ad_id']:r for r in results});out.write_text(json.dumps(existing,indent=2))
    for r in results:print(r['ad_id'],'corroborated',r['content_corroborated'],'restored',r['restored_after_reference_check'],[(x.get('phash_hamming'),round(x.get('gray_mae',999),2)) for x in r['frames']])


if __name__=='__main__':
    ap=argparse.ArgumentParser();ap.add_argument('ids',nargs='+');ap.add_argument('--restore',action='store_true');a=ap.parse_args();main(a.ids,a.restore)
