"""Validated, ID-aligned inputs. No annotation or historical artifact writes."""
import csv
import hashlib
import json
import re
from collections import Counter
from pathlib import Path

import numpy as np

ROOT = Path(__file__).resolve().parents[1]
INPUTS = [f'ad_dataset/annotations/{n}.csv' for n in ('ads', 'speech', 'screen_text', 'frames')]
INPUTS += ['baselines/features/clip_vitl14_frames.npz', 'baselines/features/text_multilingual-e5-base.npz']


def sha256(path):
    return hashlib.sha256(Path(path).read_bytes()).hexdigest()


def fingerprints():
    return {p: sha256(ROOT / p) for p in INPUTS}


def read_table(name):
    # Match historical universal-newline reading, including embedded CSV newlines.
    with (ROOT / 'ad_dataset/annotations' / name).open(encoding='utf-8-sig') as f:
        return list(csv.DictReader(f))


def historical_group(a):
    if a['ad_id'] in ('B_0002', 'B_0017'):
        return 'DUP_PASSIVE'
    return a['campaign_id'] or ('BRAND_' + a['brand'] if a['brand'] not in ('', 'unknown', 'not_applicable') else a['ad_id'])


def load():
    all_ads = read_table('ads.csv')
    assert len({a['ad_id'] for a in all_ads}) == len(all_ads), 'duplicate ad IDs'
    ads = [a for a in all_ads if a['video_status'] == 'downloaded' and a['main_label'] in ('promotional', 'preventive')]
    ids = [a['ad_id'] for a in ads]
    texts = {}
    for kind, file in [('speech', 'speech.csv'), ('screen', 'screen_text.csv'), ('screen_no_cues', 'screen_text.csv')]:
        by = {i: [] for i in ids}
        for r in sorted(read_table(file), key=lambda r: (r['ad_id'], float(r['start_second'] or 0))):
            if r['ad_id'] in by and (kind != 'screen_no_cues' or r['text_type'] in ('brand', 'tagline', 'caption', 'other')):
                by[r['ad_id']].append(r['original_text'])
        texts[kind] = [' '.join(by[i]) for i in ids]
    texts['tfidf'] = [s + ' ||| ' + t for s, t in zip(texts['speech'], texts['screen'])]
    with np.load(ROOT / INPUTS[-2], allow_pickle=False) as z:
        assert len(z['ad_id']) == len(z['emb']) == len(z['second'])
        # Historical manifest has two end-frame copies at the same timestamps.
        # Preserve their multiplicity; timestamp alone is not a unique frame ID.
        usable = {a['ad_id'] for a in all_ads if a['video_status'] == 'downloaded' and a['main_label'] != 'excluded'}
        expected = Counter((r['ad_id'], float(r['second'] or re.search(r't([\d.]+)s', r['frame_file']).group(1)))
                           for r in read_table('frames.csv') if r['ad_id'] in usable)
        assert Counter(zip(z['ad_id'], z['second'])) == expected, 'frame cache/manifest multiplicity mismatch'
        assert set(ids) <= set(z['ad_id']), 'missing image features'
        image = np.stack([np.mean(z['emb'][z['ad_id'] == i], axis=0) for i in ids])
    image /= np.linalg.norm(image, axis=1, keepdims=True)
    with np.load(ROOT / INPUTS[-1], allow_pickle=False) as z:
        assert len(set(z['ad_id'])) == len(z['ad_id']) == len(z['emb']), 'duplicate text cache IDs'
        pos = {str(i): k for k, i in enumerate(z['ad_id'])}
        assert set(ids) == set(pos), 'text cache ID mismatch'
        embed = np.stack([z['emb'][pos[i]] for i in ids]).astype(np.float64)
    embed /= np.linalg.norm(embed, axis=1, keepdims=True)
    assert np.isfinite(image).all() and np.isfinite(embed).all(), 'invalid features'
    y = np.array([int(a['main_label'] == 'promotional') for a in ads])
    return dict(ads=ads, ids=ids, y=y, texts=texts, image=image, embed=embed,
                groups=[historical_group(a) for a in ads], splits=np.array([a['split'] for a in ads]))


def verify_original_artifacts():
    """Code may change; original data, caches, models and recorded outputs may not."""
    m = json.loads((ROOT / 'research_audit/archive/manifest.json').read_text())
    protected = [r for r in m['files'] if r['path'].startswith(('ad_dataset/', 'baselines/features/', 'baselines/models/', 'baselines/results_', 'baselines/web/demo_data.json'))]
    bad = [r['path'] for r in protected if not (ROOT / r['path']).is_file() or sha256(ROOT / r['path']) != r['sha256']]
    assert not bad, f'Original artifacts changed: {bad}'
    return len(protected)
