"""Blind video-only annotation packets. Real human labels are never generated."""
import argparse
import csv
import hashlib
import json
import secrets
import shutil
from pathlib import Path

import numpy as np
from sklearn.metrics import cohen_kappa_score

from .data import ROOT, load, sha256

LABELS=['promotional','preventive','unclear_mixed','excluded']
SHEET=r'''<!doctype html><html lang="en"><meta charset="utf-8"><title>Independent video review</title>
<style>body{font:17px system-ui;max-width:900px;margin:36px auto;padding:16px;color:#172536;background:#f3f6fa}video{width:100%;max-height:430px;background:black}textarea{width:98%;height:80px}button,select{padding:10px;margin:8px 4px}label{display:block;margin:12px 0}.notice{padding:16px;background:#fff3cd}h1{font-size:26px}</style>
<h1>Independent video review</h1><p>Watch the complete video. Work alone; do not consult prior labels, AI tools, search results, predictions or other reviewers. Pause if content is distressing.</p>
<p>Promotional: mainly builds product/brand appeal or normalizes use. Preventive: mainly warns, discourages use or supports quitting. A small disclaimer does not determine the label. Choose unclear/mixed when warranted; excluded requires a reason such as incomplete or unjudgeable content.</p>
<p id="progress"></p><select id="choice"></select><h2 id="title"></h2><video id="video" controls></video><p class="notice" id="status"></p>
<label><input type="checkbox" id="watched"> I watched the complete video.</label><div id="labels"></div><label>Confidence <select id="confidence"><option>high</option><option>medium</option><option>low</option></select></label>
<label>Reason based on what you saw/heard <textarea id="reason"></textarea></label><button id="save">Save this response</button><button id="export">Export my responses</button><p id="msg"></p>
<script>
const IDS=__IDS__, RATER=__RATER__, L=['promotional','preventive','unclear_mixed','excluded'];
const key='blind_v1_'+RATER+'_'+IDS[0], responses=JSON.parse(localStorage.getItem(key)||'{}');
const el=id=>document.getElementById(id);let ready=false;
el('choice').innerHTML=IDS.map(x=>`<option>${x}</option>`).join('');
el('labels').innerHTML=L.map(x=>`<label><input type="radio" name="label" value="${x}"> ${x}</label>`).join('');
function show(){const id=el('choice').value,s=responses[id]||{};ready=false;el('title').textContent=id;el('video').src='media/'+id+'.mp4';el('watched').checked=false;el('save').disabled=true;el('status').textContent='Loading video. Do not label unavailable or unplayable media.';el('reason').value=s.reason||'';el('confidence').value=s.confidence||'medium';document.querySelectorAll('[name=label]').forEach(x=>x.checked=x.value===s.label);el('progress').textContent=Object.keys(responses).length+' / '+IDS.length+' saved';}
el('video').onloadeddata=()=>{ready=true;el('save').disabled=false;el('status').textContent='Review the entire video independently before saving.';};el('video').onerror=()=>{ready=false;el('save').disabled=true;el('status').textContent='Video unavailable. Ask the coordinator to provide this neutral-ID media file. No label should be submitted.';};
el('choice').onchange=show;
el('save').onclick=()=>{const label=document.querySelector('[name=label]:checked');if(!ready||!el('watched').checked||!label||!el('reason').value.trim()){el('msg').textContent='Playable video, full-view confirmation, a label and a reason are required.';return;}responses[el('choice').value]={label:label.value,confidence:el('confidence').value,reason:el('reason').value.trim()};localStorage.setItem(key,JSON.stringify(responses));el('msg').textContent='Saved locally; export a CSV when done.';el('progress').textContent=Object.keys(responses).length+' / '+IDS.length+' saved';};
el('export').onclick=()=>{const q=s=>'"'+String(s).replaceAll('"','""')+'"';const rows=[['neutral_id','annotator_id','label','confidence','reason'],...IDS.filter(i=>responses[i]).map(i=>[i,RATER,responses[i].label,responses[i].confidence,responses[i].reason])];const a=document.createElement('a');a.href=URL.createObjectURL(new Blob([rows.map(r=>r.map(q).join(',')).join('\r\n')],{type:'text/csv;charset=utf-8'}));a.download=RATER+'_responses.csv';a.click();};show();
</script></html>'''


def prepare(out):
    out=Path(out);out.mkdir(parents=True,exist_ok=False);(out/'private').mkdir()
    d=load();ids=[];key=[]
    for ad in d['ids']:
        neutral='N'+secrets.token_hex(5).upper()
        while neutral in ids:neutral='N'+secrets.token_hex(5).upper()
        ids.append(neutral);key.append(dict(neutral_id=neutral,ad_id=ad))
    with (out/'private/key.csv').open('w',newline='',encoding='utf-8') as f:
        w=csv.DictWriter(f,fieldnames=['neutral_id','ad_id']);w.writeheader();w.writerows(key)
    (out/'manifest.json').write_text(json.dumps({'neutral_ids':sorted(ids),'raters':['rater_1','rater_2','rater_3'],'n':len(ids)},indent=2))
    for rater in ('rater_1','rater_2','rater_3'):
        folder=out/rater;folder.mkdir();(folder/'media').mkdir();order=ids.copy();secrets.SystemRandom().shuffle(order)
        html=SHEET.replace('__IDS__',json.dumps(order)).replace('__RATER__',json.dumps(rater))
        (folder/'index.html').write_text(html,encoding='utf-8')
        with (folder/'responses_template.csv').open('w',newline='',encoding='utf-8') as f:
            w=csv.writer(f);w.writerow(['neutral_id','annotator_id','label','confidence','reason']);w.writerows((i,rater,'','','') for i in order)
    print('Prepared',len(ids),'neutral IDs, three separately shuffled sheets. Labels and media not supplied.')
    print('Coordinator only:',out/'private/key.csv','Never share private/ or the repository with blind raters.')


def attach_media(packet,videos):
    packet=Path(packet);videos=Path(videos);missing=[];records=[]
    with (packet/'private/key.csv').open(encoding='utf-8') as f:keys=list(csv.DictReader(f))
    for k in keys:
        src=videos/(k['ad_id']+'.mp4')
        if not src.is_file():missing.append(k['neutral_id']);continue
        digest=sha256(src)
        for rater in ('rater_1','rater_2','rater_3'):
            target=packet/rater/'media'/(k['neutral_id']+'.mp4')
            if target.exists():
                if sha256(target)!=digest:raise ValueError('Refusing to replace changed media: '+str(target))
            else:shutil.copyfile(src,target)
        records.append({'neutral_id':k['neutral_id'],'sha256':digest})
    (packet/'private/media_manifest.json').write_text(json.dumps({'copied':records,'missing':missing},indent=2))
    print('Attached',len(records),'real videos; missing',len(missing),'. Share only each rater directory after checking playback.')


def agreement_matrix(ratings):
    """Fleiss kappa for exactly three complete independent ratings per item."""
    ratings=np.asarray(ratings)
    if ratings.ndim!=2 or ratings.shape[1]!=3 or not len(ratings):raise ValueError('Need complete ratings from three raters')
    counts=np.array([[np.sum(row==label) for label in LABELS] for row in ratings])
    if not np.all(counts.sum(axis=1)==3):raise ValueError('Invalid label')
    observed=float(np.mean((np.square(counts).sum(axis=1)-3)/6));p=counts.sum(axis=0)/(3*len(counts));expected=float(np.square(p).sum())
    kappa=None if np.isclose(expected,1) else (observed-expected)/(1-expected)
    pairs={}
    for i,j in [(0,1),(0,2),(1,2)]:
        # Degenerate all-one-category agreement has undefined chance correction.
        pairs[f'{i+1}-{j+1}']=None if len(set(ratings[:,i])|set(ratings[:,j]))==1 else float(cohen_kappa_score(ratings[:,i],ratings[:,j],labels=LABELS))
    return {'n_items':len(ratings),'n_raters':3,'labels':LABELS,'observed_pair_agreement':observed,'expected_chance_agreement':expected,
            'fleiss_kappa':kappa,'pairwise_cohen_kappa':pairs,'unanimous_items':int(np.sum(np.max(counts,axis=1)==3)),
            'disagreement_items':int(np.sum(np.max(counts,axis=1)!=3)),'label_counts':dict(zip(LABELS,counts.sum(axis=0).tolist()))}


def calculate(packet,files,out):
    manifest=json.loads((Path(packet)/'manifest.json').read_text());ids=manifest['neutral_ids'];raters=manifest['raters'];data={}
    if len(files)!=3:raise ValueError('Exactly three independent rater files required')
    for file in files:
        with Path(file).open(encoding='utf-8-sig',newline='') as f:rows=list(csv.DictReader(f))
        names={r['annotator_id'] for r in rows}
        if len(names)!=1 or not names<=set(raters):raise ValueError('Unknown or mixed annotator ID')
        name=next(iter(names))
        if name in data:raise ValueError('Duplicate annotator file')
        if len({r['neutral_id'] for r in rows})!=len(rows):raise ValueError('Duplicate item')
        if {r['neutral_id'] for r in rows}-set(ids):raise ValueError('Unknown item')
        complete={r['neutral_id']:r['label'] for r in rows if r['label'] in LABELS and r.get('reason','').strip()}
        if set(complete)!=set(ids):raise ValueError(f'{name}: {len(ids)-len(complete)} missing/invalid labels or reasons; agreement pending')
        data[name]=complete
    result=agreement_matrix([[data[r][i] for r in raters] for i in ids]);result['input_sha256']={str(p):sha256(p) for p in files}
    result['before_adjudication']=True
    out=Path(out);out.mkdir(parents=True,exist_ok=False);(out/'agreement.json').write_text(json.dumps(result,indent=2))
    with (out/'adjudication_pending.csv').open('w',newline='',encoding='utf-8') as f:
        w=csv.writer(f);w.writerow(['neutral_id',*raters,'adjudicated_label','adjudicator','reason'])
        for i in ids:
            if len({data[r][i] for r in raters})>1:w.writerow([i,*[data[r][i] for r in raters],'','',''])
    print(json.dumps(result,indent=2))


if __name__=='__main__':
    ap=argparse.ArgumentParser();sub=ap.add_subparsers(dest='command',required=True)
    p=sub.add_parser('prepare');p.add_argument('--out',required=True)
    p=sub.add_parser('attach-media');p.add_argument('--packet',required=True);p.add_argument('--videos',required=True)
    p=sub.add_parser('agreement');p.add_argument('--packet',required=True);p.add_argument('--files',nargs=3,required=True);p.add_argument('--out',required=True)
    a=ap.parse_args()
    if a.command=='prepare':prepare(a.out)
    elif a.command=='attach-media':attach_media(a.packet,a.videos)
    else:calculate(a.packet,a.files,a.out)
