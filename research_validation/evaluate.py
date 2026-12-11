"""Evaluate frozen protocols without touching historical results or models."""
import argparse
import csv
import json
import platform
import sys
import warnings
from pathlib import Path

import numpy as np
from scipy.sparse import hstack
from sklearn.exceptions import ConvergenceWarning
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.linear_model import LogisticRegression
from sklearn.metrics import accuracy_score, classification_report, confusion_matrix, f1_score
from sklearn.model_selection import StratifiedGroupKFold
from sklearn.preprocessing import OneHotEncoder
from threadpoolctl import threadpool_limits

from .data import ROOT, fingerprints, load, sha256, verify_original_artifacts

BASE_METHODS = ['tfidf', 'clip', 'embed', 'tfidf+clip', 'embed+clip', 'tfidf+embed', 'tfidf+embed+clip', 'majority', 'speech', 'screen', 'screen_no_cues']


def score(y, pred):
    return {'acc': float(accuracy_score(y, pred)), 'macro_f1': float(f1_score(y, pred, labels=[0, 1], average='macro', zero_division=0)),
            'confusion_rows_true_prev_promo': confusion_matrix(y, pred, labels=[0, 1]).tolist(),
            'class_report': classification_report(y, pred, labels=[0, 1], target_names=['preventive', 'promotional'], output_dict=True, zero_division=0)}


def classifier():
    return LogisticRegression(C=10, max_iter=2000, class_weight='balanced')


def text_prob(texts, y, tr, te):
    w = TfidfVectorizer(analyzer='word', ngram_range=(1, 2), min_df=2, sublinear_tf=True, token_pattern=r'(?u)\b\w+\b')
    c = TfidfVectorizer(analyzer='char_wb', ngram_range=(2, 5), min_df=2, sublinear_tf=True, max_features=60000)
    a, b = [texts[i] for i in tr], [texts[i] for i in te]
    xt = hstack([w.fit_transform(a), c.fit_transform(a)]).tocsr()
    xv = hstack([w.transform(b), c.transform(b)]).tocsr()
    return classifier().fit(xt, y[tr]).predict_proba(xv)[:, 1]


def probabilities(d, tr, te, diagnostic=False):
    y = d['y']
    p = {k: text_prob(d['texts'][k], y, tr, te) for k in ['tfidf', 'speech', 'screen', 'screen_no_cues']}
    for name, features in [('clip', d['image']), ('embed', d['embed'])]:
        p[name] = classifier().fit(features[tr], y[tr]).predict_proba(features[te])[:, 1]
    for name, components in [('tfidf+clip', ['tfidf', 'clip']), ('embed+clip', ['embed', 'clip']), ('tfidf+embed', ['tfidf', 'embed']), ('tfidf+embed+clip', ['tfidf', 'embed', 'clip'])]:
        p[name] = sum(p[k] for k in components) / len(components)
    p['majority'] = np.full(len(te), int(np.bincount(y[tr], minlength=2).argmax()), dtype=float)
    if diagnostic:
        for name, column in [('product_only', 'product_category'), ('source_only', 'source_type')]:
            x = np.array([[a[column]] for a in d['ads']])
            enc = OneHotEncoder(handle_unknown='ignore')
            p[name] = classifier().fit(enc.fit_transform(x[tr]), y[tr]).predict_proba(enc.transform(x[te]))[:, 1]
    return p


def validate_folds(manifest, d):
    assert manifest['input_sha256'] == fingerprints(), 'Inputs changed after folds were frozen'
    assert manifest['ids'] == d['ids'], 'ID/order mismatch'
    groups = manifest['groups']; assert len(groups) == len(d['ids'])
    counts = {}
    for fold in manifest['folds']:
        tr, te = fold['train_indices'], fold['test_indices']
        assert len(set(tr)) == len(tr) and len(set(te)) == len(te)
        assert not set(tr) & set(te) and set(tr) | set(te) == set(range(len(groups)))
        assert not {groups[i] for i in tr} & {groups[i] for i in te}, 'Group overlap'
        assert set(d['y'][tr]) == set(d['y'][te]) == {0, 1}, 'Missing class'
        counts.setdefault(fold['seed'], np.zeros(len(groups), dtype=int))[te] += 1
    assert set(counts) == set(range(5)) and len(manifest['folds']) == 25
    assert all(np.all(c == 1) for c in counts.values()), 'Each ad must be tested once per repetition'


def historical_folds(d):
    fs = []
    for seed in range(5):
        for fold, (tr, te) in enumerate(StratifiedGroupKFold(5, shuffle=True, random_state=seed).split(np.zeros(len(d['y'])), d['y'], d['groups'])):
            fs.append(dict(seed=seed, fold=fold, train_indices=tr.tolist(), test_indices=te.tolist(),
                           train_ids=[d['ids'][i] for i in tr], test_ids=[d['ids'][i] for i in te]))
    return dict(protocol='historical', splitter='scikit-learn 1.6.1, original shuffle bug retained ONLY for reproduction',
                ids=d['ids'], groups=d['groups'], input_sha256=fingerprints(), folds=fs)


def historical_comparison(summary):
    b = ROOT / 'baselines'
    text = json.loads((b/'results_text.json').read_text())
    saved = json.loads((b/'results_text_embeddings_multilingual-e5-base.json').read_text())['cv']
    for name, old in [('majority', 'majority'), ('speech', 'speech'), ('screen', 'screen'), ('screen_no_cues', 'screen_no_cues')]:
        saved[name] = text[old]['cv']
    result = {}
    for name in BASE_METHODS:
        result[name] = {metric: {'historical': saved[name][metric], 'reproduced': summary[name][metric],
                                'delta': summary[name][metric] - saved[name][metric],
                                'matches_1e-6': abs(summary[name][metric] - saved[name][metric]) < 1e-6}
                        for metric in ['macro_f1_mean', 'macro_f1_sd', 'acc_mean']}
    return result


def run(protocol, out, folds_path=None):
    verify_original_artifacts()
    d = load()
    manifest = historical_folds(d) if protocol == 'historical' else json.loads(Path(folds_path).read_text())
    assert manifest['protocol'] == protocol
    if protocol == 'corrected':
        from .groups import connected_groups
        assert manifest['groups'] == connected_groups(d['ads'])[0], 'Grouping rules changed'
        assert manifest['group_rules_sha256'] == sha256(ROOT/'research_validation/group_rules.json')
        assert manifest['group_implementation_sha256'] == sha256(ROOT/'research_validation/groups.py'), 'Splitter/group implementation changed after freeze'
    validate_folds(manifest, d)
    out = Path(out); out.mkdir(parents=True, exist_ok=False)
    (out/'folds.json').write_text(json.dumps(manifest, indent=2))  # Written before any fit.
    config = dict(protocol=protocol, python=platform.python_version(), threshold=0.5, comparison_tolerance=1e-6,
                  command=sys.argv, input_sha256=fingerprints(), folds_sha256=sha256(out/'folds.json'),
                  source_sha256={str(p.relative_to(ROOT)):sha256(p) for p in (ROOT/'research_validation').glob('*') if p.is_file()},
                  methods=BASE_METHODS + (['product_only','source_only'] if protocol == 'corrected' else []))
    (out/'config.json').write_text(json.dumps(config, indent=2))
    by_method = {}; predictions=[]; fold_metrics=[]
    warnings.simplefilter('error', ConvergenceWarning)
    with threadpool_limits(limits=1):
        for fold in manifest['folds']:
            tr, te = np.array(fold['train_indices']), np.array(fold['test_indices'])
            ps = probabilities(d, tr, te, protocol == 'corrected')
            for method, probs in ps.items():
                pred = (probs > .5).astype(int); metrics=score(d['y'][te], pred)
                by_method.setdefault(method, []).append(metrics)
                fold_metrics.append(dict(seed=fold['seed'],fold=fold['fold'],method=method,n=len(te),**metrics))
                for i, probability, prediction in zip(te, probs, pred):
                    predictions.append(dict(seed=fold['seed'],fold=fold['fold'],method=method,ad_id=d['ids'][i],group=manifest['groups'][i],
                                            true=int(d['y'][i]),predicted=int(prediction),p_promotional=float(probability)))
            print(f"{protocol}: seed {fold['seed']} fold {fold['fold']} complete",flush=True)
        frozen = {}
        if protocol == 'historical':
            for train_splits, test_split, key in [(['train'],'val','train_to_val'),(['train'],'test','train_to_test'),(['train','val'],'test','trainval_to_test')]:
                tr=np.where(np.isin(d['splits'],train_splits))[0];te=np.where(d['splits']==test_split)[0]
                frozen[key]={name:score(d['y'][te],probs>.5) for name,probs in probabilities(d,tr,te).items()}
    summary={name:dict(macro_f1_mean=float(np.mean([m['macro_f1'] for m in ms])),macro_f1_sd=float(np.std([m['macro_f1'] for m in ms])),
                       acc_mean=float(np.mean([m['acc'] for m in ms])),acc_sd=float(np.std([m['acc'] for m in ms])),folds=len(ms)) for name,ms in by_method.items()}
    for name in summary:
        rows=[p for p in predictions if p['method']==name]
        summary[name]['pooled_repeated_oof']=score([p['true'] for p in rows],[p['predicted'] for p in rows])
        summary[name]['pooled_repeated_oof']['note']='560 repeated predictions from 112 ads; not 560 independent examples.'
    with (out/'predictions.csv').open('w',newline='',encoding='utf-8') as f:
        w=csv.DictWriter(f,fieldnames=list(predictions[0]));w.writeheader();w.writerows(predictions)
    (out/'fold_metrics.json').write_text(json.dumps(fold_metrics,indent=2))
    result=dict(protocol=protocol,n_ads=len(d['ids']),cv=summary,frozen=frozen,
                uncertainty='Fold SD is descriptive. Folds/repetitions share ads and training data; no independent-fold SE or significance claim.')
    if protocol=='historical':result['historical_comparison']=historical_comparison(summary)
    (out/'summary.json').write_text(json.dumps(result,indent=2))
    verify_original_artifacts()
    assert fingerprints()==config['input_sha256'],'Inputs changed during evaluation'
    (out/'COMPLETE.json').write_text(json.dumps({'summary_sha256':sha256(out/'summary.json'),'predictions_sha256':sha256(out/'predictions.csv')},indent=2))
    print(json.dumps({name:{k:v for k,v in values.items() if k!='pooled_repeated_oof'} for name,values in summary.items()},indent=2))
    if protocol=='historical':
        mismatches=[name for name,ms in result['historical_comparison'].items() if not all(m['matches_1e-6'] for m in ms.values())]
        print('Historical mismatches:',mismatches)


if __name__=='__main__':
    ap=argparse.ArgumentParser();ap.add_argument('--protocol',choices=['historical','corrected'],required=True);ap.add_argument('--out',required=True);ap.add_argument('--folds')
    args=ap.parse_args()
    if args.protocol=='corrected' and not args.folds:ap.error('--folds is required for corrected evaluation')
    run(args.protocol,args.out,args.folds)
