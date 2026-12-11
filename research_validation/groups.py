"""Connected grouping and fixed SGKF via public scikit-learn APIs."""
import argparse
import csv
import json
import re
import unicodedata
from collections import defaultdict
from datetime import datetime, timezone
from pathlib import Path

import numpy as np
from sklearn.model_selection import StratifiedGroupKFold

from .data import ROOT, fingerprints, load, read_table, sha256


def normalize(s):
    s=unicodedata.normalize('NFKC',s).casefold().strip()
    return ' '.join(re.sub(r'[^\w\s]', ' ',s).replace('_',' ').split())


def connected_groups(ads, rules=None):
    rules=rules if rules is not None else json.loads((ROOT/'research_validation/group_rules.json').read_text())
    parent={a['ad_id']:a['ad_id'] for a in ads}
    def find(i):
        parent.setdefault(i,i)
        if parent[i]!=i:parent[i]=find(parent[i])
        return parent[i]
    def union(a,b):
        a,b=find(a),find(b)
        if a!=b:parent[max(a,b)]=min(a,b)
    seen={};edges=[];generic={'','unknown','not applicable','none','na','n a'}
    for a in ads:
        for column in ('brand','campaign_id','youtube_video_id'):
            # YouTube IDs are case-sensitive, unlike manually entered names.
            value=a[column].strip() if column=='youtube_video_id' else normalize(a[column])
            if column=='brand':value=rules.get('brand_aliases',{}).get(value,value)
            if not value or (column!='youtube_video_id' and value in generic):continue
            key=(column,value)
            if key in seen:
                union(a['ad_id'],seen[key]);edges.append((a['ad_id'],seen[key],column,value))
            else:seen[key]=a['ad_id']
    for a,b in rules.get('duplicate_pairs',[]):
        union(a,b);edges.append((a,b,'documented_duplicate',''))
    groups=['GROUP_'+find(a['ad_id']) for a in ads]
    return groups,edges


def corrected_splits(y, groups, n_splits=5, seed=0):
    """Equivalent to upstream fix #32540, without changing the legacy environment.

    Randomize group codes, then call shuffle=False. The same inverse permutation
    maps each sample to its group's shuffled class-count row, preserving identity.
    This avoids 1.6.1's shuffle=True bug. No private sklearn APIs are patched.
    https://github.com/scikit-learn/scikit-learn/pull/32540
    """
    unique,inv=np.unique(groups,return_inverse=True)
    if len(unique)<n_splits:raise ValueError('fewer groups than folds')
    perm=np.arange(len(unique));np.random.RandomState(seed).shuffle(perm)
    inverse=np.empty_like(perm);inverse[perm]=np.arange(len(perm))
    codes=inverse[inv]
    yield from StratifiedGroupKFold(n_splits,shuffle=False).split(np.zeros(len(y)),y,codes)


def freeze(out):
    from .evaluate import validate_folds
    d=load();groups,edges=connected_groups(d['ads']);folds=[]
    for seed in range(5):
        for k,(tr,te) in enumerate(corrected_splits(d['y'],groups,seed=seed)):
            folds.append(dict(seed=seed,fold=k,train_indices=tr.tolist(),test_indices=te.tolist(),
                              train_ids=[d['ids'][i] for i in tr],test_ids=[d['ids'][i] for i in te],
                              test_counts_prev_promo=np.bincount(d['y'][te],minlength=2).tolist()))
    manifest=dict(protocol='corrected',version=1,frozen_utc=datetime.now(timezone.utc).isoformat(),
                  splitter='group-code permutation + scikit-learn 1.6.1 SGKF(shuffle=False); upstream #32540 mapping fix',
                  ids=d['ids'],groups=groups,input_sha256=fingerprints(),
                  group_rules_sha256=sha256(ROOT/'research_validation/group_rules.json'),
                  group_implementation_sha256=sha256(Path(__file__)),folds=folds)
    validate_folds(manifest,d)
    out=Path(out);out.mkdir(parents=True,exist_ok=False)
    (out/'folds.json').write_text(json.dumps(manifest,indent=2))
    with (out/'groups.csv').open('w',newline='',encoding='utf-8') as f:
        w=csv.writer(f);w.writerow(['ad_id','group','brand','campaign_id','label'])
        w.writerows((a['ad_id'],g,a['brand'],a['campaign_id'],a['main_label']) for a,g in zip(d['ads'],groups))
    with (out/'edges.csv').open('w',newline='',encoding='utf-8') as f:
        w=csv.writer(f);w.writerow(['ad_id_1','ad_id_2','relationship','value']);w.writerows(edges)
    print('Frozen before fitting:',out/'folds.json','SHA256',sha256(out/'folds.json'))
    print('Groups:',len(set(groups)),'fold class counts:',[f['test_counts_prev_promo'] for f in folds])


if __name__=='__main__':
    ap=argparse.ArgumentParser();ap.add_argument('--out',required=True);args=ap.parse_args();freeze(args.out)
