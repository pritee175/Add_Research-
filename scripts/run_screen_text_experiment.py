"""Isolated before/after experiment. Never overwrite the main baseline artifacts."""
import hashlib
import json
import os
from pathlib import Path
import shutil
import subprocess
import sys
import time

ROOT = Path(__file__).resolve().parents[1]
EXP = ROOT / '.tmp/experiments/screen_text_2026-12-03'
REPORT = ROOT / 'ad_dataset/screen_text_review/experiment_2026-12-03'


def sha(p):
    return hashlib.sha256(p.read_bytes()).hexdigest()


def main():
    REPORT.mkdir(parents=True, exist_ok=True)
    EXP.mkdir(parents=True, exist_ok=True)
    protected = [p for folder in ['baselines','ad_dataset/annotations','scripts']
                 for p in (ROOT/folder).rglob('*') if p.is_file() and '__pycache__' not in p.parts]
    before = {p:sha(p) for p in protected}
    env = dict(os.environ, PYTHONIOENCODING='utf-8', PYTHONUNBUFFERED='1',
               HF_HOME=str(Path(os.environ['LOCALAPPDATA'])/'huggingface_cache'),
               HF_HUB_OFFLINE='1', OMP_NUM_THREADS='4', MKL_NUM_THREADS='4', OPENBLAS_NUM_THREADS='4')
    git = ['git','-c',f'safe.directory={ROOT.as_posix()}']
    original = subprocess.check_output(git+['show','HEAD:ad_dataset/annotations/screen_text.csv'],cwd=ROOT)
    revised = ROOT/'ad_dataset/screen_text_review/revision_2026-12-03/screen_text_revised.csv'
    pin = json.loads((ROOT/'baselines/features/text_multilingual-e5-base.json').read_text())['resolved_commit']
    for name in ['before','revised']:
        dest = EXP/name
        if dest.exists():
            raise RuntimeError(f'Experiment exists; inspect logs before resuming: {dest}')
        shutil.copytree(ROOT/'baselines',dest/'baselines',ignore=shutil.ignore_patterns('__pycache__'))
        ann = dest/'ad_dataset/annotations'
        ann.mkdir(parents=True)
        for p in (ROOT/'ad_dataset/annotations').glob('*.csv'):
            shutil.copy2(p,ann/p.name)
        (ann/'screen_text.csv').write_bytes(original if name=='before' else revised.read_bytes())
    status = {'state':'running','root':str(EXP),'original_source':'git HEAD screen_text.csv',
              'original_git_commit':subprocess.check_output(git+['rev-parse','HEAD'],cwd=ROOT,text=True).strip(),
              'original_screen_sha256':hashlib.sha256(original).hexdigest(),'revised_screen_sha256':sha(revised),
              'embedding_revision':pin,'stages':[]}
    def save():
        (REPORT/'run_status.json').write_text(json.dumps(status,indent=2)+'\n')
    save()
    stages = [('before','text_baseline.py',[]),('before','image_fusion_baseline.py',[]),
              ('before','text_embedding_comparison.py',[]),
              ('revised','extract_text_embeddings.py',['--revision',pin]),
              ('revised','text_baseline.py',[]),('revised','image_fusion_baseline.py',[]),
              ('revised','text_embedding_comparison.py',[]),('revised','hard_subsets.py',[]),
              ('revised','final_model.py',[]),('revised','build_demo_data.py',[]),
              ('revised','demo.py',['--test-set'])]
    try:
        for name,script,args in stages:
            label = name+'_'+script.removesuffix('.py')
            print('START',label,flush=True)
            start=time.time()
            with (REPORT/(label+'.log')).open('w',encoding='utf-8') as log:
                run=subprocess.run([sys.executable,'-u',str(EXP/name/'baselines'/script),*args],
                                   cwd=EXP/name,env=env,stdout=log,stderr=subprocess.STDOUT)
            status['stages'].append({'name':label,'exit_code':run.returncode,'seconds':round(time.time()-start,1)})
            save()
            if run.returncode:
                raise RuntimeError(f'{label} failed: see its log')
            print('DONE',label,flush=True)
        status['state']='complete'
    except Exception as exc:
        status['state']='failed'
        status['error']=str(exc)
        raise
    finally:
        changed=[str(p.relative_to(ROOT)) for p,h in before.items() if sha(p)!=h]
        status['protected_files_changed']=changed
        status['protected_hashes']={p.relative_to(ROOT).as_posix():h for p,h in before.items()}
        save()
        assert not changed,changed


if __name__=='__main__':
    main()
