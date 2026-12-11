"""Consolidate resolved checks and verify preservation; never change research inputs."""
import csv
import itertools
import json
import shutil
from pathlib import Path

from .media_restore import ROOT,digest


def main():
    out=ROOT/'research_audit/media_restore_v1'
    rows={r['ad_id']:r for r in (json.loads(s) for s in (out/'video_checks.jsonl').read_text().splitlines())}
    references=json.loads((out/'reference_identity.json').read_text())
    resolved={}
    for f in out.glob('timestamp_resolution*.json'):
        r=json.loads(f.read_text())
        if r['decode_verified']:resolved[r['ad_id']]='Full decode passed after output-only timestamp normalization; original timestamps unchanged.'
    for ad,r in references.items():
        if r['content_corroborated'] and r['restored_after_reference_check']:resolved[ad]='Duration register stale; original reference JPEGs corroborate supplied content.'
    with (ROOT/'research_audit/annotations/round1/private/key.csv').open() as f:keys=list(csv.DictReader(f))
    required={r['ad_id'] for r in keys}
    source_changed=[];copy_changed=[];restored=[]
    for ad,r in rows.items():
        if digest(r['source'])!=r['source_sha256']:source_changed.append(ad)
        p=ROOT/'ad_dataset/videos'/(ad+'.mp4')
        if p.is_file():
            if digest(p)!=r['source_sha256']:copy_changed.append(ad)
            else:restored.append(ad)
    packet_stats={}
    for rater in ('rater_1','rater_2','rater_3'):
        folder=ROOT/'research_audit/annotations/round1'/rater
        wrong=[];size=0
        for key in keys:
            p=folder/'media'/(key['neutral_id']+'.mp4')
            if not p.is_file() or digest(p)!=rows[key['ad_id']]['source_sha256']:wrong.append(key['neutral_id'])
            else:size+=p.stat().st_size
        with (folder/'responses_template.csv').open() as f:responses=list(csv.DictReader(f))
        packet_stats[rater]=dict(videos=len(keys)-len(wrong),wrong_or_missing=wrong,media_bytes=size,filled_labels=sum(bool(r['label'].strip()) for r in responses))
    protected=json.loads((out/'protected_before.json').read_text())
    bad=[p for p,h in protected.items() if not (ROOT/p).is_file() or digest(ROOT/p)!=h]
    with (ROOT/'research_audit/folds/corrected_v1/groups.csv').open() as f:groups={r['ad_id']:r['group'] for r in csv.DictReader(f)}
    near=[]
    for a,b in itertools.combinations(rows.values(),2):
        if not (a['decoding_ok'] or a['ad_id'] in resolved) or not (b['decoding_ok'] or b['ad_id'] in resolved):continue
        if a['source_sha256']==b['source_sha256']:continue
        da,db=a['duration_seconds'],b['duration_seconds']
        if not da or not db or min(da,db)/max(da,db)<.8:continue
        d=[(int(x,16)^int(y,16)).bit_count() for x,y in zip(a['phash'],b['phash']) if x and y]
        if len(d)>=3 and sum(x<=10 for x in d)>=3 and sum(d)/len(d)<=10:
            ga,gb=groups.get(a['ad_id']),groups.get(b['ad_id'])
            near.append(dict(ad_a=a['ad_id'],ad_b=b['ad_id'],mean_phash_hamming=sum(d)/len(d),
                both_in_current_112=bool(ga and gb),same_frozen_group=(ga==gb) if ga and gb else None,
                decision='HUMAN REVIEW REQUIRED; no exclusion/group/fold changes made'))
    with (out/'duplicate_review.csv').open('w',newline='') as f:
        w=csv.DictWriter(f,fieldnames=list(near[0]) if near else ['ad_a','ad_b']);w.writeheader();w.writerows(near)
    final=dict(source_files=len(rows),restored=len(restored),required_restored=len(required&set(restored)),required_missing=sorted(required-set(restored)),
        unresolved_corrupt=[ad for ad,r in rows.items() if not r['decoding_ok'] and ad not in resolved],
        unresolved_mismatched=[ad for ad,r in rows.items() if r['duration_mismatch'] and ad not in resolved],
        resolved_anomalies=resolved,no_audio=[ad for ad,r in rows.items() if not r['audio_streams']],
        exact_duplicate_groups=json.loads((out/'summary.json').read_text())['exact_duplicate_groups'],near_duplicate_candidates=near,
        source_hash_changes=source_changed,destination_hash_changes=copy_changed,protected_files_checked=len(protected),protected_changes=bad,
        annotation_packets=packet_stats,free_disk_bytes=shutil.disk_usage(ROOT).free,
        identity_limit='Exact supplied filenames/manifests and durations checked; selected discrepancies corroborated with original frames. This is not a human semantic audit of every clip.')
    (out/'restoration_final.json').write_text(json.dumps(final,indent=2))
    if bad or source_changed or copy_changed or any(r['wrong_or_missing'] or r['filled_labels'] for r in packet_stats.values()):raise RuntimeError('Preservation/packet check failed')
    print(json.dumps(final,indent=2))


if __name__=='__main__':main()
