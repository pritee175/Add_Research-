"""Score an explicitly frozen, human-reviewed holdout. Never trains or predicts."""
import argparse
import csv
import hashlib
import json
from datetime import datetime
from pathlib import Path
from sklearn.metrics import classification_report,confusion_matrix,accuracy_score,f1_score

def sha(p):
    return hashlib.sha256(Path(p).read_bytes()).hexdigest()

def read_csv(p):
    with Path(p).open(encoding='utf-8-sig',newline='') as f:return list(csv.DictReader(f))

def validate(bundle):
    base=Path(bundle); freeze=json.loads((base/'freeze.json').read_text())
    for key in ('coordinator','mentor','label_reviewers','group_review_record','agreement_report','preprocessing_record'):
        if not freeze.get(key):raise ValueError('Missing human evidence: '+key)
    if freeze.get('threshold')!=0.5 or freeze.get('human_labels_complete') is not True or freeze.get('group_disjoint_review_complete') is not True:
        raise ValueError('Human/fixed-threshold gates incomplete')
    timestamp=datetime.fromisoformat(freeze['frozen_at_utc'])
    if timestamp.utcoffset() is None:raise ValueError('Timezone required')
    files=freeze['files']
    raw=freeze.get('raw_annotation_files',[])
    if len(set(raw))!=3 or len(set(freeze['label_reviewers']))!=3:raise ValueError('Three independent reviewer exports required')
    for required in ('manifest.csv','labels.csv','exclusions.csv',freeze['group_review_record'],freeze['agreement_report'],freeze['preprocessing_record'],*raw):
        if required not in files:raise ValueError('Evidence must be hash-frozen: '+required)
    for name,h in files.items():
        p=(base/name).resolve()
        if not p.is_relative_to(base.resolve()) or sha(p)!=h:raise ValueError('Missing/changed frozen evidence: '+name)
    model=Path(freeze['model_path'])
    if sha(model)!=freeze['model_sha256']:raise ValueError('Changed frozen model')
    manifest=read_csv(base/'manifest.csv');labels=read_csv(base/'labels.csv')
    mids=[r['neutral_id'] for r in manifest];lids=[r['neutral_id'] for r in labels]
    if not mids or len(set(mids))!=len(mids) or len(set(lids))!=len(lids) or set(mids)!=set(lids):raise ValueError('ID mismatch/duplicates')
    if any(not r.get('group_id') or r.get('historical_overlap')!='no' for r in manifest):raise ValueError('Group review incomplete')
    if set(r['label'] for r in labels)!={'promotional','preventive'}:raise ValueError('Both binary classes required; exclusions must be frozen separately')
    if any(not r.get('adjudicator') or not r.get('reason') for r in labels):raise ValueError('Label provenance incomplete')
    return freeze,labels

def evaluate(bundle,predictions,out):
    freeze,labels=validate(bundle)
    package=json.loads(Path(predictions).read_text())
    if package['model_sha256']!=freeze['model_sha256'] or package['freeze_sha256']!=sha(Path(bundle)/'freeze.json'):raise ValueError('Prediction provenance mismatch')
    created=datetime.fromisoformat(package['created_at_utc']);frozen=datetime.fromisoformat(freeze['frozen_at_utc'])
    if created.utcoffset() is None or created<=frozen:raise ValueError('Predictions must follow freeze')
    rows=package['predictions'];ids=[r['neutral_id'] for r in rows]
    if len(set(ids))!=len(ids) or set(ids)!={r['neutral_id'] for r in labels}:raise ValueError('Prediction coverage mismatch')
    probs={r['neutral_id']:float(r['p_promotional']) for r in rows}
    if any(not 0<=p<=1 for p in probs.values()):raise ValueError('Invalid probabilities')
    y=[int(r['label']=='promotional') for r in labels];pred=[int(probs[r['neutral_id']]>.5) for r in labels]
    result=dict(n=len(y),accuracy=accuracy_score(y,pred),macro_f1=f1_score(y,pred,average='macro'),
        confusion_rows_true_prev_promo=confusion_matrix(y,pred,labels=[0,1]).tolist(),
        class_report=classification_report(y,pred,labels=[0,1],target_names=['preventive','promotional'],output_dict=True,zero_division=0),
        freeze_sha256=sha(Path(bundle)/'freeze.json'),predictions_sha256=sha(predictions),
        limitation='Small group-disjoint holdout; no independent-ad uncertainty claim for related ads. Report collection limits and group counts.')
    dest=Path(out);dest.mkdir(parents=True,exist_ok=False)
    (dest/'metrics.json').write_text(json.dumps(result,indent=2))
    with (dest/'individual_predictions.csv').open('w',newline='') as f:
        w=csv.writer(f);w.writerow(['neutral_id','true_label','p_promotional','predicted_label'])
        w.writerows((r['neutral_id'],r['label'],probs[r['neutral_id']],'promotional' if p else 'preventive') for r,p in zip(labels,pred))

if __name__=='__main__':
    ap=argparse.ArgumentParser();ap.add_argument('--bundle',required=True);ap.add_argument('--predictions');ap.add_argument('--out');a=ap.parse_args()
    if a.predictions:
        if not a.out:ap.error('--out required')
        evaluate(a.bundle,a.predictions,a.out)
    else:validate(a.bundle);print('Frozen bundle preflight passed; no predictions/evaluation executed.')
