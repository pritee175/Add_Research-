# Revised screen-text experiment — December 3, 2026

Completed all five steps in an isolated workspace. The main annotation CSV, existing code, saved models, features and baseline results were preserved and hash-checked.

## Comparison

Same 112 binary ads, fixed labels/group definitions/splits, same five seeds and five grouped folds. Original screen text is the 688-row git HEAD version; revised text is the 792-row candidate. The 798-row intermediate snapshot remains in the revision package.

| Model | Original CV macro-F1 | Revised CV macro-F1 | Difference |
|---|---:|---:|---:|
| Speech only | 0.7496 | 0.7496 | +0.0000 |
| Screen text only | 0.8951 | 0.9094 | +0.0143 |
| TF-IDF speech + screen | 0.9225 | 0.9265 | +0.0040 |
| CLIP image only | 0.9146 | 0.9146 | +0.0000 |
| TF-IDF + CLIP | 0.9580 | 0.9592 | +0.0013 |
| e5 text | 0.9410 | 0.9386 | -0.0024 |
| e5 + CLIP | 0.9932 | 0.9916 | -0.0017 |

Differences are descriptive; repeated CV folds are correlated. These are not fresh unseen-data results. No method or transcription policy was selected by maximizing these new scores.

## Saved models and demo

The rebuilt TF-IDF + CLIP train+validation model scores 15/15 on the fixed 15-ad test set. This familiar test has been inspected before, so treat it as a regression check, not a blind final test.

New models: `artifacts/revised/models/model_trainval.joblib` and `model_all.joblib`. They retain the original TF-IDF + CLIP architecture. The e5 + CLIP method is evaluated separately; it is not silently substituted into the demo.

New demo data: `artifacts/revised/web/demo_data.json`. Revised embeddings and copied CLIP features are in `artifacts/revised/features/`. Model objects require the same FusedModel code and compatible Python packages; a copy of `fused_model.py` is included.

Runnable complete experiment workspace: `.tmp/experiments/screen_text_2026-12-03/revised/`. Run its `baselines/demo.py --test-set` with the project `.venv-text` interpreter. Its web server can be started with `baselines/web_demo.py`; the videos directory is a local junction to the original videos, not a duplicate media collection. The junction is local only.

Original and revised machine-readable results are under `artifacts/before/` and `artifacts/revised/`. Per-stage logs and timings are alongside this README. `run_status.json` records source hashes, embedding revision and protected-file hashes.

## Limits and validation

Verified identical ads, speech, frozen splits and CLIP feature bytes across experiments; identical speech-only CV and image-only result objects; all stages exited successfully; rebuilt demo contains 112 ads and 15 test entries. The CLI test-set demo was also executed.

Both original and revised e5 embeddings were regenerated with the same pinned encoder commit, installed libraries, pooling, prefix and chunking recipe; the original comparison was rerun after regeneration. Library versions are recorded in each feature metadata file. Historical published numbers may still differ numerically from this environment, so the table uses rerun controls.

Text remains AI reviewed, with unresolved fine print and approximate timings. The cumulative raw additions were 90 preventive and 20 promotional rows; the candidate also removes seven source rows and adds a further promotional slogan. Changed coverage can affect scores. Product/style shortcuts, single-annotator labels and prior test-set exposure remain limitations. No accuracy claim on genuinely new ads follows from this experiment.

## Next work

Review the comparison and remaining transcription issues before selecting a candidate for release. Collect and label genuinely new ads separately for an unseen evaluation. No files were committed or pushed.
