"""Fixed, descriptive live-inference checks; no training or evaluation rerun."""
import argparse
import csv
import json
import re
import sys
import time
from pathlib import Path

import cv2
import joblib
import numpy as np
import torch
from PIL import Image

from .data import ROOT,load
from .media_restore import digest

sys.path.insert(0,str(ROOT/'baselines'))
import clip_embed


def cosine(a,b):
    return float(np.dot(a,b)/(np.linalg.norm(a)*np.linalg.norm(b)))


def main(ids):
    torch.set_num_threads(4)
    model=joblib.load(ROOT/'baselines/models/model_all.joblib')
    data=load();out=ROOT/'research_audit/media_restore_v1/live_inference.json'
    results=json.loads(out.read_text())['results'] if out.is_file() else []
    with (ROOT/'ad_dataset/annotations/frames.csv').open(encoding='utf-8') as f:frames=list(csv.DictReader(f))
    for ad in ids:
        if any(r['ad_id']==ad for r in results):raise RuntimeError('Already checked; refusing repeated smoke output')
        video=ROOT/'ad_dataset/videos'/(ad+'.mp4')
        if not video.is_file():raise FileNotFoundError(f'Verified restored video required: {video}')
        started=time.perf_counter();live=clip_embed.embed(video)
        if live.shape!=(model.lr_img.n_features_in_,) or not np.isfinite(live).all():raise ValueError('Embedding/classifier incompatible')
        pos=data['ids'].index(ad);historic=data['image'][pos]
        rows=[r for r in frames if r['ad_id']==ad]
        for r in rows:r['time']=float(r['second'] or re.search(r't([\d.]+)s',r['frame_file']).group(1))
        rows.sort(key=lambda r:r['time'])
        reference=[Image.open(ROOT/'.tmp/media_reference_frames'/r['frame_file']).convert('RGB') for r in rows]
        reference_embedding=clip_embed.embed_images(reference)
        cap=cv2.VideoCapture(str(video));ims=[]
        try:
            for r in rows:
                cap.set(cv2.CAP_PROP_POS_MSEC,r['time']*1000);ok,fr=cap.read()
                if not ok:raise RuntimeError('Cannot decode manifest timestamp')
                ims.append(Image.fromarray(cv2.cvtColor(fr,cv2.COLOR_BGR2RGB)))
        finally:cap.release()
        timestamp_embedding=clip_embed.embed_images(ims)
        text=data['texts']['tfidf'][pos]
        def prediction(t,x):
            label,p,parts=model.predict(t,x);return dict(label=label,p_promotional=p,parts=parts)
        image=prediction(None,live);fused=prediction(text,live);old_image=prediction(None,historic);old_fused=prediction(text,historic)
        result=dict(ad_id=ad,video_sha256=digest(video),embedding_dim=len(live),embedding_norm=float(np.linalg.norm(live)),
                    image_only=image,fused=fused,cached_image=old_image,cached_fused=old_fused,
                    live_vs_cache_cosine=cosine(live,historic),same_reference_jpegs_vs_cache_cosine=cosine(reference_embedding,historic),
                    manifest_timestamps_vs_cache_cosine=cosine(timestamp_embedding,historic),
                    image_probability_delta=image['p_promotional']-old_image['p_promotional'],
                    fused_probability_delta=fused['p_promotional']-old_fused['p_promotional'],
                    elapsed_seconds=time.perf_counter()-started,
                    text_source='Existing recorded speech/screen text explicitly supplied to classifier; no ASR/OCR run or independent manual transcript validation.')
        result['investigate']=result['live_vs_cache_cosine']<.99 or abs(result['image_probability_delta'])>.05
        results.append(result)
        out=ROOT/'research_audit/media_restore_v1/live_inference.json'
        out.write_text(json.dumps(dict(model_sha256=digest(ROOT/'baselines/models/model_all.joblib'),clip_revision=clip_embed.REV,
            torch_threads=4,precision='float16 image tower, float32 normalized output',results=results,
            note='Preselected original collection videos; model trained on all 112. Functional checks, NOT independent accuracy evidence.'),indent=2))
        print(json.dumps(result),flush=True)


if __name__=='__main__':
    ap=argparse.ArgumentParser();ap.add_argument('--ids',nargs='+',choices=['A_0004','B_0028','A_0076'],default=['A_0004','B_0028','A_0076'])
    main(ap.parse_args().ids)
