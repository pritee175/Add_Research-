"""Recover a small set of original Git-tracked JPEGs for content/feature checks."""
import argparse
import csv
import json
import subprocess
from pathlib import Path

ROOT=Path(__file__).resolve().parents[1]
BASE='ddeff13312228ba917350f596d16c3f1352e695b'


def main(ids):
    with (ROOT/'ad_dataset/annotations/frames.csv').open(encoding='utf-8') as f:
        rows=[r for r in csv.DictReader(f) if r['ad_id'] in ids]
    target=ROOT/'.tmp/media_reference_frames'
    for row in rows:
        relative='ad_dataset/'+row['frame_file'];out=target/row['frame_file']
        if out.is_file():continue
        result=subprocess.run(['git','show',BASE+':'+relative],capture_output=True,cwd=ROOT)
        if result.returncode:raise RuntimeError(result.stderr.decode('utf-8',errors='replace'))
        out.parent.mkdir(parents=True,exist_ok=True);out.write_bytes(result.stdout)
        print(relative,len(result.stdout),flush=True)
    print('Reference frames available:',len(rows))


if __name__=='__main__':
    ap=argparse.ArgumentParser();ap.add_argument('ids',nargs='+');a=ap.parse_args();main(a.ids)
