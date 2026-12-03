# Claude Code

**Experiment completed December 3:** read `ad_dataset/screen_text_review/experiment_2026-12-03/README.md` first for current results and new model/demo paths. All requested stages completed in an isolated workspace; main baseline files/models/code and raw annotation CSV preserved and hash-checked. Original/revised e5 embeddings regenerated with same pinned encoder/libraries. New models retain TF-IDF+CLIP architecture. Image-only identical; frozen fused test 15/15 is a regression check, not blind testing. Older “not rerun” instructions below are historical for the main baseline folder. Do not overwrite main artifacts to activate the candidate without a separate task.

**Latest December 3 follow-up:** see `ad_dataset/screen_text_review/revision_2026-12-03/README.md`. Separate 792-row candidate and 798-row snapshot created by new `scripts/build_screen_text_revision.py`; original CSV and existing models/code preserved. Scope decisions, corrections and protected hashes are audited. Candidate is not used by baseline code yet. User requires models and existing important code preserved for comparison; future experiments need isolated output/workspace paths. Remaining blurred text/exact timing/human checks are explicitly open.

## Current state (2026-12-03): read `RESUME_HERE.md` first

**Done:** screen-text check script, denser frame sampler, language-handling fix. December 1: 95 rows added, 1 corrected. December 3: all 2,799 saved frames for 30 ads reviewed; 15 further rows appended with evidence hashes. Current screen text: 798 rows. Read `ad_dataset/screen_text_review/REVIEW_2026-12-03.md`.

**Remaining:** resolve fine-print/timing/source-artifact notes in `pending_2026-12-03.csv`, human check, then re-run evaluations and saved models (scores still describe the OLD text), optional second OCR pass, commit and push. All saved frames reviewed does not mean every video frame or every old row verified. Retain genuine visible subtitles consistently.

**Rules**
- Work is on local branch `improve-screen-text`, uncommitted. Check `git status` before changing anything.
- Do not claim any score improvement until the evaluations are re-run.
- December 1 additions: 89 preventive / 6 promotional; December 3 additions: 1 preventive / 14 promotional. Combined: 90 preventive / 20 promotional (110 added rows); disclose this imbalance next to any new score.
- Use `.\.venv-text\Scripts\python.exe`; plain `python` fails to load the saved models.
- Do not run `make_splits.py`, `step3_assemble.py`, `step3b_screen_text_vlm.py` or `round4_eval.py`.


See `AGENTS.md`, then `PROJECT_STATUS.md` Section 0 (START HERE).
