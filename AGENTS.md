# Instructions for AI agents and new contributors

> **Update 2026-12-03.** All 2,799 saved v2 frames for 30 flagged ads have received an AI review; 15 further rows appended (798 total). Fine print, timing, source-artifact decisions and human checks remain; models not rerun. Branch `improve-screen-text`. Full record and remaining tasks: `RESUME_HERE.md`.


Read `PROJECT_STATUS.md` **Section 0 (START HERE)** before doing anything. It says what is done, what is left, the open caveats, and the rules (no answer-key fields as model input, append-only speech and screen-text files, frozen splits, CSV line-ending and Excel warnings).

Key files: `ad_dataset/annotations/ads.csv` (register and final labels), `ad_dataset/dataset_datasheet.md`, `ad_dataset/labeling_guide.md`, `baselines/README.md`.
Videos are not in git (`ad_dataset/videos/`), and secrets (`.secrets/`) are never committed.
