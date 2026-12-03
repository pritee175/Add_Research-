"""Verify isolated results and export a durable comparison package."""
import csv
import hashlib
import json
from pathlib import Path
import shutil
import sys

ROOT=Path(__file__).resolve().parents[1]
EXP=ROOT/'.tmp/experiments/screen_text_2026-12-03'
OUT=ROOT/'ad_dataset/screen_text_review/experiment_2026-12-03'


def main():
    status=json.loads((OUT/'run_status.json').read_text())
    assert status['state']=='complete', 'All stages must finish first'
    assert not status['protected_files_changed']
    def read(name,file):
        return json.loads((EXP/name/'baselines'/file).read_text(encoding='utf-8'))
    bt,rt=[read(n,'results_text.json') for n in ['before','revised']]
    bi,ri=[read(n,'results_image_fusion.json') for n in ['before','revised']]
    be,re=[read(n,'results_text_embeddings_multilingual-e5-base.json') for n in ['before','revised']]
    assert bt['_n']==rt['_n']
    assert bt['speech']['cv']==rt['speech']['cv']
    assert bi['image']==ri['image'], 'Image-only changed unexpectedly'
    for name in ['before','revised']:
        for f in ['ads.csv','speech.csv','frames.csv']:
            assert (EXP/name/'ad_dataset/annotations'/f).read_bytes()==(ROOT/'ad_dataset/annotations'/f).read_bytes()
        assert (EXP/name/'baselines/features/clip_vitl14_frames.npz').read_bytes()==(ROOT/'baselines/features/clip_vitl14_frames.npz').read_bytes()
    table=[]
    for name,b,a in [('Speech only',bt['speech']['cv'],rt['speech']['cv']),
                     ('Screen text only',bt['screen']['cv'],rt['screen']['cv']),
                     ('TF-IDF speech + screen',bt['speech+screen']['cv'],rt['speech+screen']['cv']),
                     ('CLIP image only',bi['image']['cv'],ri['image']['cv']),
                     ('TF-IDF + CLIP',bi['text+image']['cv'],ri['text+image']['cv']),
                     ('e5 text',be['cv']['embed'],re['cv']['embed']),
                     ('e5 + CLIP',be['cv']['embed+clip'],re['cv']['embed+clip'])]:
        table.append({'model':name,'before_macro_f1':b['macro_f1_mean'],'revised_macro_f1':a['macro_f1_mean'],
                      'difference':a['macro_f1_mean']-b['macro_f1_mean'],
                      'before_sd':b['macro_f1_sd'],'revised_sd':a['macro_f1_sd']})
    with (OUT/'comparison.csv').open('w',encoding='utf-8',newline='') as f:
        w=csv.DictWriter(f,fieldnames=list(table[0]));w.writeheader();w.writerows(table)
    for name in ['before','revised']:
        dest=OUT/'artifacts'/name
        dest.mkdir(parents=True,exist_ok=True)
        for p in (EXP/name/'baselines').glob('results*'):
            shutil.copy2(p,dest/p.name)
        target=dest/'features';target.mkdir(exist_ok=True)
        for p in (EXP/name/'baselines/features').glob('text_multilingual-e5-base.*'):
            shutil.copy2(p,target/p.name)
    dest=OUT/'artifacts/revised'
    for sub in ['models','features','web']:
        target=dest/sub; target.mkdir(exist_ok=True)
        for p in (EXP/'revised/baselines'/sub).glob('*'):
            if p.is_file(): shutil.copy2(p,target/p.name)
    shutil.copy2(ROOT/'baselines/fused_model.py',dest/'fused_model.py')
    final=read('revised','results_final_test.json')
    demo=json.loads((EXP/'revised/baselines/web/demo_data.json').read_text(encoding='utf-8'))
    assert len(demo['ads'])==112 and len(demo['test_ads'])==15
    assert demo['test']['fused']==final['fused']
    lines=['# Revised screen-text experiment — December 3, 2026','',
           'Completed all five steps in an isolated workspace. The main annotation CSV, existing code, saved models, features and baseline results were preserved and hash-checked.', '',
           '## Comparison','',
           'Same 112 binary ads, fixed labels/group definitions/splits, same five seeds and five grouped folds. Original screen text is the 688-row git HEAD version; revised text is the 792-row candidate. The 798-row intermediate snapshot remains in the revision package.', '',
           '| Model | Original CV macro-F1 | Revised CV macro-F1 | Difference |',
           '|---|---:|---:|---:|']
    lines += [f"| {r['model']} | {r['before_macro_f1']:.4f} | {r['revised_macro_f1']:.4f} | {r['difference']:+.4f} |" for r in table]
    lines += ['', 'Differences are descriptive; repeated CV folds are correlated. These are not fresh unseen-data results. No method or transcription policy was selected by maximizing these new scores.', '',
              '## Saved models and demo','',
              f"The rebuilt TF-IDF + CLIP train+validation model scores {final['fused']['correct']}/{final['fused']['n']} on the fixed 15-ad test set. This familiar test has been inspected before, so treat it as a regression check, not a blind final test.", '',
              'New models: `artifacts/revised/models/model_trainval.joblib` and `model_all.joblib`. They retain the original TF-IDF + CLIP architecture. The e5 + CLIP method is evaluated separately; it is not silently substituted into the demo.', '',
              'New demo data: `artifacts/revised/web/demo_data.json`. Revised embeddings and copied CLIP features are in `artifacts/revised/features/`. Model objects require the same FusedModel code and compatible Python packages; a copy of `fused_model.py` is included.', '',
              'Runnable complete experiment workspace: `.tmp/experiments/screen_text_2026-12-03/revised/`. Run its `baselines/demo.py --test-set` with the project `.venv-text` interpreter. Its web server can be started with `baselines/web_demo.py`; the videos directory is a local junction to the original videos, not a duplicate media collection. The junction is local only.', '',
              'Original and revised machine-readable results are under `artifacts/before/` and `artifacts/revised/`. Per-stage logs and timings are alongside this README. `run_status.json` records source hashes, embedding revision and protected-file hashes.', '',
              '## Limits and validation','',
              'Verified identical ads, speech, frozen splits and CLIP feature bytes across experiments; identical speech-only CV and image-only result objects; all stages exited successfully; rebuilt demo contains 112 ads and 15 test entries. The CLI test-set demo was also executed.', '',
              'Both original and revised e5 embeddings were regenerated with the same pinned encoder commit, installed libraries, pooling, prefix and chunking recipe; the original comparison was rerun after regeneration. Library versions are recorded in each feature metadata file. Historical published numbers may still differ numerically from this environment, so the table uses rerun controls.', '',
              'Text remains AI reviewed, with unresolved fine print and approximate timings. The cumulative raw additions were 90 preventive and 20 promotional rows; the candidate also removes seven source rows and adds a further promotional slogan. Changed coverage can affect scores. Product/style shortcuts, single-annotator labels and prior test-set exposure remain limitations. No accuracy claim on genuinely new ads follows from this experiment.', '',
              '## Next work','',
              'Review the comparison and remaining transcription issues before selecting a candidate for release. Collect and label genuinely new ads separately for an unseen evaluation. No files were committed or pushed.']
    (OUT/'README.md').write_text('\n'.join(lines)+'\n',encoding='utf-8')
    print(json.dumps(table,indent=2))


if __name__=='__main__': main()
