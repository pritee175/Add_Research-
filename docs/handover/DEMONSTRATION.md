# Application demonstration

## Existing project computer

From the repository root:

```powershell
.\Start-Demo.ps1
# Existing Python3.12 outside the bundled runtime:
.\Start-Demo.ps1 -PythonPath 'C:/path/to/python.exe'
# Stored results and actual live text only:
.\Start-Demo.ps1 -CpuOnly
```

Open http://127.0.0.1:8765. Keep the terminal open; Ctrl+C stops it. `-Port 8767` selects another port. Existing preserved packages and exact local CLIP assets need no reinstall or download.

## Fresh CPU setup, if needed by a teammate

Use Python3.12 from a trusted installation. These commands prepare the minimal text/cached-feature environment; do not run training commands merely to demonstrate the app.

```powershell
py -3.12 -m venv .venv-cpu
.\.venv-cpu\Scripts\python.exe -m pip install -r requirements-cpu.txt
.\.venv-cpu\Scripts\python.exe -B baselines/web_demo.py
```

The app requires the project's existing saved classifier artifacts. Live video additionally requires compatible video dependencies, permitted videos and exact locally available CLIP revision `32bd64288804d66eefd0ccbe215aa642df71cc41`. This handover adds no model-weight or media files. See `requirements-video-lock.txt` for the previously tested environment. Private annotation/media integration tests require authorized local fixtures and are not promised to pass in a source-only clone.

## Presentation sequence

1. Present corrected internal CV:112 ads,71 connected groups, main-fusion macro-F1 0.9735. Do not call it unseen-test performance.
2. Open a historical example. **Show stored prediction** reveals a saved output; it does not run a classifier.
3. Run a short text example for genuine saved-model inference. It has no image input and is a functional demonstration only.
4. Optionally start one permitted original video upload. Empty text fields mean image-only inference; manually supplied speech/screen text enables fusion. Automatic ASR/OCR does not run.
5. Explain the architecture while processing. A prior CPU browser test completed within an observed154 seconds; allow several minutes and do not restart pending requests.
6. If delayed, use `/offline` or `research_audit/offline_demo.html` and explicitly call it a stored-results fallback.
7. Close with team-reported manual label verification, unavailable independent agreement and unseen evaluation as future work.

Stored examples/live originals are not new independent evaluation. Scores are not calibrated confidence. The offline HTML remains a preserved historical snapshot; final label-verification wording is in the latest paper/README. Rehearse speaker audio and timing on the actual presentation machine.
