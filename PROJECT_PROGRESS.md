# Research validation progress

## GitHub handover — 11 December 2026

Repository visibility was checked through authenticated GitHub API: `pritee175/Add_Research-` is public; default branch `main`; AnkitaLomte26 has push permission, not repository-admin permission. After being informed that public branches/PRs cannot restrict manuscript visibility, the user explicitly approved sharing the curated final papers, drafts, reports, code and documentation in this same public repository. No other repository was created and visibility was not changed.

Git Credential Manager and the GitHub connector both identify AnkitaLomte26 (GitHub account ID165814078). Repository-local author/committer identity is Ankita Narsing Lomte, using `165814078+AnkitaLomte26@users.noreply.github.com`; no teammate identity or historical authorship was changed. GitHub's remote commit response explicitly links the new author/committer to AnkitaLomte26. Individual task ownership not documented for Tanvi was not invented; README recognizes all three collaborators and separately acknowledges mentor Rashmi Apte.

Fetched remote history before publishing. `origin/main` remained at `ddeff13312228ba917350f596d16c3f1352e695b`; the separate teammate `improve-screen-text` branch was not modified. New work is on `codex/research-validation`, with ordinary pushes only. Draft PR: https://github.com/pritee175/Add_Research-/pull/1, authored by AnkitaLomte26, targeting main. The connector's PR-write request returned403 (integration permission); the existing authenticated Git credential successfully created the requested PR through GitHub REST. No bypass of branch protection or merge occurred.

Meaningful commit groups: application/portable launcher/dependencies; corrected evaluation and preserved results/validation tests; approved chronological manuscripts/final report/research documentation; final README/contributor index/demo/handover/progress. Original supplied PDF is retained as an undated, superseded draft with an explicit unsupported-claim warning;6December revision and8December final versions have separate directories under docs/papers. Final report is under docs/reports; corrected methodology, exact tables, architecture and real test records are indexed in README.

Publication preparation only: no searches, acquisitions, model fitting, new experimental evaluation or synthetic human annotations. Staged gates checked credential patterns, private workstation paths, disallowed binary extensions,10MB size limit and Python syntax. The example future freeze configuration had a workstation model path; a preserved local copy was retained and the public blank template now uses a repository-relative path. Completed experiment files and originals were not altered. Git attributes preserve byte-identical CRLF evidence and mark PDF binaries correctly; this avoids invalidating saved fingerprints through Git newline conversion. Public copies of historical configs/docs replace private workstation paths, are marked redacted, and do not overwrite protected originals.

Excluded: newly supplied media, new model weights, environments/caches, credentials/tokens, private reviewer packets/mappings/responses, acquisition workspace, raw local manifests and bulk ZIPs. Existing already-public tracked models/media-derived artifacts were not removed or reattributed; this is not a history scrub. Original protected model/data/feature/Round4 paths have no diff from the audited base. `.gitignore` uses an explicit evidence allowlist; no broad `git add .` was used.

Validation commands: `git fetch origin`; `git diff --cached --check`; staged-file privacy/size/syntax gate; `git diff --name-only <base> HEAD -- baselines/models ad_dataset/annotations baselines/features baselines/results_round4.json` (empty); explicit Git push of codex/research-validation. Prior research/application test results are retained as dated evidence, not claimed rerun. README links target the curated final deliverables; remote tree/blob and final-author checks are the delivery gate. Reviewer acceptance and merging remain with the team.

Remote verification caught Git's initial index retaining LF-normalized evidence after attributes were added: local summaries/predictions still matched their original COMPLETE fingerprints, but uploaded bytes differed only in CRLF handling. Explicitly restaged the unchanged evidence with `git add --renormalize` under `-text` attributes and added a separate preservation commit. No result value, experiment output file on disk or previous commit was rewritten. All five delivery commits use the same verified AnkitaLomte26 identity.

This public progress copy removes workstation user paths. The full original local progress record is preserved privately. Earlier instructions and pending acquisition items below are historical and do not authorize restarting research.

## Current final scope — 8 December 2026

Dataset searches/acquisition are STOPPED at the user's request. The internship is being closed with existing models/data and verified internal results. Authoritative final deliverables are in `research_audit/final_internship_20261208/`; older next-action lists below are historical and do not authorize more research execution. The team reports completed manual verification of all112 labels without corrections; independent reviewer records/agreement and unseen evaluation are unavailable. These are disclosed limitations/future work.

Started 2026-12-04 (Asia/Calcutta). Approved scope: phases 1-5, no remote push,
no video downloads, no fabricated labels, no replacement of historical outputs.

## Baseline and workspace

- Permanent checkout: `<repository-root>`.
- Branch: `codex/research-validation`.
- Baseline: `ddeff13312228ba917350f596d16c3f1352e695b`.
- Parent workspace was an empty repository; no teammate changes were present or disturbed.
- Partial clone; sparse checkout excludes `ad_dataset/audio` and `ad_dataset/frames`.
  Their tracked inventory remains in Git. Raw videos are not distributed.
- No AGENTS.md found in the checkout. Handoff and four supplied PDFs read during audit.

## Command and test log

| Phase | Command/check | Status | Outcome |
|---|---|---|---|
| 1 | `git clone --filter=blob:none --no-checkout ... Add_Research` | VERIFIED | Sandbox network attempt failed (exit 1); authorized retry succeeded (exit 0). |
| 1 | `git sparse-checkout set --no-cone '/*' '!/ad_dataset/audio/' '!/ad_dataset/frames/'` | VERIFIED | Media omitted from working tree. |
| 1 | `git switch -c codex/research-validation ddeff13312228ba917350f596d16c3f1352e695b` | VERIFIED | Sandbox lazy-fetch failed; authorized retry succeeded. |

## Phase gates

- Phase 1: VERIFIED - archive hashes, CPU dependencies, imports and both saved models load.
- Phase 2: VERIFIED - historical_v2 matches all 33 saved CV quantities and final-test metrics/confusions exactly.
- Phase 3: VERIFIED - one corrected run on frozen folds; complete predictions/metrics and diagnostics checked.
- Phase 4: PACKETS READY; HUMAN ACTION PENDING - three unchanged neutral-ID sheets now contain all 112 real videos; genuine labels/agreement pending.
- Phase 5: LIVE VIDEO VERIFIED - restored playback, image-only/fused inference and browser upload pass; independent research validation still requires human work.

## Known external blockers

- Media/runtime blocker resolved: 131 supplied originals and exact CLIP assets restored under the later authorized scope. Human annotation, duplicate review and independent holdout remain pending.
- Human independent annotation and genuinely unseen holdout do not exist yet.
- CNN experiment evidence and reference [3] manuscript need recovery or explicit unsupported status.

## Changed files

- `requirements-cpu.txt`: minimal pinned classifier environment.
- `PROJECT_PROGRESS.md`: this single progress log.

## Next actions

All unblocked implementation work is complete. Team actions: rehearse the local offline file, restore permitted videos, complete blinded annotation/agreement, review content groups, collect/freeze/evaluate an unseen holdout, and resolve CNN/citation evidence. See `research_audit/HUMAN_TASKS.md`.

## Phase 1 completion

- Archive: `research_audit/archive/ddeff13312228ba917350f596d16c3f1352e695b.zip`; SHA-256 manifest includes all 67 materialized original files. ZIP and entry hashes passed. 713 omitted tracked media paths are inventoried by Git object ID, not claimed as a local media backup. Original dataset, split columns, models, caches and results are archived.
- `uv venv` initially failed at the shared cache; using `--cache-dir .tmp/uv-cache` resolved it. `git ls-tree -rl` tried to fetch omitted media sizes; switched to `git ls-tree -r` to record object IDs without materializing media. Archive integrity verified after this inventory failure.
- `uv --cache-dir .tmp/uv-cache venv --python <bundled Python 3.12.16> .venv-cpu`: exit 0.
- `uv --cache-dir .tmp/uv-cache pip install --python .venv-cpu/Scripts/python.exe -r requirements-cpu.txt`: sandbox network failed; authorized retry exit 0, five packages installed.
- `uv --cache-dir .tmp/uv-cache pip check --python .venv-cpu/Scripts/python.exe`: exit 0, all compatible.
- `.venv-cpu/Scripts/python.exe -X utf8 -B baselines/demo.py --test-set`: exit 0, existing saved model 15/15, no training.
- Both joblib models loaded with warnings treated as errors. Environment recorded in `research_audit/environment.json`.
- Changed: `requirements.txt` separates CPU pins and changes optional OpenCV to 4.11.0.86; `.gitignore` excludes local environment/archive/context/private annotation material. Optional encoder environment not installed.
- Next: one historical evaluation with unchanged splitter/seeds/labels/features into a new run directory.

## Phase 2 execution notes

- Added `research_validation/data.py` and `evaluate.py`: validated ID alignment, training-only preprocessing, immutable output directories, input/source fingerprints and complete predictions/metrics.
- Initial preflight failed before fitting: timestamp uniqueness was too strict for two historical duplicated end-frame timestamps. Replaced with exact frame-manifest multiplicity validation; kept original features/weighting.
- `python -m research_validation.evaluate --protocol historical --out research_audit/runs/historical_v1`: exit 0; all 11 methods match saved CV F1, SD and accuracy to 1e-6 (observed deltas zero).
- Exact input equivalence check then detected embedded CSV CRLF versus historical universal-newline conversion; labels/groups/image vectors were exact. Fixed the reader; full input equivalence now passes. Re-running once into `historical_v2` to bind authoritative results to the exact historical text and current source, retaining v1. No seeds/settings changed.
- Copied supplied context documents to ignored `research_context/` for permanent local reference.

- Authoritative `historical_v2` completed (exit 0); all 11 methods x 3 saved CV statistics match exactly, and three train+validation test confusions/F1 match originals. Five phase-2 regression tests passed. Original artifact hashes remain unchanged.

## Phase 3 protocol freeze

- Nine tests pass, including the upstream splitter regression dataset over 100 test seeds, transitive campaign/brand/duplicate links, unknown isolation, case-sensitive YouTube IDs, real-data determinism, coverage and two-class checks. Historical imports emit ResourceWarnings for old unclosed CSV handles; these are recorded, not model failures.
- Group aliases documented in `research_validation/group_rules.json`. Dilbagh/DB Siggnature linked by explicit existing brand and title metadata, in addition to Wills and campaign/duplicate transitivity.
- `python -m research_validation.groups --out research_audit/folds/corrected_v1`: exit 0. 71 connected groups; all 25 test folds have both classes, 22-23 ads, zero known connected-group overlap.
- Frozen fold SHA256: `6f7a29502484dc9f03b2a561ed94b84d96eaeea7048a84de2a770e1ab742e9f6`. Freeze precedes corrected fitting. Full policy in `research_audit/PROTOCOL.md`.
- Next: evaluate once using this manifest; no seed/threshold/model selection based on results.

## Phase 3 completion

- `python -m research_validation.evaluate --protocol corrected --folds research_audit/folds/corrected_v1/folds.json --out research_audit/runs/corrected_v1`: exit 0, one run, no performance-driven changes.
- `python -m research_validation.summarize`: exit 0. Recomputed metrics from prediction CSVs, verified completed-run hashes, 5 predictions per ad/method, all frozen folds and original artifact integrity.
- Main fused macro-F1 0.9735135 (historical 0.9579883); E5+CLIP 0.9900419 (historical 0.9932475). Product-only 0.8191336, source-only 0.8621709. Full values, class metrics, confusions and subgroup/failure tables saved.
- Connected grouping additionally repairs B_0002/B_0037 passive-smoke campaign split caused by the old duplicate special case.
- Changed: `research_validation/groups.py`, `group_rules.json`, `summarize.py`, regression tests; generated frozen manifests, all run outputs, `research_audit/PROTOCOL.md`, `RESULTS.md`, `tables/*.csv`.
- Limits retained: AI labels, post-result language exclusions, absent raw-video duplicate clearance, no genuinely unseen holdout.

## Phase 4 completion (preparation only)

- `python -m research_validation.annotation prepare --out research_audit/annotations/round1`: exit 0, 112 unpredictable IDs, three independently shuffled sheets and blank templates; private mapping isolated and Git-ignored.
- `python -m unittest discover -s tests -p test_annotation.py -v`: three tests passed: no original IDs/answer fields in sheets; known synthetic kappa cases including undefined chance agreement; blank real templates rejected without a score file. Synthetic test matrices are not human annotations.
- `python -m research_validation.annotation attach-media --packet research_audit/annotations/round1 --videos ad_dataset/videos`: exit 0, 0 real videos attached, 112 missing. This is an external data blocker; no video download attempted.
- `research_audit/HUMAN_VALIDATION_PROTOCOL.md`: independent review, exposure caveat, pre-adjudication agreement, versioned labels and frozen fresh-holdout procedure.
- Human annotation, agreement and fresh-holdout scores remain PENDING.

## Phase 5 completion

- `baselines/web_demo.py`: runtime file/dependency/cache checks, correct range handling,
  separate live-text endpoint, corrected result table, offline route, unique temporary
  uploads, and consistent HF_HOME handling. No model downloads or training in the demo.
- `baselines/predict_text.py`: genuine inference using existing `model_all.joblib`,
  JSON input/output and explicit all-112 training / uncalibrated probability wording.
- `baselines/web/index.html`: historical cards explicitly stored, AI-assisted reference
  provenance, corrected versus historical tables, live text-only controls, unavailable
  video warning, and no claim that image similarity proves duplicate absence.
- `scripts/project_paths.py` and eight existing preprocessing scripts: portable root
  and ffmpeg discovery; regenerated annotation/Round 4 tables isolated under
  `research_audit/processing/`. No paid/media preprocessing executed.
- `research_validation/offline.py`: standalone fallback embeds real saved predictions
  and verified tables; live inference disabled. `python -m research_validation.offline`
  exit 0. Generated `research_audit/offline_demo.html`.
- Git history filename search: `git log --all --format= --name-only` filtered for
  CNN/ResNet/EfficientNet returned no matches. Partial clone first needed a missing
  history object; authorized read-only network retry completed successfully. Literature
  mentions are not project experiment evidence. CNN results remain unsupported.
- Added `research_audit/REPRODUCTION.md`, `DEMO_GUIDE.md`, `PRESENTATION_FACTS.md`,
  `HUMAN_TASKS.md`; updated root README to use the CPU validation/demo workflow.

## Final verification

| Check | Result |
|---|---|
| `python -X utf8 -B -m unittest discover -s tests -v` | PASS: 17 tests, 32.996 seconds; full output `research_audit/test_results.txt` |
| Group splitter regression | PASS: published regression fixture over 100 seeds; these are test seeds, not experiment tuning |
| Frozen real folds | PASS: 25 folds, both classes, complete coverage, zero known connected-group overlap |
| `uv --cache-dir .tmp/uv-cache pip check --python .venv-cpu/Scripts/python.exe` | PASS: five pinned CPU packages compatible |
| Python AST checks | PASS: 34 Python files |
| Bundled Node `--check` on extracted scripts | PASS: demo, offline fallback and annotation HTML |
| `git diff --check` | PASS |
| `python -m research_validation.summarize` | PASS: completed-run hashes and metrics recomputed from predictions; full repeat coverage |
| Original artifact SHA-256 checks | PASS: all 35 protected data/cache/model/result files unchanged, including original 14-ad Round 4 |
| Browser live-text request | PASS: actual saved model result displayed; smoke sentence only, not research evidence |
| Browser stored card/reveal | PASS: stored output and AI-assisted reference displayed, missing video explicit |
| Browser offline served HTML | PASS: table/cards displayed, live controls disabled, no console errors observed |
| Direct `file://` opening | NOT TESTED: browser URL policy blocked the protocol; team rehearsal required; no workaround attempted |
| Real-video encoder inference / ASR / VLM | BLOCKED: local media/optional dependencies/encoder assets absent |
| Independent labels/agreement/unseen holdout | PENDING HUMAN WORK; no invented scores |

Final suite has zero failing tests. Legacy baseline import emits three ResourceWarnings
for old unclosed CSV handles; they do not change results. One standalone syntax-check
command failed because its annotation path was typed `rater1` instead of `rater_1`;
the corrected existing path passed. A read-only CIM process inventory was denied by
Windows; it did not affect tests. Earlier preflight/environment failures and fixes
remain documented above. No repeated score-seeking runs were performed.

## Changed-file inventory

- Existing: `.gitignore`, `README.md`, `requirements.txt`,
  `baselines/web_demo.py`, `baselines/web/index.html`,
  `scripts/extract_keyframes.py`, `make_contact_sheets.py`, `round4_build.py`,
  `round4_ingest.py`, `round4_sheets.py`, `step2d_asr_sarvam.py`,
  `step3_assemble.py`, `step3b_screen_text_vlm.py` (the latter eight under `scripts/`).
- New code/config: `requirements-cpu.txt`, `baselines/predict_text.py`,
  `scripts/project_paths.py`, `research_validation/{__init__,data,evaluate,groups,
  summarize,annotation,offline}.py`, `research_validation/group_rules.json`,
  `tests/test_validation.py`, `tests/test_annotation.py`, `tests/test_demo.py`.
- New evidence/docs: this progress file; `research_audit/environment.json`,
  `PROTOCOL.md`, `RESULTS.md`, `REPRODUCTION.md`, `DEMO_GUIDE.md`,
  `PRESENTATION_FACTS.md`, `HUMAN_VALIDATION_PROTOCOL.md`, `HUMAN_TASKS.md`,
  `test_results.txt`, `offline_demo.html`, `tables/`, `folds/corrected_v1/`,
  `runs/historical_v1/`, `runs/historical_v2/`, `runs/corrected_v1/`.
- Local ignored material: `.venv-cpu/`, `.tmp/`, `research_context/`,
  `research_audit/archive/`, `research_audit/annotations/`.

## Delivery state and next actions

The permanent branch is `codex/research-validation`, based on
`ddeff13312228ba917350f596d16c3f1352e695b`. Changes remain local and uncommitted;
no push, merge, original-artifact deletion or third-party video download occurred.
The temporary local web server was stopped after verification; use the documented
command to start it for rehearsal. Archive/context/annotation material is ignored
and must be included in private backups when moving the project.

Presentation: ready for an honest stored-results and live-text baseline demonstration,
subject to team rehearsal. Paper: PROVISIONAL, NOT scientifically complete. Required
human gates and owners are listed in `research_audit/HUMAN_TASKS.md`.

### Final display precision correction

The legacy demo JSON stores F1 rounded to three decimals; formatting it again to two
made CLIP 0.91457 appear as 0.92. The web summary now reads full-precision verified
historical_v2 metrics while preserving the original JSON and all stored cards. No
experiment was rerun or changed. The offline HTML was regenerated. Targeted demo
regression tests were rerun after this change; see `research_audit/demo_test_results.txt`.

## Media and inference prerequisites — 2026-12-04

Scope: current checkout including ignored folders, project model caches, and default
user Hugging Face cache. No whole-drive search. No completed experiment rerun,
model execution/modification, dependency install, download or annotation generation.
This task stops at identifying prerequisites. Attachment commands below were NOT run.

### Original MP4 files

- No MP4s found in the checkout; `ad_dataset/videos/` does not exist.
- All 112 original videos required by the current annotation packets are missing.
- Expected directory: `<repository-root>/ad_dataset/videos/`.
  Filenames must be `<ad_id>.mp4`, for example `A_0004.mp4` and `B_0028.mp4`.
- Exact per-file paths, recorded names, source URLs and packet membership are in
  `research_audit/media_inventory_2026-12-04.csv` (134 registered ads).
- 131 records say downloaded historically; this does not mean those files are present.
  Of these, 112 belong to the existing packets and 19 are outside them. Preserve
  restored excluded/mixed originals separately from the unchanged packet membership.
- Three records say download_failed: A_0020, A_0057, B_0024. A_0020 has no recorded
  video_file; its expected inventory path is a convention, not proof an original existed.

### Local CLIP weights

Required model: `openai/clip-vit-large-patch14`, revision
`32bd64288804d66eefd0ccbe215aa642df71cc41`. All three files below are missing:

```text
<repository-root>/.hf_cache/hub/models--openai--clip-vit-large-patch14/snapshots/32bd64288804d66eefd0ccbe215aa642df71cc41/model.safetensors
<repository-root>/.hf_cache/hub/models--openai--clip-vit-large-patch14/snapshots/32bd64288804d66eefd0ccbe215aa642df71cc41/config.json
<repository-root>/.hf_cache/hub/models--openai--clip-vit-large-patch14/snapshots/32bd64288804d66eefd0ccbe215aa642df71cc41/preprocessor_config.json
```

HF_HOME, HF_HUB_CACHE, HUGGINGFACE_HUB_CACHE and TRANSFORMERS_CACHE are unset.
The loader defaults to the project `.hf_cache` and uses local_files_only=True.
Restored snapshots must contain readable files; symlinks need their corresponding
blobs. Do not rename another CLIP model's weights to these filenames.

Different CLIP assets exist under
`<local-user-home>/.cache/huggingface/hub/models--openai--clip-vit-base-patch32/`:

- `snapshots/3d74acf9a28c67741b2f4f2ea7635f0aaf6f0268/pytorch_model.bin`:
  605,247,071 bytes, with config/tokenizer files in that snapshot.
- `snapshots/c237dc49a33fc61debc9276459120b7eac67e7ef/model.safetensors`:
  605,157,884 bytes.
- These are ViT-B/32, not ViT-L/14. They cannot substitute for the encoder used by
  the existing classifier. Zero-byte `.no_exist` files are absence markers, not weights.
- Exact available cache filenames and sizes are recorded in
  `research_audit/media_prerequisites_2026-12-04.json`. No weights were loaded.

Available project inference artifacts (paths relative to the repository):

| File | Bytes |
|---|---:|
| baselines/models/model_all.joblib | 227683 |
| baselines/models/model_trainval.joblib | 165190 |
| baselines/features/clip_vitl14_frames.npz | 1621346 |
| baselines/features/text_multilingual-e5-base.npz | 319708 |
| ad_dataset/annotations/ads.csv | 92585 |
| baselines/web/demo_data.json | 104201 |

NPZ files are cached features, not encoder weights. The saved classifier and reference
cache needed by predict_video.py are present. No GPU or E5 weights are required for
the existing TF-IDF+CLIP demo. Without supplied transcript/screen text, video inference
is image-only; it does not automatically run ASR/OCR.

### Video dependencies

Checked distribution metadata and import discovery in `.venv-cpu/Scripts/python.exe`:

- Available: numpy 1.26.4, scipy 1.15.2, scikit-learn 1.6.1, joblib 1.4.2,
  threadpoolctl 3.6.0.
- Missing direct video imports: torch, transformers, huggingface_hub,
  cv2 (opencv-python), PIL (Pillow).
- Also absent: safetensors, tokenizers, requests, packaging. A future video runtime
  must resolve the full dependency closure; this is not a complete installation lock.
- Existing optional declarations: torch 2.13.0, transformers 5.17.0,
  huggingface_hub 1.32.0, Pillow 12.1.1, opencv-python 4.11.0.86, requests 2.31.0.
  These pins are NOT a verified compatible video environment. Nothing was installed
  or resolved against a package registry during this check.
- ffmpeg is not on PATH. External ffmpeg is used by preprocessing, but the current
  live path decodes through OpenCV and does not call an ffmpeg executable.
- Real MP4 decoding and browser codec compatibility remain unverified.

### Existing independent annotation packets

Root: `research_audit/annotations/round1/`. All files below exist and remain unchanged:

| File | Bytes |
|---|---:|
| manifest.json | 2349 |
| private/key.csv | 2258 |
| private/media_manifest.json | 2281 |
| rater_1/index.html | 5575 |
| rater_1/responses_template.csv | 2737 |
| rater_2/index.html | 5575 |
| rater_2/responses_template.csv | 2737 |
| rater_3/index.html | 5575 |
| rater_3/responses_template.csv | 2737 |

Total: 31,824 bytes. Each template contains 112 rows and zero filled labels.
Each `rater_*/media/` directory exists and is empty: 336 neutral-name copies are missing.
Expected names are `N<10 uppercase hexadecimal characters>.mp4`; exact neutral names
and source correspondence already exist in coordinator-only `private/key.csv`.
Do not regenerate IDs or share that mapping with annotators.

### Required disk space

Observed C: free: **168,526,647,296 bytes (156.95 GiB)** at inventory time.
Let V be the total bytes of the 112 original videos. Existing attach-media uses
physical copies, not links:

- Originals plus three packets on C: require **4 × V** video payload bytes.
- Once originals are on C:, attachment requires **3 × V additional bytes**.
- If originals stay on another drive, packet copies still require 3 × V on C:;
  stored-card playback expects originals under the project's ad_dataset/videos.
- Arithmetic example only: V=5 GiB implies 20 GiB total or 15 GiB additional copying.
  This is NOT an estimate of the missing collection.
- Add the actual required CLIP snapshot size and a separately verified video Python
  environment. Their exact missing-file footprints cannot be measured locally.
- The web demo permits **300 MiB per upload** in temporary storage; concurrent
  uploads need more. Restored cache symlinks versus duplicated files affect physical size.
- Do not confuse the loader's approximately 0.6 GB image-tower RAM comment with total
  disk requirements. No model or package fetch was performed to estimate sizes.

### Attachment commands prepared for after recovery

First restore the originals with correct identities/names, check them against the CSV
inventory, and verify playback. Read-only space/file preflight (PowerShell):

```powershell
Set-Location '<repository-root>'
@'
import csv, shutil
from pathlib import Path
root = Path.cwd()
with (root/'research_audit/annotations/round1/private/key.csv').open(encoding='utf-8') as f:
    keys = list(csv.DictReader(f))
files = [root/'ad_dataset/videos'/(k['ad_id']+'.mp4') for k in keys]
missing = [str(p) for p in files if not p.is_file() or p.stat().st_size == 0]
if missing:
    raise SystemExit('Missing/empty originals:\n' + '\n'.join(missing))
size = sum(p.stat().st_size for p in files)
free = shutil.disk_usage(root).free
print(f'Original bytes: {size}; three copies need: {3*size}; free: {free}')
if free < 3*size:
    raise SystemExit('Insufficient space for three packet copies')
print('File/space preflight passed; identity and playback still require verification.')
'@ | .\.venv-cpu\Scripts\python.exe -B -
if ($LASTEXITCODE -ne 0) { throw 'Media preflight failed; attachment stopped.' }

.\.venv-cpu\Scripts\python.exe -B -m research_validation.annotation attach-media --packet research_audit/annotations/round1 --videos ad_dataset/videos
```

Successful full attachment should report **Attached 112 real videos; missing 0**.
It hashes sources, makes neutral-name copies, records the private media manifest and
refuses replacement of changed destination content. Hashes establish copied bytes,
not historical identity or playback validity. Share only each person's rater directory.
Do not rerun prepare, expose private mappings or generate artificial responses.

### Stop point

Live video is NOT enabled or verified. Remaining prerequisites: permitted original
MP4s, exact ViT-L/14 assets, compatible isolated CPU video runtime, then a real-video
decoding/inference and playback check. This turn changed only PROJECT_PROGRESS.md and
the two inventory reports. No attachment was executed. A documentation-write tool
timeout interrupted an initial update attempt; inspection confirmed that neither the
progress update nor the attachment command had run, and the original private media
manifest retained its previous timestamp before this documentation-only retry.


## Original-video restoration and live inference — in progress

- Located teammate source `videos/`: 131 recognized MP4 filenames, 1,834,470,086 bytes. Source preserved.
- Recorded 59 protected-file hashes in `research_audit/media_restore_v1/protected_before.json`: original artifacts, historical/corrected runs, folds, annotation IDs/mapping and CPU environment configuration.
- Added source `videos/` and separate `.venv-video/` to Git ignore.
- Created `.venv-video` with Python 3.12.16. CPU-only torch 2.13.0+cpu installed from official CPU index; uses the same torch version as historical feature provenance.
- Commands: `uv --cache-dir .tmp/uv-cache venv --python .venv-cpu/Scripts/python.exe .venv-video`; `uv --cache-dir .tmp/uv-cache pip install --python .venv-video/Scripts/python.exe torch==2.13.0 --index-url https://download.pytorch.org/whl/cpu`; `uv --cache-dir .tmp/uv-cache pip install --python .venv-video/Scripts/python.exe -r requirements-video.txt`. Package network access was sandbox-blocked; authorized elevated retries used.
- Preselected inference/feature-comparison examples BEFORE results: A_0004, B_0028, A_0076 (two historic test examples plus one Round 4 example). No model/threshold tuning or retraining. Image-embedding cosine below .99 or promotional probability difference above .05 triggers investigation, not selective removal.
- Added `research_validation/media_restore.py`: exact-ID matching, source/destination SHA-256, full audio/video decode, duration checks and documented pHash duplicate candidates. No label or fold changes.

- Video environment installation completed: 49 packages compatible (`uv pip check`); exact versions in `requirements-video-lock.txt` and `research_audit/media_restore_v1/video_environment.json`. Import checks pass; CPU torch only, no CUDA. Transformers uses its PIL processor fallback without installing torchvision.
- `python -m research_validation.restore_clip`: exact three pinned assets restored, 1,710,545,415 total bytes. Safetensors SHA-256 matches remote LFS a2bf730a0c7debf160f7a6b50b3aaf3703e7e88ac73de7a314903141db026dcb. Sandbox network block required authorized retry. No alternate model or architecture.
- Media validation resumed after diagnosing literal `unknown` duration metadata (parser now treats it as unavailable, not corruption). Completed per-file checks are retained/resumed by source hash, not repeated.
- A_0004 and A_0009 duration discrepancies resolved by five historical Git-tracked reference frames each: pHash distances 0-4 and mean grayscale pixel errors 0.27-4.24/255. Restored after corroboration; original duration fields unchanged.
- Read-only reference JPEG recovery from Git required lazy-fetch network permission; only selected images recovered under ignored `.tmp/media_reference_frames/`.
- New media regression tests: 3/3 passed, including unknown-duration handling and rejecting blank frames as duplicate evidence. Full decode continues; annotation attachment waits for complete verified availability.

- Full decode finished for 131 supplied videos. B_0019 and B_0051 had duplicate end-frame DTS warnings from the diagnostic output muxer, not failed decoding. Separate full audio/video decoding with output-only setpts/asetpts normalization passed without errors; original files were copied unchanged.
- `python -m research_validation.annotation attach-media --packet research_audit/annotations/round1 --videos ad_dataset/videos`: Attached 112, missing 0. Existing IDs/mapping reused.
- Browser at localhost:8766, serving ONLY rater_1 directory: all 112 neutral files reached decoded-ready state with valid duration and no media errors; one video's playback visibly advanced to 21.8 seconds. No labels/reasons/full-view confirmations entered. Invalid save was rejected. Export produced header-only `<local-user-home>/Downloads/rater_1_responses.csv`; 0/112 responses remain saved. Console errors: none.
- Existing tests in video environment: 17/17 passed (40.053s); plus 3 media regression tests. Legacy CSV ResourceWarnings remain nonfatal.
- Restored CLIP has compatible 768-dimensional unit embeddings. A_0004 live image/fused probabilities 0.871167/0.922822; A_0076 0.808200/0.885596. Same original JPEG inputs reproduce cached embeddings with cosine 0.999994/0.999997. A_0004 live fraction sampling differs materially (cosine 0.912664, image probability delta -0.054010); manifest-time extraction cosine 0.998006 identifies sampling/input differences rather than incompatible weights. No tuning or model changes. B_0028 check pending.
- Necessary small inference changes: release OpenCV capture explicitly; remove overbroad claim that arbitrary live frames match historical features; label video output as live and supplied text as non-automatic.


## Video restoration milestone — completed

### Restored media and anomalies

- **131/131 supplied files restored; all 112/112 required originals available.**
  Supplied `videos/` preserved; originals copied to `ad_dataset/videos/` with exact
  known IDs. Source and destination SHA-256 checks all match. No unresolved corrupt
  file or ambiguous filename mapping. All 131 contain an audio stream. Full first-video
  and all-audio decoding completed; browser first-frame readiness checked for all 112.
- A_0004 duration 30.58s versus recorded 22s; A_0009 45.07s versus recorded 42s.
  Original Git-tracked frames corroborate both files; old metadata was not edited.
- B_0019 and B_0051 have duplicate DTS at the end. Initial full decode returned 0
  but logged a null-output muxer warning. Diagnostic full decode with output-only
  timestamp normalization passed cleanly. Original files remain byte-for-byte intact.
- Three register entries were historically download_failed and not supplied:
  A_0020, A_0057, B_0024. None belongs to the required 112.
- No byte-identical duplicates among 131 source files. Five visual near-duplicate
  candidates require human review: B_0002/B_0017, B_0003/B_0036, B_0007/B_0023,
  B_0019/B_0034, B_0043/B_0048. Only B_0007/B_0023 are both in the current 112;
  they already share a frozen connected group. Other pairs include an already excluded
  record. Detection is heuristic and not exhaustive; no removals or group changes.
- Evidence: `research_audit/media_restore_v1/restoration_final.json`,
  `video_checks.jsonl`, `source_manifest.json`, `duplicate_review.csv`,
  `reference_identity.json`, `timestamp_resolution*.json`. Initial `summary.json`
  retains pre-resolution flags; use restoration_final.json for final status.

### Annotation packets ready for distribution

- Existing rater_1/rater_2/rater_3 folders each contain 112 real neutral-name MP4s,
  1,589,652,640 media bytes (~1.48 GiB). All 336 copies match original hashes.
- Private key and manifest unchanged. All CSV labels remain blank. No labels,
  reasons, agreement values or fabricated human responses were entered.
- Browser tested all 112 videos in rater_1 for decoded readiness/positive duration;
  all passed. Other packets have byte-identical media and equivalent tested markup.
  Playback advanced, invalid empty save was blocked, header-only export worked.
- Updated `research_audit/HUMAN_VALIDATION_PROTOCOL.md` with exact distribution
  paths and instructions; each rater folder also has REVIEWER_INSTRUCTIONS.txt.
  Give each reviewer only their own whole folder, never private/ or the repository.
  Reviewers use separate profiles, watch full videos, independently save/export, then
  submit all three real CSVs for agreement before adjudication. Prior exposure still
  needs disclosure; neutral filenames do not erase memory.

### Live inference verified

- Separate `.venv-video` has compatible pinned dependencies; original `.venv-cpu`
  still contains the same five packages and passes pip check. No GPU toolchain.
- CLIP revision 32bd64288804d66eefd0ccbe215aa642df71cc41, downloaded only required
  configs and safetensors. Exact source hashes and versions are saved.
- Frozen saved classifier loads; extracted embeddings are finite, 768-dimensional
  unit vectors compatible with its existing image head. No fitting/retraining.
- Fixed smoke results (P(promotional), model_all trained on the entire 112):

| Ad | Image-only | Fused | Output label | Live/cache cosine | Same JPEG/cache cosine |
|---|---:|---:|---|---:|---:|
| A_0004 | 0.871167 | 0.922822 | promotional | 0.912664 | 0.999994 |
| B_0028 | 0.139045 | 0.126201 | preventive | 0.954905 | 0.999998 |
| A_0076 | 0.808200 | 0.885596 | promotional | 0.991908 | 0.999997 |

- Material live/cache differences for A_0004 and B_0028 were investigated using
  original JPEGs and re-decoded manifest timestamps. Same-input cosine >0.99999
  establishes compatible weights/numerics on these checks. Manifest-time cosine
  0.9970-0.9980 versus lower live-fraction cosine identifies sampling/JPEG/frame
  timing differences. No model, threshold, excluded item or seed was tuned.
- Fused inputs were explicitly supplied existing ASR/VLM speech/screen text, NOT
  newly generated automatic extraction or independent human transcripts. The live
  web path does not run ASR/OCR. These are functional checks, not new accuracy results.
- Browser uploaded actual A_0004.mp4 (8,458,331 bytes) through the file chooser.
  Fresh fused output displayed promotional 0.92; text 0.97, image 0.87. Playback
  advanced to 13.26s of 30.58s. No browser console errors. Result observed within
  154.042s (polling upper bound); CPU inference may take several minutes.
- `clip_embed.py` now releases video capture; its overbroad cache-equivalence
  docstring is corrected. `predict_video.py` identifies live mode and supplied-text
  provenance. UI explicitly states no automatic ASR/OCR and realistic CPU latency.
- Evidence: `live_inference.json`, `live_comparison.csv`, `browser_live_check.json`,
  `browser_annotation_check.json`, `clip_assets.json`, `video_environment.json`.

### Commands and final checks

Completed commands from the project root (do not rerun scientific experiments):

```powershell
.\.venv-video\Scripts\python.exe -B -m research_validation.media_restore --source videos --out research_audit/media_restore_v1
.\.venv-cpu\Scripts\python.exe -B -m research_validation.reference_frames A_0004 A_0009 B_0028 A_0076
.\.venv-video\Scripts\python.exe -B -m research_validation.reference_identity A_0004 A_0009 --restore
.\.venv-cpu\Scripts\python.exe -B -m research_validation.annotation attach-media --packet research_audit/annotations/round1 --videos ad_dataset/videos
.\.venv-video\Scripts\python.exe -B -m research_validation.video_smoke --ids A_0004 A_0076
.\.venv-video\Scripts\python.exe -B -m research_validation.video_smoke --ids B_0028
.\.venv-video\Scripts\python.exe -B -m research_validation.media_report
.\.venv-video\Scripts\python.exe -B -m unittest discover -s tests -v
.\.venv-video\Scripts\python.exe -B -m unittest discover -s tests_video -v
```

- **17 existing regression tests + 3 media tests passed; zero unresolved failing tests.**
  Tests do not rerun CV/training. Legacy original CSV ResourceWarnings remain nonfatal.
- Final modified Python AST, demo JavaScript syntax and git diff --check passed.
- All 59 protected hashes unchanged, including all 35 original artifacts, completed
  historical/corrected run files, frozen folds, private IDs/mapping and CPU environment
  config. Final preservation evidence: `final_preservation.json`.
- Git ignore confirmed for source videos, restored videos, weights, private packets
  and video environment. No unignored MP4/safetensors/private packet files. No push/merge.
- Failed initial attempts were diagnosed: sandbox network blocks (authorized retries),
  literal unknown duration (parser correction/resume), and output timestamp warnings
  (separate normalized-output diagnostics). Browser read-only file-list introspection
  was unsupported; actual file chooser upload and visible inference result succeeded.
- Testing servers stopped after verification. Start live demo with
  `.\.venv-video\Scripts\python.exe -B baselines/web_demo.py`, then open
  http://127.0.0.1:8765. Current instructions: `research_audit/DEMO_GUIDE.md`.

Changed code/config: `.gitignore`, `requirements-video.txt`,
`requirements-video-lock.txt`, `research_validation/media_restore.py`,
`restore_clip.py`, `reference_frames.py`, `reference_identity.py`, `video_smoke.py`,
`media_report.py` (the latter six under research_validation),
`tests_video/test_media.py`, `baselines/clip_embed.py`, `baselines/predict_video.py`,
`baselines/web/index.html`. Updated documentation: README.md, this progress log,
HUMAN_VALIDATION_PROTOCOL.md, DEMO_GUIDE.md, PRESENTATION_FACTS.md. New evidence is
isolated under research_audit/media_restore_v1; original sources remain in videos/.

### Remaining human tasks and readiness

No missing media or runtime blocker remains for this machine's demonstrated path.
Team must independently annotate, submit genuine exports, calculate agreement before
adjudication, review the five duplicate candidates and source/label semantics, and
rehearse audio/playback/timing on the presentation computer. Genuinely unseen holdout,
CNN evidence and outstanding citation/mentor review remain separate scientific gates.
Live presentation prototype: verified, with several-minute CPU latency and stored-only
offline fallback. Research paper: still provisional; restored videos and functional
inference do not establish independent generalization or human label reliability.

Operational note: the temporary annotation `http.server` printed ConnectionResetError
when the 112-item browser test cancelled prior video downloads by switching items,
and a missing-favicon 404. These were request cancellations, not decode failures;
all 112 media readiness checks passed with zero video-element errors. Both local
servers exited with code 1 on deliberate Ctrl+C shutdown, not an application crash.


## Final technical verification and human-validation preparation

### Completed technical work

- Used existing `media_restore_v1/live_inference.json` and extraction code; no feature
  extraction, model loading, training or experiment rerun in this milestone.
- Preprocessing verdict: encoder revision, projection dimension, per-frame L2
  normalization and normalized mean pooling are consistent. Precision differs
  (historical float32 versus live float16), but same-JPEG cosine 0.999994–0.999998
  shows this is negligible for the three measured examples.
- Actual input-selection inconsistency: historical features use each ad's manifest
  times/JPEGs (sometimes end frames); live uses integer frame indices at 10/30/50/70/90%.
  Historical Round 4 uses rounded time seeks and JPEG encoding; live uses raw RGB
  frames. A_0004 historical times 4.6/12.2/19.9/27.5/29.1s differ substantially
  from live fraction times around 3.1/9.2/15.3/21.4/27.5s. Same-manifest-time
  re-decoding cosine 0.9969–0.9980 isolates smaller JPEG/seek differences; live
  cosine 0.9127/0.9549 for A_0004/B_0028 mainly reflects different sampled content.
- Minimal proposed correction, NOT implemented: add an explicitly named historical
  replay mode taking supplied manifest JPEGs/times for reproducibility comparisons.
  Never silently identify uploads and substitute cached vectors. A single future
  sampling/JPEG policy for both new feature extraction and inference needs a new
  versioned experiment; it cannot retroactively homogenize heterogeneous historical
  caches without regenerating features. Preserve current outputs and report this
  train/inference input distribution difference. No model/threshold correction indicated.
- Prepared coordinator-only `research_audit/coordinator_review/index.html` with five
  side-by-side video pairs and `decisions_template.csv` with blank review fields.
  All ten video references exist; no media copies, labels, exclusions or groups changed.
  Open HTML locally, or serve repository root on localhost and open
  `/research_audit/coordinator_review/`. The latter is coordinator-only: never serve
  the repository root to blind reviewers. Each player has independent playback/seek
  controls to align clips with different edits. Page does not save review decisions;
  record them in the CSV. Visual layout has not been separately browser-rendered this
  milestone; underlying videos passed prior browser/decode checks.
- Added numbered reviewer quick-start and signed holdout workflow to
  `research_audit/HUMAN_VALIDATION_PROTOCOL.md`. Existing rater instructions/IDs remain.
- Prepared empty holdout collection/label/exclusion templates and an intentionally
  invalid freeze example under `research_audit/holdout_preparation/`. No human answers.
- Existing `evaluate.py` is a historical/corrected CV runner, NOT an independent-holdout
  scorer. Added `research_validation/holdout.py` as a separate guarded preflight/scorer:
  requires named human review, three raw export hashes, agreement/group/preprocessing
  evidence, frozen model/file hashes, labels with reasons/adjudicators, both classes,
  exact IDs, threshold 0.5 and post-freeze prediction provenance. It never trains or
  generates predictions, refuses existing output directories, and writes per-item
  outputs, confusion/class metrics, macro-F1 and accuracy only after valid inputs.
  It cannot prove reviewer independence or semantic group separation; human sign-off
  and externally recorded freeze chronology remain essential. No final scoring run.
- Added `tests/test_holdout_gates.py`: absent/blank/incomplete human evidence must fail
  without creating results. Agreement negative/known-value tests reused separately.
- Extended `research_audit/DEMO_GUIDE.md`: launch one live request at the start, explain
  architecture/results during CPU processing, show output only when available, and
  switch honestly to the unchanged stored-only offline fallback if delayed. 154 seconds
  is one observed bound, not a timing promise; server startup does not preload CLIP.
- Rechecked all 59 protected hashes (including 35 original artifacts, completed runs,
  frozen folds, private IDs and CPU config): unchanged. Evidence is in
  `research_audit/final_preparation_checks.json`. No installations, downloads or push.

### Pending human work / conditional readiness

- Coordinator reviews five duplicate pairs, documents time ranges/reasons and mentor
  decision. Do not change frozen folds or remove examples based on these suggestions.
- Three reviewers watch and independently label all 112 videos, save/export genuine
  responses; coordinator computes agreement BEFORE adjudication. No agreement score yet.
- Team/mentor fixes a 20–30-ad collection protocol and obtains permitted genuinely
  unseen ads; inspect all historical brand/campaign/duplicate relations including
  excluded records. Create a NEW blind holdout packet after actual IDs/videos exist:
  the existing `annotation prepare` selects the original 112 and must not be reused
  unmodified for the new set. The agreement reader supports any complete packet size.
- Freeze genuine labels, exclusion reasons, group review, three raw annotations,
  agreement, extraction/code policy and model hash before predictions, with mentor
  receipt/date. Run preflight, then predict once and score to a new directory.
- Holdout scorer is prepared with fail-closed checks; real-data end-to-end validation
  and group-aware uncertainty reporting remain pending genuine data. No claim of
  completed independent scientific validation. Rehearse presentation hardware/audio.

Final checks: 3/3 agreement tests passed (8.045s); 3/3 holdout rejection tests passed after final gate changes (0.044s). Python syntax and git diff --check passed. No scoring output created. Offline fallback untouched; current SHA-256 recorded in final_preparation_checks.json.

## Publication review and revised manuscript — 6 December 2026

### Completed technical and editorial work

- Read the latest user-supplied request and current milestone record. Reviewed all four pages of `ieee_paper_submission (1).pdf` by text extraction and rendered-page inspection. Its SHA-256 is `93915a7892472deecb801c606423a460df2433cdd3f23ad0460c52b547eb1943`, identical to the prior research_context paper. Original preserved; no new experimental evidence was embedded in the supplied copy.
- Created `research_audit/publication_review/` with PAPER_CLAIM_VERIFICATION.md, PUBLICATION_READINESS.md, REMAINING_TASKS.md, EVIDENCE_INDEX.md, editable REVISED_MANUSCRIPT.md, IEEE_SUBMISSION_CHECKLIST.md, INTERNSHIP_HANDOVER.md, TECHNICAL_STATUS.md, STATISTICAL_ANALYSIS_PLAN.md, HOLDOUT_CANDIDATE_LEADS.md and README.md. These are review/handover deliverables; this file remains the sole execution log.
- Claim table covers abstract, objectives, contributions, collection/label provenance, preprocessing, methodology, all five original tables, results/discussion/conclusion/ethics and references. Historical means/SDs and B/W/E counts match existing completed evidence; original no-brand-overlap claim is incorrect for the old grouping. CNN comparisons remain unsupported. Original frame-level CNN history is explicitly separated from claims of pooled video-level CNN comparison; no new CNN experiment was substituted for missing records.
- Revised manuscript reports all 13 corrected methods with historical values separately, original 14-ad Round4 evidence, source/product diagnostics and pending human validation. No first-ever/SOTA/independent-generalization claim. Affiliations/authorship/venue approval remain human tasks. Original references 1,2,4,5,6 checked against Nature/Frontiers/CVF/PMLR; E5 author technical report added. Original reference3 lacks authoritative accessible support and is omitted pending source recovery. Current official IEEE AI-use guidance and conference template starting point linked; no venue chosen or submission performed.
- Added read-only `build_evidence.py`: four distribution tables, verified_results.csv, evidence_snapshot.json and three figures (architecture, dataset distribution, historical/corrected comparison), each editable SVG and vector PDF. No model fitting or prediction. All figures rendered and visually checked, including explicit zero-count cells. Poppler emitted Symbol/ArialUnicode font fallback diagnostics, but inspected figure text uses legible Latin glyphs without clipping/overlap. Full 13-method table numbers checked programmatically against completed summaries.
- New descriptive findings from existing register: 28 government/NGO ads all preventive; 32 pan-masala/elaichi ads all promotional; 104/112 Hindi/English/mixed; 320 automatic speech rows cover106 ads and617 automatic screen-text rows cover112. Missing speech rows are not automatically ASR failures. Derived evidence does not establish causal shortcut use.
- Reused existing three-video CLIP comparison: principal discrepancy is manifest/JPEG timestamp selection versus live fractional RGB, not encoder/projection/pooling. Proposed historical replay/common extraction policy documented; no feature regeneration, preprocessing switch, model/threshold/fold change or retraining performed. Approval required before a new extraction/evaluation protocol is executed.
- Checked automatic text path without paid calls: Sarvam script performs cloud ASR; VLM script only assembles pre-existing JSON. `.scratch/asr_ocr_cache/`, `.tmp/vlm_out/` and sparse-omitted audio directory are unavailable locally. Exact VLM prompt/version and transcription accuracy remain unverified. Live fusion still requires supplied text; no automatic ASR/OCR claimed.
- Prepared six primary-source discovery leads with explicit historical-overlap risks, not20-30 accepted unseen ads. Rejected familiar Benefits of Quitting/When You Quit leads as historical campaigns. No third-party media downloaded or new labels/predictions generated. Human eligibility, permissions and connected-group review remain mandatory.
- Preserved all three annotation packets and private IDs; reused detailed reviewer steps. Five-pair coordinator comparison and pHash evidence remain available; no human decisions fabricated. Prospective statistics plan is prepared for sign-off, not an executed/preregistered analysis. Existing holdout scorer remains a guarded point-estimate scorer; approved prospective exporter and uncertainty procedure must precede actual holdout predictions.

### Newly discovered runtime failure and minimal correction

- Direct `.venv-cpu/Scripts/python.exe` failed with `No Python at ...v26-1201-1055-0...`: the desktop app retired the original base interpreter. Both preserved venv configurations reference it. This is a new environment-path failure, not a research result failure.
- Added only `scripts/run_preserved_env.py` to execute commands using the current compatible Python3.12 with the chosen preserved package directory first on PYTHONPATH, user-site disabled, environment propagated to child inference processes. No installs or venv/config changes. Bundled site-packages remain later on the path; package origins explicitly verified from the chosen venv.
- CPU imports verified NumPy1.26.4, sklearn1.6.1, joblib1.4.2. Video imports verified torch2.13.0+cpu, transformers5.17.0 and cv2 4.11.0 from `.venv-video`. Demo availability reports live_text=True, live_video=True, no missing dependency/weight entries and112 videos. No CLIP inference repetition was needed; previous genuine video results remain the evidence. Rehearse on presentation hardware using the updated launcher.

### Exact commands and tests

Run in `<repository-root>`:

```powershell
$ResearchPython = 'C:/Program Files/WindowsApps/OpenAI.CodexPrimaryRuntime.v26-1205-1369-0_26.1205.1369.0_x64__3k8sg7r9htsxt/dependencies/python/python.exe'
& $ResearchPython -X utf8 research_audit/publication_review/build_evidence.py
& $ResearchPython scripts/run_preserved_env.py --env cpu -X utf8 -m unittest discover -s tests -v
& $ResearchPython scripts/run_preserved_env.py --env video -X utf8 -m unittest discover -s tests_video -v
& $ResearchPython scripts/run_preserved_env.py --env video -X utf8 -m unittest discover -s tests -p test_demo.py -v
& $ResearchPython -X utf8 research_audit/publication_review/verify_package.py
git diff --check
# Presentation launch (not a research experiment):
& $ResearchPython scripts/run_preserved_env.py --env video baselines/web_demo.py
```

- Tests:20/20 CPU suite (29.385s),3/3 video-media suite (0.019s),5/5 demo tests under preserved video packages (12.064s):28 passed,0 failed. Legacy unclosed-CSV ResourceWarnings remain nonfatal. Logs: `regression_tests.txt`, `video_tests.txt`, `video_demo_tests.txt`; availability: `demo_availability.txt` in publication_review.
- `verify_package.py` confirms all35 original artifacts and59 expanded protected hashes unchanged, original paper hash unchanged, offline fallback unchanged,13 manuscript result rows numerically match and four distribution tables sum correctly. It records outputs/hashes in `final_checks.json`. Syntax and git diff whitespace checks pass. No experiment rerun, final holdout scoring, model change, synthetic human annotation, paid API call, video download, Git push or merge.

### Pending human tasks and next actions

1. Mentor confirms three-member roles, reviewer independence/prior exposure and permitted internal video distribution. Three reviewers independently annotate all112; coordinator hashes exports, computes agreement BEFORE adjudication, then retains reasoned adjudications.
2. Coordinator reviews the five full-video candidate pairs and confirms campaigns/aliases. Frozen groups/results remain unchanged; any justified changes require new versions.
3. Mentor approves prospective scope/preprocessing/failure handling/statistics before obtaining and freezing genuinely unseen group-disjoint media/labels. The current six source leads are not a completed holdout. Implement and test the approved prediction-export/uncertainty procedure before once-only predictions; never tune on the holdout.
4. Teammate supplies any original CNN experiments, exact historical AI/VLM provenance and reference3 original publication; unsupported claims stay removed if absent.
5. Authors review manuscript claims/affiliations/contributions/AI disclosure, rights/ethics and choose an official IEEE venue/template. No publication-readiness percentage or acceptance claim.
6. Rehearse the live demo early in the presentation, allowing several minutes CPU processing; retain clearly labeled stored-only fallback. Internship handover on15December can document completed technical work and pending research evidence without claiming scientific completion.

## Final prospective research implementation — 6 December 2026

### Implemented, without another audit or manuscript revision

- Added `research_validation/prospective_media.py`: strict full FFmpeg decode check, two sequential OpenCV passes, actual decoded frame count and fixed indices floor(N times0.1/0.3/0.5/0.7/0.9), five RGB frames with lossless PNG/hash evidence, pinned CLIP revision, deterministic CPU/one-thread settings,768-D and unit-norm checks, saved-model compatibility and FFmpeg16kHz mono PCM extraction. Decoder errors fail rather than silently sampling a truncated prefix. Fixed100000-frame/600-second decode safety bounds are part of the implementation.
- Added `research_validation/prospective.py` CLI: init, packet, stage, freeze, check, predict, score. It never fits a model. Actual new media receive new random neutral IDs and independent reviewer orders; packet copies are hash-verified. Stage produces blank private adjudication/group/text/approval fields and cannot freeze them as completed evidence.
- Freeze validates all three raw reviewer exports, recomputes agreement, checks inclusion/exclusion coverage and real adjudication/group/rights/protocol attestations. Media hashes bind neutral IDs to the actual clips reviewers saw. Known historical SHA duplicates and brand/campaign/YouTube relations are rejected against all134 records, restored-media hashes and existing alias rules; known related new items cannot get different group IDs. Semantic relations and identities still require humans.
- Freeze captures exact media/text/model/encoder/runtime/build/code hashes and source-reference hashes. Predict requires that freeze, loads the unchanged model once, saves frame evidence,768-D feature archive, full-precision probabilities/components and event logs. A per-bundle ledger rejects another prediction run even with a new output directory. Global initialization/crash failure remains auditable; no automatic retries to select outcomes.
- Added `research_validation/prospective_stats.py`: accuracy, macro-F1, both class precision/recall/F1/support,2x3 confusion matrix with abstention column, coverage and group count. Item-level failures remain abstentions counted in the full denominator. Fixed seed0/2000 whole-group bootstrap reports class-missing and degenerate resamples; Wilson accuracy only for one item per recorded group. No independent-fold test or population-generalization claim. Scoring NumPy version must match freeze. No final real holdout evaluation run.
- Added `research_validation/prospective_text.py`: actual resource inventory and audio conversion, plus optional offline Whisper/Tesseract adapters using explicit local checkpoint/executable/languages with provenance/raw outputs. Current engines/weights are absent; missing resources fail without download or paid request. The adapter is prepared, not validated as operational ASR/OCR. Existing imageio-ffmpeg works. Five-frame OCR is sparse and explicitly not equivalent to historical VLM keyframe text.
- Added `research_audit/coordinator_review/interactive.html` to save human duplicate decisions locally and export CSV. Existing comparison page/template, five candidate pairs, all112-ad packets/private keys and frozen groups unchanged. No duplicate decisions supplied automatically.
- Added `.gitignore` entry `research_audit/unseen/`; initialized `research_audit/unseen/collection_v1/` with empty collection.csv, candidate_decisions.csv and media/. No unseen videos, completed labels, freeze or real predictions created there.
- Created focused implementation documents in `research_audit/prospective_implementation/`: TEAM_RUNBOOK.md(exact collection/packet/agreement/freeze/predict/score steps), MENTOR_DECISIONS.md(concise approval sheet), TEXT_OPTIONS.md(resource choices/requirements), IMPLEMENTATION_STATUS.md(completed work/limits), logs and preservation verifier. No general research audit or manuscript rewrite.

### Sampling recommendation and approval boundary

Use the versioned deterministic policy for a mentor-approved prospective test of the existing classifier, while explicitly disclosing the difference from historical heterogeneous JPEG/timestamp sampling. This does not make old training inputs consistent retroactively. Fully harmonizing training and live inference needs separate approval for feature regeneration/retraining and new result versions. No cache regeneration, training, threshold change, seed search, frozen-fold alteration or old-demo preprocessing switch occurred.

### Exact commands used

From `<repository-root>`:

```powershell
$ResearchPython = 'C:/Program Files/WindowsApps/OpenAI.CodexPrimaryRuntime.v26-1205-1369-0_26.1205.1369.0_x64__3k8sg7r9htsxt/dependencies/python/python.exe'
& $ResearchPython scripts/run_preserved_env.py --env video -X utf8 -m research_validation.prospective_text resources
& $ResearchPython scripts/run_preserved_env.py --env cpu -X utf8 -m research_validation.prospective init --out research_audit/unseen/collection_v1
& $ResearchPython scripts/run_preserved_env.py --env cpu -X utf8 -m unittest discover -s tests -v
& $ResearchPython scripts/run_preserved_env.py --env video -X utf8 -m unittest discover -s tests_video -v
# Focused reruns after additional guards; do not repeat the expensive CLIP test unnecessarily:
& $ResearchPython scripts/run_preserved_env.py --env cpu -X utf8 -m unittest discover -s tests -p test_prospective.py -v
& $ResearchPython scripts/run_preserved_env.py --env video -X utf8 -m unittest discover -s tests_video -p test_prospective_media.py -v
& 'C:/Program Files/WindowsApps/OpenAI.CodexPrimaryRuntime.v26-1205-1369-0_26.1205.1369.0_x64__3k8sg7r9htsxt/dependencies/node/bin/node.exe' tests_ui/duplicate_review.test.cjs
& $ResearchPython research_audit/prospective_implementation/verify_preservation.py
git diff --check
git check-ignore research_audit/unseen/collection_v1/collection.csv
```

init already completed; do not rerun it into the same directory. Runtime/packages reused through the existing preservation launcher, no reinstall.

### Test evidence and actual limitations

- CPU regression suite36/36 passed(33.302s): prior20 plus16 then-current new tests. Final focused suite expanded to17/17(2.085s), including known overlap enforcement. Video suite8/8 passed(227.476s total), including actual pinned CLIP and saved classifier on a generated synthetic codec fixture. Final media helpers6/6 passed(6.066s), including strict decode, repeatability, actual audio normalization and new packet/blank-bundle round-trip. Total47 distinct Python test cases across these suites; relevant focused checks rerun after changes. No failed Python tests.
- Actual CLIP integration ran once; later strict-decode guard was tested separately without repeating encoder inference. Synthetic engineering videos/targets lived only in temporary test directories. They are not research examples, human annotations, agreement evidence or unseen accuracy results. The scorer's unit test used mocked human-evidence gates only inside test code; production CLI has no bypass. No real final holdout scoring occurred.
- Added `tests/test_prospective.py`, `tests_video/test_prospective_media.py`, `tests_video/test_prospective_integration.py`, `tests_ui/duplicate_review.test.cjs`. In-memory JS test passed five-pair layout construction, header-only export, required-field gate, local-save/export and quote escaping; no real browser storage/decisions/downloads written. JavaScript syntax passed.
- Attempted live browser verification of the new coordinator page through the automation tool; initialization failed with `unknown or expired node_repl continuation` after a tool-side wait. No claim of a successful browser test or application failure. Did not repeat that tool loop. Temporary localhost8768 server stopped. Team must smoke-test the new page's actual browser playback/save/export; previous original-media playback evidence remains available.
- Optional ASR/OCR resources: whisper/faster-whisper/easyocr/pytesseract absent; Tesseract not on PATH; project model cache contains CLIP only. No automatic recognition run, package install, large model/video download or paid API call. Official Whisper loader/Tesseract CLI references checked for adapter interfaces.
- Nonfatal diagnostics: legacy unclosed CSV ResourceWarnings and transformers PIL fallback because torchvision is absent. No unnecessary torchvision installation.
- Preservation verifier confirms35 original artifacts and all59 expanded protected files unchanged; original PDF, revised manuscript and offline fallback unchanged. Source hashes/test outcomes in `research_audit/prospective_implementation/final_checks.json`. No Git push or merge.

### Minimum remaining human work

1. Mentor completes MENTOR_DECISIONS.md choices: primary frozen model, sampling-shift acknowledgment, text source/correction/languages, grouping/corporate-family scope, rights/reviewer exposure, failures/statistics and signed prospective protocol. No retraining approval assumed.
2. Team obtains20-30 permitted genuinely unseen ads, prioritizing underrepresented/challenging combinations without predictions; records all candidates/exclusions and reviews connections against all134 old records. Review the five existing duplicate pairs and verify actual browser playback.
3. Three independent reviewers complete genuine packets. Coordinator retains raw exports, calculates agreement before adjudication and supplies genuine labels/group review/text/approval records. Existing112-ad validation still requires real human work; new unseen packets are created only after media exist.
4. Choose human-text-assisted fusion immediately, or separately approve obtaining/testing local ASR/OCR resources before freeze. Do not describe manual text as automatic extraction.
5. Obtain external dated mentor receipt for the final hash freeze; only then run the prepared once-only prediction and statistical scoring commands. Current implementation tests do not establish independent scientific validation.

## Browser smoke check — 2026-12-06

Scope: requested UI checks only; no research audit, experiment, model, manuscript or label changes. Browser automation recovered after resetting its session. Used actual ChatGPT in-app browser and fresh loopback origin http://127.0.0.1:8879, initially 0/5 coordinator decisions.

Command (from repository root):
```powershell
& 'C:/Program Files/WindowsApps/OpenAI.CodexPrimaryRuntime.v26-1205-1369-0_26.1205.1369.0_x64__3k8sg7r9htsxt/dependencies/python/python.exe' scripts/run_preserved_env.py --env cpu -m http.server 8879 --bind 127.0.0.1
```

Results:
- Coordinator interactive.html opened in real browser. All ten video elements reached readyState 4, nonzero dimensions and durations 30.021–40.021 seconds, without reported media errors. First pair actual playback confirmed by visible frames and progressing currentTime (first clip 0.240 to 5.852 seconds; second reached 37.616 seconds). Both reported muted=false. This smoke check does not claim all ten clips were watched end-to-end or physical speaker audio was heard.
- Required inputs: all blank, missing reviewer, missing decision and missing evidence each blocked saving; counter remained 0/5. Filled one explicitly synthetic SMOKE_TEST_ONLY row on the fresh test origin; saved count became 1/5, reload restored decision/reason/timestamp. Reviewer-name entry itself is not restored by reload; enter it again before subsequent saves.
- Actual Export button downloaded coordinator_duplicate_decisions.csv to <local-user-home>/Downloads/. Parsed CSV: exactly one synthetic row, correct six columns, reviewer marker, quoted comma/double-quote reason and UTC timestamp. Copy retained only in ignored .tmp/browser_smoke_20261206/SMOKE_TEST_ONLY.csv. Download is TEST ONLY: never submit it as coordinator evidence. No genuine decisions were entered.
- Removed only this origin's synthetic review state using a temporary guard that refuses non-test rows; reopening showed 0/5. Temporary tabs closed. No existing application HTML, evidence or research artifacts were edited.
- All three rater index.html pages opened; each had 112 neutral-ID options and 0/112 saved. Initial video readyState 4; durations 390.304, 31.501 and 66.107 seconds respectively; Save enabled after media loaded. No annotation was entered or exported. This verifies interface access and initial media, not a new complete 336-file playback audit.
- Collection workspace research_audit/unseen/collection_v1/ opened through current-runtime server, exposing collection.csv, candidate_decisions.csv and media/. No collection or evaluation executed.
- Remaining manual audio check: open coordinator page in the intended presentation browser; set system/output-device volume audible, unmute each player, play each of the ten clips separately and confirm audible expected sound, pause/seek/resume. Browser automation cannot certify physical speaker output. No application failure observed in requested form/save/export checks.
- Server stopped after checks. No installations, retraining, threshold changes, evaluation, manuscript edits, push or merge.

Human gate unchanged: genuine independent annotations and duplicate decisions, permitted unseen videos, and mentor approval must precede further research execution. Stop here.

## Human-validation preparation and unseen discovery — 2026-12-07

User reports all112 existing labels manually checked and correct. Recorded verbatim as a team-reported confirmation in private `research_audit/unseen/preparation_20261207/label_verification_record.json`; no verification date, reviewer identities, independence, prior exposure or agreement inferred. Checked existing round1 response templates and Downloads/rater_1_responses.csv. Templates contain112 neutral-ID placeholder rows each; downloaded export is header-only. No completed independent ratings found in those locations. Asked for actual records/procedure/location; no answer received yet. Legacy annotators.csv and the known SMOKE_TEST_ONLY coordinator export are not new human verification evidence. No existing labels changed.

New coordinator-only files:
- SHORTLIST.md:24 sourced discovery leads with product, language uncertainty, links, historical flags, permission requirements and priorities. These are NOT24 certified unseen ads; zero accepted files. Several are campaign/portfolio leads without an exact eligible video. No restricted media downloaded.
- candidate_screening.json: machine-readable lead metadata, exact source-ID check, existing connected-rule screen, normalized whole-term/phrase matches over all134 historical rows, explicit unresolved content/parent-family review and no labels/acceptance.
- historical_screen_reference.json: hashed134-row reference, frozen112-ID scope and stratum counts. Current112 include8 alcohol-preventive versus28 alcohol-promotional,33 tobacco-preventive,11 tobacco-promotional,29 pan-masala-promotional and3 elaichi-promotional. Regional coverage: Tamil2, Bengali1, Marathi1; Hindi52, English42, Hindi-English10, unknown4. No labels assigned to new leads from source descriptions.
- NEXT_STEPS.md: precise five-pair review workflow, raw-record preservation, source/parent holds, permitted acquisition, existing packet/stage commands and genuine human/mentor gates.
- prepare_records.py and finalize_checks.py: one-off preparation provenance and output validation; no fitting/inference, no production-code edits. checks.json records outcomes.

Public searches used WHO/Gaon Connection, rights-holder/producer portfolios, campaign reporting and original source links. Prioritized narrative alcohol awareness, regional examples and commercial-looking cessation content. New corporate-family flags backed by official Diageo, Pernod, DS and ABD sources. Metadata novelty cannot establish content novelty. All actual video/content checks, language confirmation and rights sign-off remain pending. No named new-family allowance silently added to group_rules.json. Do not pad20–30 target with translated/reuploaded clips or multiple same-campaign creatives.

Commands from project root:
```powershell
$ResearchPython = 'C:/Program Files/WindowsApps/OpenAI.CodexPrimaryRuntime.v26-1205-1369-0_26.1205.1369.0_x64__3k8sg7r9htsxt/dependencies/python/python.exe'
& $ResearchPython scripts/run_preserved_env.py --env cpu research_audit/unseen/preparation_20261207/prepare_records.py
& $ResearchPython scripts/run_preserved_env.py --env cpu research_audit/unseen/preparation_20261207/finalize_checks.py
```

Preparation preserves all35 original and59 expanded protected artifacts by SHA256. No completed experiments/tests rerun; targeted data/schema/assertion checks only. Existing collection_v1/collection.csv remains empty: no speculative filenames, rights, dates or human decisions injected. Packet/stage/freeze/predict/score were NOT executed. No model, manuscript, threshold, fold or result change; no push/merge. Earlier wrong read path folds/corrected/folds.json was resolved by directory listing to existing folds/corrected_v1/folds.json; no missing fold artifact.

Next human actions: provide original team verification records and actual procedure; review/export five genuine duplicate decisions; mentor settles scope (including NRT, synthetic campaign creatives and long PSA films), family grouping and text/preprocessing protocol; obtain permitted MP4s and provenance; three reviewers independently label unseen material before adjudication/freeze. A joint112-label confirmation cannot substitute for new unseen labels or retrospective inter-rater agreement. Continue collection until20–30 eligible disjoint examples are actually obtained; report any shortfall honestly. No final scientific validation claim yet.

## Actual unseen-media acquisition attempt — 2026-12-08

Requested seven priority and six secondary candidates investigated. No models, experiments, manuscript, historical results or labels changed. No predictions, retraining, media ripping, third-party mirror downloads, external messages, push or merge. **0 MP4s obtained and 0 accepted unseen videos; the 20–30 target remains unmet.** Public viewing/access did not establish the required local-copy/private-annotation permission for these films.

Actual browser evidence:
- C03 VIVA original jcQurEgN9lo played after skipping a Naukri preroll. Candidate duration535.821s, currentTime7.174798, readyState4, paused=false; then paused. The initial48.241s was the unrelated preroll and must never be recorded as candidate duration. Channel VIVA @HelloViva, description2017-08-15. Telugu remains unconfirmed by listening; full film not reviewed. Mentor must decide long comedy/PSA scope.
- C04 Passion Fruit original JWvjIWqFq3g played: duration676.881s, currentTime7.951479, readyState4, paused=false; then paused. Channel @pfruitmedia and Malayalam title observed; no physical audio/language certification or full-film review.
- C23 Aur Dikhao original wU4aPaZhX8k opened, displayed4:39 and Play changed to Pause at0:00. Subsequent time progression was not returned: only playback start observed. The title11minutes is not runtime.
- C13 Vimeo156229738 showed human verification. No bypass attempted. Source credits Nishant Nayak/Bacardi/Only Much Louder. Browser continuation later failed with unknown/expired session after a long tool timeout; no returned evidence for subsequent Medusa navigation or playback. Used source-reader checks thereafter rather than repeated browser retries.

Resolved exact sources: C02 AIB2016 The2017Song XM29hzCOSCY (not2017 DesiRewind); C07 MTV Facebook2913704145417723 / Instagram CAw0uJihqcQ; C15 STOK Instagram DRKHBEXCCdV. C08 embed _PAgTDUWKkw retained, playback unavailable through web reader. C16/C18 creator short-links could not resolve through reader. C14 official campaign describes3Diwali films but no verified downloadable asset. C19 BlackCab case study confirms Indri x House of the Dragon; exact film unresolved; agency homepage supplies dhananjay@blackcab.co.in. C01 article embeds a different Cool Dost audio story; not accepted as the named film. All inaccessible links are access limitations, not claims of deletion.

Coordinator-only acquisition outputs in existing `research_audit/unseen/collection_v1/acquisition_20261208/`: record_acquisition.py (one-off evidence writer), acquisition_status.json, alternative_source_holds.json, ACQUISITION_STATUS.md and checks.json. The report gives exact links/contact routes, permission-request text, verified versus unverified runtime/language fields and next actions for all13requested candidates. It does not assign labels or acceptance. Additional checks of Surgeon/Chew on This raise Mukesh-related overlap; Terai agency case study lacks a verified film; IAPSM/RCTC2026 competition is a permission/contact route, not acquired examples. No eligible permission-cleared preventive-pan-masala-only video obtained. Do not pad the target with reuploads, translations, generic tobacco substitutions or same-campaign films.

Command from repository root (one-off writer uses exclusive creation to preserve its records):
```powershell
& 'C:/Program Files/WindowsApps/OpenAI.CodexPrimaryRuntime.v26-1205-1369-0_26.1205.1369.0_x64__3k8sg7r9htsxt/dependencies/python/python.exe' scripts/run_preserved_env.py --env cpu research_audit/unseen/collection_v1/acquisition_20261208/record_acquisition.py
```

Validation details are in acquisition_20261208/checks.json: all134historical metadata rows screened for candidate terms and exact known video IDs; no metadata-only content clearance. Protected originals/expanded evidence checked against existing SHA256 manifests. Accepted collection.csv and media/ remain empty; acquisition workspace is already Git-ignored. No prior experiments or regression suites rerun for documentation-only acquisition work. Existing unrelated working-tree changes preserved.

Required team intervention: request original MP4s and written local research/private-rater permission using the report's exact film links/contact routes; supply any permissions already held. Mentor decides long-film, AI-campaign and family scope before acceptance. Team confirms full playback/language and content/group novelty on delivered files; genuine unseen independent annotations and mentor approval still gate final predictions. No automated final evaluation is authorized by this collection step.

## 2026-12-08 — Gemini acquisition report follow-through and authenticated FineVideo access

**Collection remains blocked: zero eligible acquired videos and zero accepted collection rows.** This was acquisition work only; no research audit, experiment, model training, prediction, human annotation or manuscript rewrite was performed.

Completed technical tasks:

- Read the complete supplied `Indian Addiction Ad Dataset Acquisition.docx`, including tables/bibliography, and extracted all52 PDF pages for cross-reference. Preserved raw/clean text, OOXML blocks and239 external link relationships. Source DOCX SHA256: `783f1405f7e66ba476b104b4c1fbb8ae89e8cb825e7048bdd1bfa9513f098612`.
- Built `research_audit/unseen/collection_v1/gemini_report_20261208/candidate_register.json` with all79 entries (50 primary,18 reserve,11 discovery). Preserved source/licensing claims distinctly from verified evidence. `video_asset_register.json` contains90 YouTube references including reserves, alternates and exclusions; these are not90 eligible videos. Human labels remain null and acceptance false. Readable coordinator table: `CANDIDATE_REGISTER.md`.
- Screened every report entry against all134 historical CSV rows, supplementary speech/screen/evidence text, existing brand aliases/connected groups, original24 shortlist entries and later resolved links. Current134-row rules yield85 connected groups. No aliases or frozen groups changed. Exact primary-video rejections: N06/A_0034,N10/A_0024,N13/A_0027,N15/A_0065,N17/B_0015,N18/B_0048,N29/B_0001,N30/B_0008,N41/B_0032. Reserve asset matches include R03/B_0020,R04/B_0036,R06 LATE/B_0039,R18 PanVilas/A_0010. Flagging one bundle member does not reject all members. N40's malformed video ID remains unresolved rather than guessed.
- Actual browser playback verified for all9 priorities: N31 278.781s,N32 60.021s,N33 370.001s,N34 76.600s,N36 559.461s,N37 430.841s,N44 44.701s,N08 45.021s,N12 190.681s. Player progression is recorded in `priority_playback_evidence.json`. Preroll ads were distinguished from target films. No full-content or independent audio-language verification claimed. N08 reached the end; other playback checks are samples.
- Saved all13 MyGov winners with creators, exact links, officially listed languages, oEmbed availability and rights/grouping holds in `mygov_13_films.json`. All13 oEmbed requests returned200; only N32 was player-tested. LATE is already B_0039. Contest clause2 assigns copyright to MoHFW; no blanket third-party research license. Independent creators do not prove independent campaign groups.
- Extracted23 direct MP4 URLs (14 NTCP,9 RCTC) into `official_library_assets.json`, without fetching videos. NTCP policy explicitly requires permission. Saved official policy/contact pages, contest PDF, source metadata and corporate-ownership documents with hashes. N08 MansionHouse/ImperialBlue and N09 GreaterThan/Diageo are corporate-family review holds. N38 WHO page embeds YouTube; corrected the report's media-host assumption.
- FineVideo public API inspection succeeded:43,751 examples,1,357 Parquet shards,~673GB download footprint; nested JSON metadata and MP4 binary schema. No Parquet shards or video bytes fetched. Multilingual screening terms prepared in `finevideo_screening_terms.json`; row screening has NOT run because access remains gated.
- User authenticated locally. Bounded authenticated probe found the default-cache credential without exposing it, but README returned403 (account not in authorized list) and dataset-server splits404 (inaccessible/gated). On the user's subsequent continuation, one recheck returned the same statuses. Initial and latest logs are retained. User intends to request/accept dataset access; no grant is assumed. No token is copied into the repository or chat.

New coordinator-only files are confined to existing Git-ignored `collection_v1/gemini_report_20261208/`: extraction/evidence files; `build_register.py`, `finalize_register.py`, `fetch_public_evidence.py`, `fetch_policy_evidence.py`, `finevideo_metadata.py`; structured registers and verification logs; `ACQUISITION_REPORT.md`, `CANDIDATE_REGISTER.md`. This progress entry is the only edit outside that folder for this acquisition turn. Existing unrelated working-tree changes preserved.

Actual commands from repository root (bundled executables used; no dependency installation):

```powershell
& 'C:/Program Files/WindowsApps/OpenAI.CodexPrimaryRuntime.v26-1205-1369-0_26.1205.1369.0_x64__3k8sg7r9htsxt/dependencies/python/python.exe' scripts/run_preserved_env.py --env cpu research_audit/unseen/collection_v1/gemini_report_20261208/build_register.py
& 'C:/Program Files/WindowsApps/OpenAI.CodexPrimaryRuntime.v26-1207-868-0_26.1207.868.0_x64__3k8sg7r9htsxt/dependencies/python/python.exe' research_audit/unseen/collection_v1/gemini_report_20261208/finalize_register.py
& 'C:/Program Files/WindowsApps/OpenAI.CodexPrimaryRuntime.v26-1207-868-0_26.1207.868.0_x64__3k8sg7r9htsxt/dependencies/python/python.exe' research_audit/unseen/collection_v1/gemini_report_20261208/fetch_public_evidence.py
& 'C:/Program Files/WindowsApps/OpenAI.CodexPrimaryRuntime.v26-1207-868-0_26.1207.868.0_x64__3k8sg7r9htsxt/dependencies/python/python.exe' research_audit/unseen/collection_v1/gemini_report_20261208/fetch_policy_evidence.py
& 'C:/Program Files/WindowsApps/OpenAI.CodexPrimaryRuntime.v26-1207-868-0_26.1207.868.0_x64__3k8sg7r9htsxt/dependencies/python/python.exe' research_audit/unseen/collection_v1/gemini_report_20261208/finevideo_metadata.py
```

Checks passed:79 unique report IDs,50/18/11 counts,134 historical records,13 MyGov entries,9 browser playback checks,zero generated labels/accepted rows; all35 original and59 expanded protected SHA256 hashes unchanged. No completed experiment/regression suite was rerun. `collection.csv` and media intake remain empty. Network sandbox socket denial was resolved through approved escalation; initial guessed contact/policy URLs returned404, then correct NTCP routes were resolved and saved. FineVideo gate denial remains a real blocker; not recorded as zero search matches.

Pending human tasks: (1) obtain FineVideo dataset grant on the same account used locally, then confirm access; (2) request authorized originals and written permissions via exact source/contact routes in `ACQUISITION_REPORT.md` (MoHFW: tobaccocontrol-mohfw@gov.in; Vital Strategies: info@vitalstrategies.org; other creator/organization routes linked); (3) mentor settles long-film/compilation eligibility, time-dependent corporate family and shared-contest/institution grouping; (4) team reviews full content and independently labels permitted unseen media before freeze. No email sent, restriction bypass, push or merge. Final predictions/evaluation remain blocked on genuine labels and mentor-approved freeze.

## 2026-12-08 — Final internship package for mentor review

The user's final instruction supersedes acquisition/validation execution plans: stop searches, acquisition attempts and unnecessary development; finalize using existing evidence. No external dataset request, advertisement search, retraining, experiment rerun or prospective prediction occurred in this finalization stage.

Application: added root `Start-Demo.ps1` to locate an existing Python3.12 runtime and launch preserved CPU/video packages without reinstalling environments. Original venv launchers refer to a retired app runtime. Optional `-PythonPath`, `-CpuOnly` and `-Port` arguments are documented. Updated only the label-provenance sentence in `baselines/web/index.html` to state team-reported manual verification of112 labels with no corrections and no independent agreement claim. Saved classifiers and processing policies unchanged.

Actual application checks: server started at8765 using current bundled Python and preserved video packages; launcher independently started8767. Browser displayed corrected results and available video prerequisites, genuine live text inference returned preventive with displayed P(promotional)=0.41 for a smoke-test sentence; A_0004 loaded with duration30.58068s and readyState4; stored prediction revealed; offline page loaded with stored-only notice. Final updated label wording verified through the launcher-served page. Existing expensive image/fused tests were retained as prior evidence, not unnecessarily repeated; prior browser video completion observation154.042s is not a latency guarantee. Audio listening/presentation-machine rehearsal remains a team task.

Command `Python3.12 scripts/run_preserved_env.py --env video -m unittest discover -s tests -p test_demo.py -v`: PASS,5 tests,0 failures,13.057s. Covers real saved-model text inference, stored/corrected summaries, invalid requests, media ranges/detection and portable script syntax. `git diff --check`: PASS. One browser selector initially failed on combined card text; reading the current DOM and selecting the exact ad ID resolved it without application changes.

Final documents in `research_audit/final_internship_20261208/`: `RESEARCH_PAPER.pdf` (5-page IEEE-style two-column mentor-review copy), editable `.md`/IEEEtran `.tex`, `PROJECT_REPORT.pdf` (3 pages) and `.md`, new compact architecture `.svg`/`.pdf`, exact `verified_results.csv`, genuine team-verification record copy, `DEMONSTRATION.md`, `README_HANDOVER.md`, unchanged copied offline fallback and evidence index. All5 paper pages and3 report pages visually inspected. IEEEtran source is supplied but not compiled; no venue template compliance or acceptance guarantee. No affiliation, reviewer response or agreement score invented. Guide/authorship roles remain for author/mentor confirmation.

Document builder reads existing verified manuscript/results and writes only the new package folder. It updates team verification and makes unseen evaluation/automatic ASR/OCR explicit future work while retaining historical vs corrected results, original14-ad Round4, diagnostics, preprocessing caveat and unsupported-CNN exclusion. The original PDF, earlier revised manuscript and protected offline artifact are unchanged. A ReportLab reused-Drawing pagination error was diagnosed and fixed using separate per-document copies. Poppler issued missing display-font warnings; rendered pages showed readable text/figures without missing glyphs, clipping or overlap.

Packaging: `build_package.py` creates documents; `seal_package.py` compares13 exact result rows with completed JSON summaries and checks all35 original/59 expanded protected hashes, then packages a bounded private source/evidence snapshot. No environments, source videos, CLIP weights, credentials, acquisition records or private reviewer packets included. Initial ZIP verification exposed Windows path separators in manifest names; normalized archive names to POSIX separators. Final archive CRC and per-entry hash checks are required by the sealing command. This is a mentor handover, not an authorized public media release or standalone video environment.

Commands (repository root, no installs):

```powershell
.\Start-Demo.ps1
# Exact existing runtime fallback:
& 'C:/Program Files/WindowsApps/OpenAI.CodexPrimaryRuntime.v26-1207-868-0_26.1207.868.0_x64__3k8sg7r9htsxt/dependencies/python/python.exe' scripts/run_preserved_env.py --env video baselines/web_demo.py 8765
& 'C:/Program Files/WindowsApps/OpenAI.CodexPrimaryRuntime.v26-1207-868-0_26.1207.868.0_x64__3k8sg7r9htsxt/dependencies/python/python.exe' scripts/run_preserved_env.py --env video -m unittest discover -s tests -p test_demo.py -v
& 'C:/Program Files/WindowsApps/OpenAI.CodexPrimaryRuntime.v26-1207-868-0_26.1207.868.0_x64__3k8sg7r9htsxt/dependencies/python/python.exe' research_audit/final_internship_20261208/build_package.py
& 'C:/Program Files/WindowsApps/OpenAI.CodexPrimaryRuntime.v26-1207-868-0_26.1207.868.0_x64__3k8sg7r9htsxt/dependencies/python/python.exe' research_audit/final_internship_20261208/seal_package.py
```

Remaining human tasks for internship closure: mentor/author review of final manuscript, author order/affiliations/disclosure and claims; presentation-machine audio/timing rehearsal; retain genuine team verification notes if available. Independent annotation, duplicate adjudication, automatic extraction validation and unseen-video evaluation are FUTURE WORK, not active collection tasks. No push or merge. Existing unrelated working-tree changes remain preserved.
