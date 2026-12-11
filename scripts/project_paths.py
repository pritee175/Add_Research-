"""Portable locations for legacy preprocessing; no machine-specific drive letters."""
import os
import pathlib
import shutil

ROOT = str(pathlib.Path(__file__).resolve().parents[1])


def ffmpeg():
    candidate=os.environ.get('FFMPEG') or shutil.which('ffmpeg')
    if candidate:return candidate
    local=pathlib.Path(ROOT)/'.tmp/bin/ffmpeg.exe'
    if local.is_file():return str(local)
    raise FileNotFoundError('ffmpeg not found. Install it on PATH or set FFMPEG to its executable path.')


def output_dir(stage):
    """Isolate regenerated CSVs from immutable historical annotations."""
    p=pathlib.Path(ROOT)/'research_audit/processing'/stage
    p.mkdir(parents=True,exist_ok=True)
    return str(p)
