"""Prospective freeze -> predict once -> score, with genuine human-evidence gates.

Never trains. No production gate bypass. Private bundles belong in research_audit/unseen/.
"""
import argparse
import csv
from datetime import datetime,timezone
import importlib.metadata
import json
from pathlib import Path
import platform
import re
import secrets
import shutil
from urllib.parse import urlparse,parse_qs

import numpy as np
from .annotation import SHEET,LABELS,agreement_matrix
from .prospective_media import ROOT,POLICY,REVISION,sha,infer_one,load_model
from .prospective_stats import SPEC,report

MODEL=ROOT/'baselines/models/model_all.joblib'
CODE=['research_validation/prospective.py','research_validation/prospective_media.py',
      'research_validation/prospective_stats.py','research_validation/annotation.py',
      'research_validation/prospective_text.py',
      'research_validation/groups.py','research_validation/group_rules.json',
      'baselines/clip_embed.py','baselines/fused_model.py']

def now():return datetime.now(timezone.utc).isoformat()
def read_json(p):return json.loads(Path(p).read_text(encoding='utf-8'))
def write_json(p,data):
    with Path(p).open('x',encoding='utf-8') as f:json.dump(data,f,indent=2,ensure_ascii=False,allow_nan=False)
def rows(p):
    with Path(p).open(encoding='utf-8-sig',newline='') as f:return list(csv.DictReader(f))
def csv_write(p,headers,data=()):
    with Path(p).open('x',encoding='utf-8',newline='') as f:
        w=csv.DictWriter(f,fieldnames=headers);w.writeheader();w.writerows(data)
def inside(base,name):
    p=(Path(base)/name).resolve()
    if not name or Path(name).is_absolute() or not p.is_relative_to(Path(base).resolve()):raise ValueError('Bundle-relative file required: '+name)
    return p
def unique(records,key):
    ids=[r[key] for r in records]
    if not ids or len(set(ids))!=len(ids) or any(not x.strip() for x in ids):raise ValueError('Empty/duplicate '+key)
    return {r[key]:r for r in records}
def timestamp(value):
    dt=datetime.fromisoformat(value)
    if dt.utcoffset() is None or dt>datetime.now(timezone.utc):raise ValueError('Past/present timezone-aware timestamp required')
    return dt

def runtime():
    import cv2
    import hashlib
    import imageio_ffmpeg
    versions={n:importlib.metadata.version(n) for n in ('numpy','scikit-learn','joblib','torch','transformers','Pillow','opencv-python','huggingface-hub')}
    return dict(python=platform.python_version(),machine=platform.machine(),platform=platform.system(),
                packages=versions,opencv_build_sha256=hashlib.sha256(cv2.getBuildInformation().encode()).hexdigest(),
                decode_check_ffmpeg_sha256=sha(Path(imageio_ffmpeg.get_ffmpeg_exe())))
def assets():
    base=ROOT/'.hf_cache/hub/models--openai--clip-vit-large-patch14/snapshots'/REVISION
    return {name:sha(base/name) for name in ('config.json','preprocessor_config.json','model.safetensors')}

def policy_check(policy):
    if policy.get('frame_policy')!=POLICY or policy.get('clip_revision')!=REVISION:raise ValueError('Unsupported frame/encoder policy')
    if policy.get('mode') not in ('fused','image_only') or policy.get('threshold')!=.5:raise ValueError('Unsupported modality/threshold')
    if policy.get('statistics')!=SPEC:raise ValueError('Statistics must match fixed implementation')
    if policy.get('text_method') not in ('manual','recovered_automatic','local_whisper_tesseract'):raise ValueError('Choose documented text provenance')
    if policy.get('precision')!='float16_cpu' or policy.get('threads')!=1:raise ValueError('Precision/thread policy mismatch')
    if policy.get('text_correction') not in ('none','human_before_freeze'):raise ValueError('Freeze text correction rule')

def known_overlap_check(manifest):
    from .groups import connected_groups
    historic=rows(ROOT/'ad_dataset/annotations/ads.csv')
    known_hashes=set(read_json(ROOT/'research_audit/media_restore_v1/source_manifest.json').values())
    added=[]
    for i,r in manifest.items():
        if r['video_sha256'] in known_hashes:raise ValueError('Exact historical video reused: '+i)
        u=urlparse(r['source_url']);host=u.hostname or '';parts=u.path.strip('/').split('/')
        yt=parts[0] if host in ('youtu.be','www.youtu.be') else ''
        if host in ('youtube.com','www.youtube.com','m.youtube.com'):
            yt=parse_qs(u.query).get('v',[''])[0] or (parts[1] if len(parts)>1 and parts[0] in ('shorts','embed') else '')
        added.append(dict(ad_id=i,brand=r['brand_family'],campaign_id=r['campaign'],youtube_video_id=yt))
    connected,_=connected_groups(historic+added)
    old=set(connected[:len(historic)]);seen={}
    for i,g in zip(manifest,connected[len(historic):]):
        if g in old:raise ValueError('Known historical brand/campaign/source relation: '+i)
        if g in seen and seen[g]!=manifest[i]['group_id']:raise ValueError('Related unseen items assigned different groups')
        seen[g]=manifest[i]['group_id']

def evidence(base,config):
    """Validate real records; names/attestations are not proof of human identity."""
    for key in ('mentor','coordinator','mentor_approval_record','preprocessing_record'):
        if not str(config.get(key,'')).strip():raise ValueError('Missing human evidence: '+key)
    names=config.get('label_reviewers',[])
    if len(names)!=3 or len(set(names))!=3 or any(not str(n).strip() for n in names):raise ValueError('Three named independent reviewers required')
    if config.get('approvals')!={'protocol':True,'rights':True,'statistics':True,'human_labels_complete':True,'group_review_complete':True}:
        raise ValueError('Mentor/human approval gates incomplete')
    timestamp(config['approved_at_utc'])
    approval=inside(base,config['mentor_approval_record'])
    if not approval.read_text(encoding='utf8').strip():raise ValueError('Empty approval record')
    policy=read_json(inside(base,config['preprocessing_record']));policy_check(policy)
    manifest=unique(rows(Path(base)/'manifest.csv'),'neutral_id')
    labels=unique(rows(Path(base)/'labels.csv'),'neutral_id')
    group=unique(rows(Path(base)/'group_review.csv'),'neutral_id')
    if set(manifest)!=set(labels) or set(group)!=set(manifest):raise ValueError('Manifest/label/group-review ID mismatch')
    if set(r['label'] for r in labels.values())!={'promotional','preventive'}:raise ValueError('Both genuine binary classes required')
    packet=read_json(Path(base)/'packet_manifest.json');all_ids=packet['neutral_ids'];raters=packet['raters']
    if len(raters)!=3 or len(set(raters))!=3 or len(set(all_ids))!=len(all_ids):raise ValueError('Malformed packet manifest')
    excluded=rows(Path(base)/'exclusions.csv');excluded_ids=[r['neutral_id'] for r in excluded]
    if len(set(excluded_ids))!=len(excluded_ids) or set(excluded_ids)&set(manifest) or set(all_ids)!=set(manifest)|set(excluded_ids):
        raise ValueError('Every packet item must be included or explicitly excluded')
    if any(not r.get(k,'').strip() for r in excluded for k in ('reason','decision_date','reviewer')):raise ValueError('Incomplete exclusion provenance')
    file_names=['manifest.csv','labels.csv','group_review.csv','exclusions.csv','packet_manifest.json','agreement.json',
                config['mentor_approval_record'],config['preprocessing_record']]
    matrix={}
    for rater in raters:
        if not re.fullmatch(r'rater_[123]',rater):raise ValueError('Unexpected rater ID')
        name=rater+'.csv';file_names.append(name);ratings=unique(rows(Path(base)/name),'neutral_id')
        if set(ratings)!=set(all_ids):raise ValueError('Incomplete raw review export')
        for r in ratings.values():
            if r['annotator_id']!=rater or r['label'] not in LABELS or not r['reason'].strip():raise ValueError('Invalid raw review')
        matrix[rater]=ratings
    computed=agreement_matrix([[matrix[r][i]['label'] for r in raters] for i in all_ids])
    saved=read_json(Path(base)/'agreement.json')
    if saved.get('before_adjudication') is not True:raise ValueError('Agreement must precede adjudication')
    for key,value in computed.items():
        if saved.get(key)!=value:raise ValueError('Agreement differs from raw reviews: '+key)
    for i,row in manifest.items():
        if not re.fullmatch(r'N[A-F0-9]{10}',i):raise ValueError('Unsafe/nonneutral ID')
        for field in ('group_id','source_url','rights_basis','brand_family','campaign','language','product','source_type','collection_date'):
            if not row.get(field,'').strip():raise ValueError('Missing manifest field: '+field)
        if row.get('historical_overlap')!='no' or group[i].get('historical_overlap')!='no' or group[i].get('group_id')!=row['group_id']:
            raise ValueError('Historical/group-disjoint review incomplete')
        if not group[i].get('reviewer','').strip() or not group[i].get('reason','').strip():raise ValueError('Unsigned group decision')
        if not labels[i].get('adjudicator','').strip() or not labels[i].get('reason','').strip():raise ValueError('Incomplete adjudication')
        video=inside(base,row['video_file'])
        if sha(video)!=row['video_sha256']:raise ValueError('Video hash mismatch')
        if packet.get('neutral_media_sha256',{}).get(i)!=row['video_sha256']:raise ValueError('Video differs from what neutral-ID reviewers received')
        file_names.append(row['video_file'])
        if policy['mode']=='fused':
            doc=read_json(inside(base,row['text_file']))
            if doc.get('method')!=policy['text_method'] or doc.get('correction')!=policy['text_correction']:raise ValueError('Text provenance differs from policy')
            if not isinstance(doc.get('transcript'),str) or not isinstance(doc.get('screen'),str) or not (doc['transcript']+doc['screen']).strip():
                raise ValueError('Missing fused text; no automatic image-only fallback')
            if not doc.get('provenance','').strip():raise ValueError('Missing text provenance')
            file_names.append(row['text_file'])
    known_overlap_check(manifest)
    return policy,manifest,labels,sorted(set(file_names))

def freeze(base):
    base=Path(base)
    if (base/'freeze.json').exists():raise FileExistsError('Freeze already exists; never replace it')
    config=read_json(base/'draft.json')
    _,_,_,names=evidence(base,config)
    config.update(schema='prospective_v1',frozen_at_utc=now(),model_path=str(MODEL),model_sha256=sha(MODEL),
        files={n:sha(inside(base,n)) for n in names},runtime=runtime(),encoder_assets=assets(),
        code_sha256={n:sha(ROOT/n) for n in CODE},historical_register_sha256=sha(ROOT/'ad_dataset/annotations/ads.csv'),
        historical_media_manifest_sha256=sha(ROOT/'research_audit/media_restore_v1/source_manifest.json'))
    write_json(base/'freeze.json',config)
    print('Frozen genuine evidence. Obtain dated mentor receipt before prediction. SHA256:',sha(base/'freeze.json'))

def validate(base,check_runtime=True):
    base=Path(base);f=read_json(base/'freeze.json')
    if f.get('schema')!='prospective_v1':raise ValueError('Unsupported freeze schema')
    if timestamp(f['approved_at_utc'])>timestamp(f['frozen_at_utc']):raise ValueError('Approval must precede freeze')
    policy,manifest,labels,names=evidence(base,f)
    if set(f['files'])!=set(names):raise ValueError('Incomplete frozen file list')
    for n,h in f['files'].items():
        if sha(inside(base,n))!=h:raise ValueError('Frozen evidence changed: '+n)
    if Path(f['model_path']).resolve()!=MODEL.resolve() or sha(MODEL)!=f['model_sha256']:raise ValueError('Frozen classifier changed')
    if f['code_sha256']!={n:sha(ROOT/n) for n in CODE}:raise ValueError('Implementation changed after freeze')
    if sha(ROOT/'ad_dataset/annotations/ads.csv')!=f['historical_register_sha256']:raise ValueError('Historical comparison register changed')
    if sha(ROOT/'research_audit/media_restore_v1/source_manifest.json')!=f['historical_media_manifest_sha256']:raise ValueError('Historical media reference changed')
    if check_runtime and (runtime()!=f['runtime'] or assets()!=f['encoder_assets']):raise ValueError('Runtime or CLIP assets changed after freeze')
    return f,policy,manifest,labels

def predict(base,out):
    base=Path(base);f,policy,manifest,_=validate(base)
    if (base/'prediction_run.json').exists():raise FileExistsError('A prediction run is already registered for this freeze')
    dest=Path(out);dest.mkdir(parents=True,exist_ok=False)
    write_json(base/'prediction_run.json',dict(freeze_sha256=sha(base/'freeze.json'),out=str(dest.resolve()),started_at_utc=now()))
    write_json(dest/'RUN_STARTED.json',dict(freeze_sha256=sha(base/'freeze.json'),started_at_utc=now(),warning='Do not rerun this holdout to select results.'))
    # A failed model load leaves an auditable failed run, not a reusable directory.
    try:model=load_model(MODEL)
    except Exception as exc:
        write_json(dest/'RUN_FAILED.json',dict(error=str(exc),created_at_utc=now()));raise
    predictions=[];features=[];feature_ids=[]
    for i,row in manifest.items():
        try:
            text=None
            if policy['mode']=='fused':
                doc=read_json(inside(base,row['text_file']));text=doc['transcript']+' ||| '+doc['screen']
            result,x=infer_one(model,inside(base,row['video_file']),text or '',policy['mode'],dest/'frames'/i)
            predictions.append(dict(neutral_id=i,status='ok',**result));features.append(x);feature_ids.append(i)
        except Exception as exc:
            predictions.append(dict(neutral_id=i,status='abstain',p_promotional=None,error=type(exc).__name__+': '+str(exc)))
        # Crash recovery evidence; never auto-retry or overwrite a run.
        with (dest/'events.jsonl').open('a',encoding='utf8') as log:log.write(json.dumps(predictions[-1],allow_nan=False)+'\n')
    np.savez_compressed(dest/'features.npz',neutral_id=np.array(feature_ids,dtype='U11'),
                        emb=np.stack(features) if features else np.empty((0,768),dtype=np.float32))
    # Detect mutation during a long CPU run. Invalidated outputs cannot be scored.
    for n,h in f['files'].items():
        if sha(inside(base,n))!=h:raise ValueError('Frozen input changed during inference; run invalid')
    if sha(MODEL)!=f['model_sha256'] or {n:sha(ROOT/n) for n in CODE}!=f['code_sha256']:
        raise ValueError('Model/code changed during inference; run invalid')
    package=dict(schema='prospective_predictions_v1',created_at_utc=now(),model_sha256=f['model_sha256'],freeze_sha256=sha(base/'freeze.json'),
                 mode=policy['mode'],predictions=predictions,features_sha256=sha(dest/'features.npz'))
    write_json(dest/'predictions.json',package)
    print('Exported',len(predictions),'items; failures retained as abstentions. No labels scored.')

def score(base,predictions,out):
    f,policy,manifest,labels=validate(base,check_runtime=False)
    if importlib.metadata.version('numpy')!=f['runtime']['packages']['numpy']:raise ValueError('Scoring NumPy differs from frozen runtime')
    package=read_json(predictions)
    if package.get('schema')!='prospective_predictions_v1' or package.get('mode')!=policy['mode']:raise ValueError('Prediction policy mismatch')
    if package['freeze_sha256']!=sha(Path(base)/'freeze.json') or package['model_sha256']!=f['model_sha256']:raise ValueError('Prediction provenance mismatch')
    if timestamp(package['created_at_utc'])<=timestamp(f['frozen_at_utc']):raise ValueError('Predictions must follow freeze')
    registered=read_json(Path(base)/'prediction_run.json')
    if Path(registered['out']).resolve()!=Path(predictions).resolve().parent or registered['freeze_sha256']!=package['freeze_sha256']:
        raise ValueError('Predictions do not belong to the registered once-only run')
    if sha(Path(predictions).parent/'features.npz')!=package['features_sha256']:raise ValueError('Feature archive changed')
    by=unique(package['predictions'],'neutral_id')
    if set(by)!=set(manifest):raise ValueError('Missing or extra prediction IDs')
    ys=[];ps=[];groups=[];output=[]
    for i in manifest:
        r=by[i];p=r.get('p_promotional')
        if r['status']=='abstain':
            if p is not None or not r.get('error'):raise ValueError('Malformed failure')
            pred=-1
        elif r['status']=='ok':
            if isinstance(p,bool) or not isinstance(p,(float,int)) or not np.isfinite(p) or not 0<=p<=1:raise ValueError('Invalid probability')
            pred=int(p>.5)
        else:raise ValueError('Unknown prediction status')
        ys.append(int(labels[i]['label']=='promotional'));ps.append(pred);groups.append(manifest[i]['group_id'])
        output.append(dict(neutral_id=i,group_id=groups[-1],true_label=labels[i]['label'],p_promotional=p,
                           predicted_label='abstain' if pred==-1 else ('promotional' if pred else 'preventive'),error=r.get('error','')))
    metrics=report(ys,ps,groups);metrics.update(freeze_sha256=package['freeze_sha256'],predictions_sha256=sha(Path(predictions)))
    dest=Path(out);dest.mkdir(parents=True,exist_ok=False)
    write_json(dest/'metrics.json',metrics);csv_write(dest/'individual_predictions.csv',list(output[0]),output)
    print('Scored frozen human labels; report failures/coverage and uncertainty limitations.')

def packet(collection,out):
    collection=Path(collection);source=unique(rows(collection),'candidate_id')
    files={i:inside(collection.parent,r['video_file']) for i,r in source.items()}
    for i,p in files.items():
        if not p.is_file() or p.suffix.lower()!='.mp4':raise ValueError('Existing browser-compatible MP4 required: '+i)
        if not source[i].get('rights_basis','').strip():raise ValueError('Rights/use basis required before distributing media')
    from .prospective_media import sample_frames
    media_checks={i:sample_frames(p)[1] for i,p in files.items()}
    dest=Path(out);dest.mkdir(parents=True,exist_ok=False);(dest/'private').mkdir()
    write_json(dest/'private/media_checks.json',media_checks)
    key=[];ids=[]
    for i,p in files.items():
        neutral='N'+secrets.token_hex(5).upper()
        while neutral in ids:neutral='N'+secrets.token_hex(5).upper()
        ids.append(neutral);key.append(dict(neutral_id=neutral,candidate_id=i,video_file=source[i]['video_file'],video_sha256=sha(p)))
    raters=['rater_1','rater_2','rater_3']
    write_json(dest/'manifest.json',dict(neutral_ids=sorted(ids),raters=raters,n=len(ids),neutral_media_sha256={k['neutral_id']:k['video_sha256'] for k in key}))
    csv_write(dest/'private/key.csv',list(key[0]),key)
    # Container names are neutral; no silent remux/re-encode or metadata labels.
    for rater in raters:
        folder=dest/rater;(folder/'media').mkdir(parents=True)
        order=ids.copy();secrets.SystemRandom().shuffle(order)
        (folder/'index.html').write_text(SHEET.replace('__IDS__',json.dumps(order)).replace('__RATER__',json.dumps(rater)),encoding='utf8')
        csv_write(folder/'responses_template.csv',['neutral_id','annotator_id','label','confidence','reason'],
                  [dict(neutral_id=i,annotator_id=rater,label='',confidence='',reason='') for i in order])
        for k in key:
            target=folder/'media'/(k['neutral_id']+'.mp4');shutil.copyfile(files[k['candidate_id']],target)
            if sha(target)!=k['video_sha256']:raise ValueError('Packet copy integrity failure')
        (folder/'READ_ME.txt').write_text('Open index.html in Chrome/Edge. Watch each full video with audio independently. Select label/confidence, enter reason, confirm viewing, Save. Export after every session and at full completion. Keep same browser/profile. Send your CSV only to coordinator. Never consult previous labels, AI or other raters. No browser-local answers are included in this packet.',encoding='utf8')
    print('Prepared',len(ids),'unlabeled neutral-ID videos per reviewer. Share ONLY separate rater folders.')

COLLECTION_FIELDS=['candidate_id','video_file','source_url','brand_family','campaign','language','product','source_type','collection_date','rights_basis','discovery_reason','eligibility_notes']
MANIFEST_FIELDS=['neutral_id','video_file','video_sha256','text_file','group_id','historical_overlap',*COLLECTION_FIELDS[2:10]]

def init(out):
    dest=Path(out);dest.mkdir(parents=True,exist_ok=False)
    csv_write(dest/'collection.csv',COLLECTION_FIELDS)
    csv_write(dest/'candidate_decisions.csv',['candidate_id','include','reviewer','reason','decision_date'])
    (dest/'media').mkdir()
    print('Empty collection workspace created. Add permitted media and genuine metadata; no labels generated.')

def stage(collection,packet_path,out):
    """Prepare a private, deliberately invalid bundle for humans to complete."""
    source=unique(rows(collection),'candidate_id');packet_path=Path(packet_path)
    keys=rows(packet_path/'private/key.csv')
    if {k['candidate_id'] for k in keys}!=set(source):raise ValueError('Collection/packet mismatch')
    for k in keys:
        if sha(packet_path/'rater_1/media'/(k['neutral_id']+'.mp4'))!=k['video_sha256']:raise ValueError('Packet video changed')
    dest=Path(out);dest.mkdir(parents=True,exist_ok=False);(dest/'media').mkdir();(dest/'text').mkdir()
    manifest=[];labels=[];group=[]
    for k in keys:
        i=k['neutral_id'];r=source[k['candidate_id']]
        manifest.append(dict(neutral_id=i,video_file=f'media/{i}.mp4',video_sha256=k['video_sha256'],text_file=f'text/{i}.json',
                             group_id='',historical_overlap='',**{f:r.get(f,'') for f in COLLECTION_FIELDS[2:10]}))
        labels.append(dict(neutral_id=i,label='',adjudicator='',reason=''))
        group.append(dict(neutral_id=i,group_id='',historical_overlap='',reviewer='',reason=''))
        shutil.copyfile(packet_path/'rater_1/media'/(i+'.mp4'),dest/'media'/(i+'.mp4'))
        write_json(dest/'text'/(i+'.json'),dict(transcript='',screen='',method='manual',correction='none',provenance=''))
    csv_write(dest/'manifest.csv',MANIFEST_FIELDS,manifest)
    csv_write(dest/'labels.csv',['neutral_id','label','adjudicator','reason'],labels)
    csv_write(dest/'group_review.csv',['neutral_id','group_id','historical_overlap','reviewer','reason'],group)
    csv_write(dest/'exclusions.csv',['neutral_id','reason','decision_date','reviewer'])
    shutil.copyfile(packet_path/'manifest.json',dest/'packet_manifest.json')
    (dest/'mentor_approval.txt').write_text('',encoding='utf8')
    write_json(dest/'preprocessing.json',dict(frame_policy=POLICY,clip_revision=REVISION,precision='float16_cpu',threads=1,
        mode='fused',threshold=.5,text_method='manual',text_correction='none',statistics=SPEC))
    write_json(dest/'draft.json',dict(mentor='',coordinator='',label_reviewers=[],approved_at_utc='',
        mentor_approval_record='mentor_approval.txt',preprocessing_record='preprocessing.json',
        approvals=dict(protocol=False,rights=False,statistics=False,human_labels_complete=False,group_review_complete=False)))
    print('Prepared blank private bundle. It cannot freeze until genuine reviews, agreement, adjudication and approvals are supplied.')

def main():
    ap=argparse.ArgumentParser(description=__doc__);sub=ap.add_subparsers(dest='command',required=True)
    for name in ('freeze','check'):
        p=sub.add_parser(name);p.add_argument('--bundle',required=True)
    p=sub.add_parser('predict');p.add_argument('--bundle',required=True);p.add_argument('--out',required=True)
    p=sub.add_parser('score');p.add_argument('--bundle',required=True);p.add_argument('--predictions',required=True);p.add_argument('--out',required=True)
    p=sub.add_parser('packet');p.add_argument('--collection',required=True);p.add_argument('--out',required=True)
    p=sub.add_parser('init');p.add_argument('--out',required=True)
    p=sub.add_parser('stage');p.add_argument('--collection',required=True);p.add_argument('--packet',required=True);p.add_argument('--out',required=True)
    a=ap.parse_args()
    if a.command=='freeze':freeze(a.bundle)
    elif a.command=='check':validate(a.bundle);print('Frozen evidence/runtime verified; no predictions made.')
    elif a.command=='predict':predict(a.bundle,a.out)
    elif a.command=='score':score(a.bundle,a.predictions,a.out)
    elif a.command=='packet':packet(a.collection,a.out)
    elif a.command=='init':init(a.out)
    else:stage(a.collection,a.packet,a.out)
if __name__=='__main__':main()
