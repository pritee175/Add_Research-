"""Tile the most different keyframes (from extract_keyframes_v2.py) into 3x3 sheets for reading screen text.
At most --max pictures per ad: the last 3 plus the most visually different others (farthest-point choice), so some
kept pictures are NOT read. Output (git-ignored): .tmp/reading_sheets/<ad_id>_NN.jpg
Usage (repo root): python scripts/make_reading_sheets.py AD_ID [AD_ID ...] [--max 24]"""
import argparse, pathlib
import cv2
import numpy as np

ROOT = pathlib.Path(__file__).resolve().parents[1]
SRC, OUT = ROOT / '.tmp' / 'keyframes_v2', ROOT / '.tmp' / 'reading_sheets'
W = 640


def pick(files, k):
    if len(files) <= k:
        return files
    g = np.stack([cv2.resize(cv2.imread(str(f), 0), (64, 36)).astype(float).ravel() for f in files])
    chosen = list(range(len(files) - 3, len(files)))
    dist = np.min([np.abs(g - g[i]).mean(1) for i in chosen], axis=0)
    while len(chosen) < k:
        i = int(dist.argmax())
        chosen.append(i)
        dist = np.minimum(dist, np.abs(g - g[i]).mean(1))
    return [files[i] for i in sorted(chosen)]


ap = argparse.ArgumentParser()
ap.add_argument('ads', nargs='+')
ap.add_argument('--max', type=int, default=24)
a = ap.parse_args()
OUT.mkdir(parents=True, exist_ok=True)
for ad in a.ads:
    files = sorted((SRC / ad).glob('*.jpg'))
    sel = pick(files, a.max)
    for n in range(0, len(sel), 9):
        tiles = []
        for f in sel[n:n + 9]:
            im = cv2.imread(str(f))
            im = cv2.resize(im, (W, int(im.shape[0] * W / im.shape[1])))
            cv2.rectangle(im, (0, 0), (118, 26), (0, 0, 0), -1)
            cv2.putText(im, f'{float(f.stem):.1f}s', (5, 20), cv2.FONT_HERSHEY_SIMPLEX, 0.65, (0, 255, 255), 2)
            tiles.append(cv2.copyMakeBorder(im, 2, 2, 2, 2, cv2.BORDER_CONSTANT, value=(0, 255, 255)))
        h = max(t.shape[0] for t in tiles)
        tiles = [cv2.copyMakeBorder(t, 0, h - t.shape[0], 0, 0, cv2.BORDER_CONSTANT) for t in tiles]
        tiles += [np.zeros_like(tiles[0])] * (-len(tiles) % 3)
        sheet = np.vstack([np.hstack(tiles[i:i + 3]) for i in range(0, len(tiles), 3)])
        cv2.imwrite(str(OUT / f'{ad}_{n // 9:02d}.jpg'), sheet, [cv2.IMWRITE_JPEG_QUALITY, 90])
    print(ad, f'read {len(sel)} of {len(files)} kept')
