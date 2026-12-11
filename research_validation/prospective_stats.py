"""Fixed descriptive uncertainty; no independent-fold tests or score tuning."""
import math
import numpy as np

SPEC={'version':'group_bootstrap_v1','seed':0,'resamples':2000,'confidence':0.95,
      'failure_policy':'abstain_counts_in_denominator'}

def _counts(y,pred):
    y=np.asarray(y,dtype=int);pred=np.asarray(pred,dtype=int)
    if not len(y) or y.shape!=pred.shape or not set(y)<= {0,1} or not set(pred)<= {-1,0,1}:
        raise ValueError('Nonempty binary targets and binary/abstain predictions required')
    return np.bincount(y*3+np.where(pred==-1,2,pred),minlength=6).reshape(2,3)

def _scores(cm):
    tp=np.array([cm[0,0],cm[1,1]],dtype=float)
    support=cm.sum(axis=1);predicted=cm[:,:2].sum(axis=0)
    precision=np.divide(tp,predicted,out=np.zeros(2),where=predicted!=0)
    recall=np.divide(tp,support,out=np.zeros(2),where=support!=0)
    f1=np.divide(2*tp,support+predicted,out=np.zeros(2),where=(support+predicted)!=0)
    return float(tp.sum()/cm.sum()),float(f1.mean()),precision,recall,f1,support

def wilson(correct,n):
    if n<=0 or correct<0 or correct>n:raise ValueError('Invalid binomial counts')
    z=1.959963984540054;p=correct/n;den=1+z*z/n
    center=(p+z*z/(2*n))/den
    half=z*math.sqrt(p*(1-p)/n+z*z/(4*n*n))/den
    return [max(0.,center-half),min(1.,center+half)]

def report(y,pred,groups):
    cm=_counts(y,pred);acc,f1,precision,recall,fs,support=_scores(cm)
    if len(groups)!=len(y) or any(not str(g).strip() for g in groups):raise ValueError('Every item needs a group')
    groups=np.asarray(groups);unique=np.unique(groups)
    blocks=np.stack([_counts(np.asarray(y)[groups==g],np.asarray(pred)[groups==g]) for g in unique])
    rng=np.random.default_rng(SPEC['seed']);values=[];missing=0
    for _ in range(SPEC['resamples']):
        draw=blocks[rng.integers(0,len(unique),len(unique))].sum(axis=0)
        missing+=int(np.any(draw.sum(axis=1)==0))
        a,f,*_=_scores(draw);values.append([a,f])
    interval=np.quantile(values,[.025,.975],axis=0).T.tolist()
    classes={name:{'precision':float(precision[i]),'recall':float(recall[i]),'f1':float(fs[i]),'support':int(support[i])}
             for i,name in enumerate(('preventive','promotional'))}
    return dict(n_ads=len(y),n_groups=len(unique),n_correct=int(cm[0,0]+cm[1,1]),
        accuracy=acc,macro_f1=f1,coverage=float(1-cm[:,2].sum()/cm.sum()),n_abstentions=int(cm[:,2].sum()),
        confusion_rows_true_prev_promo_columns_prev_promo_abstain=cm.tolist(),class_report=classes,
        uncertainty=dict(spec=SPEC,accuracy_wilson95=wilson(int(cm[0,0]+cm[1,1]),len(y)) if len(unique)==len(y) else None,
            cluster_percentile95={'accuracy':interval[0],'macro_f1':interval[1]},
            class_missing_resamples=missing,degenerate=bool(any(lo==hi for lo,hi in interval)),
            limitation='Descriptive convenience-sample uncertainty, not population coverage. Whole connected groups resampled; both label axes fixed. Perfect predictions/tiny group counts can yield degenerate intervals. Wilson only when one item per recorded group; semantic independence still requires human review.'))
