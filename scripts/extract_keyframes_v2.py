"""Denser keyframes for reading screen text (not the CLIP frames in frames.csv, which stay unchanged).
A picture is considered every 1 s, every 0.5 s in the last 5 s, and just after each scene change. It is kept when the
whole picture, or any cell of a finer grid (small warning lines), differs from the last kept one.
Pictures keep the video's own resolution. Output (git-ignored): .tmp/keyframes_v2/<ad_id>/<seconds>.jpg
Usage (repo root): python scripts/extract_keyframes_v2.py AD_ID [AD_ID ...] [--compare]
  --compare also counts what the old method (2-3 s step, whole-picture filter) would have kept."""
import argparse, pathlib
import cv2
import numpy as np

ROOT = pathlib.Path(__file__).resolve().parents[1]
VIDEOS = ROOT / 'ad_dataset' / 'videos'
OUT = ROOT / '.tmp' / 'keyframes_v2'
STEP, END_STEP, END_S = 1.0, 0.5, 5.0
WHOLE_DIFF = 2.5      # same threshold as extract_keyframes.py
CELL_DIFF = 14.0      # mean grey difference inside one cell of an 8x8 grid
SCENE_DIFF = 30.0


def small(frame):
    return cv2.cvtColor(cv2.resize(frame, (128, 72), interpolation=cv2.INTER_AREA), cv2.COLOR_BGR2GRAY).astype(float)


def changed(g, prev):
    d = np.abs(g - prev)
    cells = d.reshape(8, 9, 8, 16).mean(axis=(1, 3))
    return d.mean() > WHOLE_DIFF or cells.max() > CELL_DIFF


def read_all(path):
    """Yield (seconds, frame) every 0.5 s by decoding forward (seeking is unreliable in some old uploads)."""
    cap = cv2.VideoCapture(str(path))
    fps = cap.get(cv2.CAP_PROP_FPS) or 25
    i, nxt = 0, 0.0
    while True:
        if not cap.grab():
            break
        t = i / fps
        if t + 1e-6 >= nxt:
            ok, f = cap.retrieve()
            if ok:
                yield round(nxt, 1), f
            nxt += END_STEP
        i += 1


def run(ad, compare):
    frames = list(read_all(VIDEOS / f'{ad}.mp4'))
    if not frames:
        print(ad, 'could not read video')
        return
    dur = frames[-1][0]
    out = OUT / ad
    out.mkdir(parents=True, exist_ok=True)
    for old in out.glob('*.jpg'):
        old.unlink()
    kept, prev_kept, prev_any = 0, None, None
    for t, f in frames:
        g = small(f)
        scene = prev_any is not None and np.abs(g - prev_any).mean() > SCENE_DIFF
        prev_any = g
        due = abs(t % STEP) < 1e-6 or t >= dur - END_S or scene
        if due and (prev_kept is None or changed(g, prev_kept)):
            cv2.imwrite(str(out / f'{t:07.1f}.jpg'), f, [cv2.IMWRITE_JPEG_QUALITY, 90])
            kept, prev_kept = kept + 1, g
    line = f'{ad} length={dur:.0f}s new_kept={kept}'
    if compare:
        step = 2.0 if dur <= 60 else max(3.0, dur / 90)
        old_kept, prev, nxt = 0, None, 0.0
        for t, f in frames:
            if t + 0.25 < nxt:
                continue
            nxt += step
            g = cv2.cvtColor(cv2.resize(f, (64, 36)), cv2.COLOR_BGR2GRAY).astype(float)
            if prev is None or np.abs(g - prev).mean() > WHOLE_DIFF:
                old_kept, prev = old_kept + 1, g
        line += f' old_kept={old_kept}'
    print(line, flush=True)


if __name__ == '__main__':
    ap = argparse.ArgumentParser()
    ap.add_argument('ads', nargs='+')
    ap.add_argument('--compare', action='store_true')
    a = ap.parse_args()
    for ad in a.ads:
        run(ad, a.compare)
