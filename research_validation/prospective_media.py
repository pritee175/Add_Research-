"""Versioned, deterministic prospective extraction. Never changes historical caches."""
import hashlib
import json
import math
import os
import subprocess
import sys
from pathlib import Path

import numpy as np

ROOT = Path(__file__).resolve().parents[1]
REVISION = '32bd64288804d66eefd0ccbe215aa642df71cc41'
POLICY = 'decoded_rgb_fraction_v1'
FRACTIONS = (0.1, 0.3, 0.5, 0.7, 0.9)

def sha(path):
    h=hashlib.sha256()
    with Path(path).open('rb') as f:
        for block in iter(lambda:f.read(1024*1024),b''):h.update(block)
    return h.hexdigest()

def frame_indices(n):
    if n < 5: raise ValueError('At least five decodable frames required')
    return [min(n-1,math.floor(n*f)) for f in FRACTIONS]

def verify_decode(video):
    """Fail on decoder errors instead of treating a truncated prefix as a whole ad."""
    import imageio_ffmpeg
    exe=Path(imageio_ffmpeg.get_ffmpeg_exe())
    r=subprocess.run([str(exe),'-nostdin','-v','error','-xerror','-threads','1','-i',str(video),
                      '-map','0:v:0','-an','-f','null','-'],capture_output=True,timeout=600)
    if r.returncode:raise ValueError('Full video decode failed: '+r.stderr.decode('utf8',errors='replace')[-600:])
    return sha(exe)

def sample_frames(video, out=None):
    """Two sequential decode passes avoid codec-specific random-seek behavior.

    Reproducible for identical bytes, decoder/build and platform, not a claim of
    bit-identical decoding across arbitrary platforms. No fallback frames allowed.
    """
    import cv2
    from PIL import Image
    source=Path(video); digest=sha(source);ffmpeg_digest=verify_decode(source)
    def capture():
        cap=cv2.VideoCapture(str(source),cv2.CAP_FFMPEG)
        if not cap.isOpened():
            cap.release();raise ValueError('Video cannot be opened with FFmpeg backend')
        return cap
    cap=capture();n=0;fps=cap.get(cv2.CAP_PROP_FPS)
    try:
        while True:
            ok,_=cap.read()
            if not ok:break
            n+=1
            if n>100000:raise ValueError('Video exceeds fixed 100000-frame safety limit')
    finally:cap.release()
    wanted=frame_indices(n);cap=capture();frames=[];records=[];i=0
    try:
        while i<=wanted[-1]:
            ok,frame=cap.read()
            if not ok:raise ValueError('Decode changed between sequential passes')
            if i in wanted:
                rgb=cv2.cvtColor(frame,cv2.COLOR_BGR2RGB)
                frames.append(Image.fromarray(rgb))
                records.append(dict(index=i,decoder_timestamp_ms=float(cap.get(cv2.CAP_PROP_POS_MSEC)),
                    width=int(rgb.shape[1]),height=int(rgb.shape[0]),rgb_sha256=hashlib.sha256(rgb.tobytes()).hexdigest()))
            i+=1
    finally:cap.release()
    if len(frames)!=5 or sha(source)!=digest:raise ValueError('Incomplete frames or source changed during extraction')
    meta=dict(policy=POLICY,video_sha256=digest,decoded_frame_count=n,fps=fps if math.isfinite(fps) else None,
              fractions=list(FRACTIONS),frames=records,opencv=cv2.__version__,ffmpeg_sha256=ffmpeg_digest,
              opencv_build_sha256=hashlib.sha256(cv2.getBuildInformation().encode()).hexdigest())
    if out is not None:
        dest=Path(out);dest.mkdir(parents=True,exist_ok=False)
        for k,(im,record) in enumerate(zip(frames,records)):
            p=dest/f'frame_{k:02d}.png';im.save(p);record['png_sha256']=sha(p)
        (dest/'frames.json').write_text(json.dumps(meta,indent=2))
    return frames,meta

def embedding(frames):
    import torch
    # Explicit CPU deterministic path, one frame at a time; no downloads.
    torch.set_num_threads(1);torch.manual_seed(0)
    torch.use_deterministic_algorithms(True)
    os.environ['HF_HOME']=str(ROOT/'.hf_cache')
    os.environ['HF_HUB_OFFLINE']='1'
    sys.path.insert(0,str(ROOT/'baselines'))
    from clip_embed import embed_images
    x=np.asarray(embed_images(frames),dtype=np.float32)
    if x.shape!=(768,) or not np.isfinite(x).all() or abs(float(np.linalg.norm(x))-1)>1e-4:
        raise ValueError('Invalid projected CLIP embedding')
    return x

def load_model(path):
    import joblib
    sys.path.insert(0,str(ROOT/'baselines'))
    model=joblib.load(path)  # Only the hash-frozen, trusted local project model.
    if model.lr_img.n_features_in_!=768 or list(model.lr_img.classes_)!=[0,1] or list(model.lr_text.classes_)!=[0,1]:
        raise ValueError('Classifier dimensions/classes incompatible')
    return model

def infer_one(model,video,text,mode,out):
    if mode not in ('fused','image_only'):raise ValueError('Unknown modality policy')
    if mode=='fused' and not text.strip(' |\n\r\t'):raise ValueError('Fused policy requires text; no image-only fallback')
    frames,meta=sample_frames(video,out)
    x=embedding(frames)
    label,p,parts=model.predict(text if mode=='fused' else None,x)
    if not math.isfinite(p) or not 0<=p<=1:raise ValueError('Invalid model probability')
    expected={'image','text'} if mode=='fused' else {'image'}
    if set(parts)!=expected:raise ValueError('Unexpected modality fallback')
    return dict(p_promotional=float(p),predicted_label=label,parts=parts,frame_evidence=meta),x

def extract_audio(video,out):
    import imageio_ffmpeg
    p=Path(out)
    if p.exists():raise FileExistsError(p)
    p.parent.mkdir(parents=True,exist_ok=True)
    exe=imageio_ffmpeg.get_ffmpeg_exe()
    subprocess.run([exe,'-nostdin','-v','error','-n','-i',str(video),'-map','0:a:0','-vn','-ac','1','-ar','16000','-c:a','pcm_s16le',str(p)],check=True,capture_output=True)
    return {'audio_sha256':sha(p),'sample_rate':16000,'channels':1,'ffmpeg_sha256':sha(Path(exe))}
