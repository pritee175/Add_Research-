"""Optional offline ASR/OCR adapters. Never installs, downloads or calls paid APIs."""
import argparse
import importlib.util
import json
from pathlib import Path
import shutil
import subprocess

from .prospective_media import sample_frames,extract_audio,sha

def resources():
    names=('whisper','faster_whisper','pytesseract','easyocr','imageio_ffmpeg')
    result={'packages':{n:importlib.util.find_spec(n) is not None for n in names},'tesseract':shutil.which('tesseract')}
    if result['tesseract']:
        r=subprocess.run([result['tesseract'],'--list-langs'],capture_output=True,text=True,check=True)
        result['tesseract_languages']=r.stdout.splitlines()[1:]
    return result

def ocr(images,executable,languages):
    exe=Path(executable)
    if not exe.is_file():raise FileNotFoundError('Local Tesseract executable required')
    available=subprocess.run([str(exe),'--list-langs'],capture_output=True,text=True,check=True).stdout.splitlines()[1:]
    if not set(languages.split('+'))<=set(x.strip() for x in available):raise ValueError('Requested Tesseract language packs missing')
    texts=[]
    for image in images:
        r=subprocess.run([str(exe),str(image),'stdout','-l',languages,'--psm','11'],capture_output=True,text=True,encoding='utf8',check=True)
        texts.append(r.stdout.strip())
    # Exact repeated strings only. No paraphrasing, translation or label-informed edits.
    return ' '.join(dict.fromkeys(t for t in texts if t)),texts

def extract(video,out,weights,tesseract,languages,asr_language):
    weights=Path(weights)
    if not weights.is_file():raise FileNotFoundError('Explicit local Whisper checkpoint required; downloads disabled')
    if importlib.util.find_spec('whisper') is None:raise RuntimeError('Optional openai-whisper package missing')
    if not Path(tesseract).is_file():raise FileNotFoundError('Optional Tesseract executable missing')
    import whisper
    import torch
    dest=Path(out);dest.mkdir(parents=True,exist_ok=False)
    torch.manual_seed(0);torch.set_num_threads(1)
    _,frames=sample_frames(video,dest/'ocr_frames')
    audio=extract_audio(video,dest/'audio.wav')
    # Read PCM ourselves: Whisper's convenience loader otherwise requires ffmpeg on PATH.
    import wave
    import numpy as np
    with wave.open(str(dest/'audio.wav'),'rb') as wav:
        waveform=np.frombuffer(wav.readframes(wav.getnframes()),dtype='<i2').astype(np.float32)/32768.
    model=whisper.load_model(str(weights.resolve()),device='cpu',download_root=str(dest/'whisper_cache'))
    result=model.transcribe(waveform,language=None if asr_language=='auto' else asr_language,
                            fp16=False,temperature=0,condition_on_previous_text=False)
    screen,raw=ocr(sorted((dest/'ocr_frames').glob('*.png')),tesseract,languages)
    doc=dict(transcript=result['text'].strip(),screen=screen,method='local_whisper_tesseract',correction='none',
             provenance='Offline Whisper checkpoint + Tesseract sparse five-frame OCR; automatic, unvalidated; no human labels.',
             checkpoint_sha256=sha(weights),tesseract_sha256=sha(Path(tesseract)),ocr_languages=languages,
             whisper_version=getattr(whisper,'__version__','unknown'),torch_version=torch.__version__,
             decoding={'temperature':0,'condition_on_previous_text':False,'fp16':False,'ocr_psm':11},
             asr_language=asr_language,detected_language=result.get('language'),audio=audio,frame_evidence=frames,
             ocr_raw=raw,asr_segments=result.get('segments'),limitation='Five OCR frames can miss transient text. ASR can hallucinate on silence; human review before freeze requires a separately fixed correction policy.')
    (dest/'text.json').write_text(json.dumps(doc,indent=2,ensure_ascii=False),encoding='utf8')

def main():
    ap=argparse.ArgumentParser(description=__doc__);sub=ap.add_subparsers(dest='command',required=True)
    sub.add_parser('resources')
    p=sub.add_parser('audio');p.add_argument('--video',required=True);p.add_argument('--out',required=True)
    p=sub.add_parser('extract');p.add_argument('--video',required=True);p.add_argument('--out',required=True)
    p.add_argument('--whisper-weights',required=True);p.add_argument('--tesseract',required=True)
    p.add_argument('--ocr-languages',required=True);p.add_argument('--asr-language',required=True)
    a=ap.parse_args()
    if a.command=='resources':print(json.dumps(resources(),indent=2))
    elif a.command=='audio':print(json.dumps(extract_audio(a.video,a.out),indent=2))
    else:extract(a.video,a.out,a.whisper_weights,a.tesseract,a.ocr_languages,a.asr_language)
if __name__=='__main__':main()
