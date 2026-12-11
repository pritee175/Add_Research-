"""Verify completed output records and generate presentation tables (no fitting)."""
import csv
import json
from collections import Counter

import numpy as np

from .data import ROOT, load, sha256, verify_original_artifacts
from .evaluate import score, validate_folds


def read_run(name):
    p=ROOT/'research_audit/runs'/name
    done=json.loads((p/'COMPLETE.json').read_text())
    for f in ('summary','predictions'):
        ext='json' if f=='summary' else 'csv'
        assert sha256(p/f'{f}.{ext}')==done[f'{f}_sha256']
    summary=json.loads((p/'summary.json').read_text())
    with (p/'predictions.csv').open(newline='',encoding='utf-8') as f:rows=list(csv.DictReader(f))
    validate_folds(json.loads((p/'folds.json').read_text()),load())
    for method in summary['cv']:
        m=[r for r in rows if r['method']==method]
        assert len(m)==560 and set(Counter(r['ad_id'] for r in m).values())=={5}
        values=[]
        for seed in range(5):
            for fold in range(5):
                part=[r for r in m if int(r['seed'])==seed and int(r['fold'])==fold]
                assert all(int(r['predicted'])==int(float(r['p_promotional'])>.5) for r in part)
                values.append(score([int(r['true']) for r in part],[int(r['predicted']) for r in part]))
        for key,metric in [('macro_f1_mean','macro_f1'),('acc_mean','acc')]:
            assert abs(float(np.mean([v[metric] for v in values]))-summary['cv'][method][key])<1e-12
    return summary,rows


def main():
    h,_=read_run('historical_v2');c,rows=read_run('corrected_v1');d=load();by={a['ad_id']:a for a in d['ads']}
    out=ROOT/'research_audit/tables';out.mkdir(exist_ok=True)
    comparison=[]
    for method,v in c['cv'].items():
        old=h['cv'].get(method,{})
        comparison.append(dict(method=method,historical_macro_f1=old.get('macro_f1_mean',''),corrected_macro_f1=v['macro_f1_mean'],
                               corrected_sd=v['macro_f1_sd'],historical_accuracy=old.get('acc_mean',''),corrected_accuracy=v['acc_mean']))
    subsets=[]
    for method in c['cv']:
        for field in ('product_category','source_type','language_summary','promotion_type'):
            for value in sorted({a[field] for a in d['ads']}):
                part=[r for r in rows if r['method']==method and by[r['ad_id']][field]==value]
                subsets.append(dict(method=method,field=field,value=value,n_ads=len({r['ad_id'] for r in part}),n_repeated_predictions=len(part),
                                    accuracy=float(np.mean([r['true']==r['predicted'] for r in part]))))
        part=[r for r in rows if r['method']==method and by[r['ad_id']]['main_label']=='preventive' and by[r['ad_id']]['source_type'] in ('other','brand')]
        subsets.append(dict(method=method,field='hard_subset',value='preventive non-institutional',n_ads=len({r['ad_id'] for r in part}),n_repeated_predictions=len(part),accuracy=float(np.mean([r['true']==r['predicted'] for r in part]))))
    errors=[]
    for method in c['cv']:
        for ad in d['ids']:
            part=[r for r in rows if r['method']==method and r['ad_id']==ad]
            wrong=sum(r['true']!=r['predicted'] for r in part)
            if wrong:errors.append(dict(method=method,ad_id=ad,true=by[ad]['main_label'],wrong_repeats=wrong,total_repeats=5))
    for name,data in [('comparison',comparison),('subgroups',subsets),('errors',errors)]:
        with (out/f'{name}.csv').open('w',newline='',encoding='utf-8') as f:
            w=csv.DictWriter(f,fieldnames=list(data[0]));w.writeheader();w.writerows(data)
    md=['# Verified research results','',
        'Historical reproduction: `runs/historical_v2`. Corrected protocol: `runs/corrected_v1`. All 33 saved historical CV statistics match exactly; original fixed-test metrics/confusions also match.',
        '', '112 retained ads; 71 promotional, 41 preventive. Corrected evaluation: 71 connected groups, 5 repetitions x 5 folds, seeds 0-4. Both classes in every fold. No known connected-group overlap. No tuned settings or altered labels.',
        '', '| Method | Historical macro-F1 | Corrected macro-F1 ± SD | Corrected accuracy |','|---|---:|---:|---:|']
    for r in comparison:
        old=f"{r['historical_macro_f1']:.4f}" if r['historical_macro_f1']!='' else 'not recorded'
        md.append(f"| {r['method']} | {old} | {r['corrected_macro_f1']:.4f} ± {r['corrected_sd']:.4f} | {100*r['corrected_accuracy']:.2f}% |")
    md+=['','SD describes fold variation, not a confidence interval. Historical and corrected protocols have different folds; their difference is not a paired estimate of leakage impact. Most scores rise after balancing folds, while E5+CLIP decreases slightly. Do not attribute either change solely to one correction.','',
         'Product/source diagnostics show the dataset is strongly separable using metadata alone. These fields are absent from the main classifiers; the diagnostics establish available shortcuts, not proof of which cues an encoder used.','',
         '## Corrected hard subset','', '| Method | Ads | Repeated OOF accuracy |','|---|---:|---:|']
    for r in subsets:
        if r['field']=='hard_subset' and r['method'] in ('tfidf','clip','tfidf+clip','embed+clip'):
            md.append(f"| {r['method']} | {r['n_ads']} | {r['accuracy']:.4f} |")
    md+=['','## Confusions and class metrics','', 'Rows = true preventive/promotional; columns = predicted preventive/promotional. Counts below pool 560 repeated predictions from 112 ads and are NOT 560 independent cases. Complete per-fold class metrics are in `runs/corrected_v1/fold_metrics.json`.','']
    for method in ('tfidf','clip','embed','tfidf+clip','embed+clip','product_only','source_only'):
        m=c['cv'][method]['pooled_repeated_oof'];md.append(f"- {method}: {m['confusion_rows_true_prev_promo']}")
    md+=['','## Preserved external checks','',
         '- Existing frozen train+validation model: fusion and image 15/15, text 14/15. Historical small test; not a newly untouched holdout.',
         '- Original Round 4: fused 12/14, text 10/14, image 10/14. Filtering original recorded predictions after post-result language exclusions yields 11/11, 9/11, 9/11. No Round 4 result was rerun or overwritten.',
         '- CNN comparisons: unsupported in the available repository/history; do not present 0.75/0.76 as verified results.',
         '- Human agreement: pending. Independent labels and fresh frozen holdout remain required.',
         '- Known metadata groups only: absent raw videos prevent complete content/campaign deduplication. Prior post-result exclusions, AI-assisted labels, source/style/product confounding and small subgroup sizes still limit interpretation.','']
    (ROOT/'research_audit/RESULTS.md').write_text('\n'.join(md),encoding='utf-8')
    print('Output integrity, per-fold metrics and 5 predictions/ad/method VERIFIED; original protected files:',verify_original_artifacts())
    print('Corrected non-institutional preventive:',[r for r in subsets if r['field']=='hard_subset' and r['method'] in ('tfidf','clip','tfidf+clip','embed+clip')])


if __name__=='__main__':main()
