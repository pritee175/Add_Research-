# Project Guide for Tanvi (beginner friendly)

> **Update 2026-12-01 (work paused).** Since this guide was written, screen-text work started on branch `improve-screen-text`: `screen_text.csv` has 783 rows, there are new scripts in `scripts/`, and 30 videos without sound are in `ad_dataset/videos/`. Scores in this guide are still the old-text scores. Full record, commands and remaining tasks: `RESUME_HERE.md`.


Written 2026-11-30, based on the repository after `git pull` (latest commit `235e3c9`).

> **Stop and check first.** One remaining task is an "independent label check": a person who has **never seen any labels or results** labels 30 ads. If you are going to be that person, **do not read this guide, the other documents, the CSV files or `baselines/`** until you have finished. See Task 1 in section 9.

## Contents

1. [The project in one minute](#1-the-project-in-one-minute)
2. [Words you need to know](#2-words-you-need-to-know)
3. [How the project was built, step by step](#3-how-the-project-was-built-step-by-step)
4. [Folder and file map](#4-folder-and-file-map)
5. [The data tables explained](#5-the-data-tables-explained)
6. [The models explained](#6-the-models-explained)
7. [The results and what they mean](#7-the-results-and-what-they-mean)
8. [What is done](#8-what-is-done)
9. [What is remaining](#9-what-is-remaining)
10. [How to run things on your computer](#10-how-to-run-things-on-your-computer)
11. [Rules so you do not break anything](#11-rules-so-you-do-not-break-anything)
12. [Weak points to be honest about](#12-weak-points-to-be-honest-about)
13. [Questions people may ask you](#13-questions-people-may-ask-you)
14. [What to read next](#14-what-to-read-next)

---

## 1. The project in one minute

**The question:** if you show a computer an Indian video advertisement about alcohol, tobacco or pan masala, can it tell whether the ad is

- **promotional**: it makes the product or brand look attractive, or
- **preventive**: it warns people against it?

**Why it is not trivial:** India restricts direct advertising of these products, so some companies advertise something harmless (soda, music CDs, elaichi) under the same brand name as the restricted product. This is called **surrogate advertising**.

**What the project produces:**

1. A **dataset**: a collection of ads with their speech, on-screen text, pictures and a label.
2. **Baseline models**: simple classifiers that show how well a computer can do on this dataset.
3. Planned: a **pilot research paper** and a public release of the labels and video links (not the videos).

**Current size:** 134 videos collected, 113 usable, 112 used by the models (71 promotional, 41 preventive). The 113th is "unclear_mixed".

## 2. Words you need to know

### Data words

| Word | Simple meaning |
|---|---|
| Ad ID | The name of one ad, such as `A_0001` or `B_0001`. `A_` means it was found while searching for promotional ads, `B_` while searching for preventive ads. **The letter is not the label.** |
| Label | The answer for an ad: `promotional`, `preventive`, `unclear_mixed` or `excluded`. |
| Excluded | The ad is not used (removed from YouTube, not Indian, not an ad, duplicate, poor quality). The row is kept with the reason. |
| Annotator | Whoever gave a label (a person or an AI). |
| Adjudication | Deciding the final label when two annotators disagree. |
| Cohen's kappa | A score for how much two annotators agree beyond luck. 1 means perfect. |
| Surrogate ad | An ad for a harmless item that carries the brand of a restricted product. Our marking of this is a research guess, **not a legal finding**. |
| PSA | Public service announcement, such as a government anti-tobacco film. |
| ASR | Automatic speech recognition: turning audio into text. |
| OCR / screen text | Text that appears on the video screen. |
| Frame | One still picture taken from a video. |

### Machine learning words

| Word | Simple meaning |
|---|---|
| Model / classifier | A program that learns from labeled examples and then guesses labels. |
| Feature | A number description of an ad that the model can read. |
| TF-IDF | Turns text into numbers by counting words and letter groups, giving more weight to unusual ones. |
| CLIP | A ready-made AI model that turns a picture into a list of numbers describing it. |
| e5 (multilingual-e5-base) | A ready-made AI model that turns text in many languages into numbers describing its meaning. |
| Embedding | That list of numbers. |
| Logistic regression | The simple classifier that makes the final decision from the numbers. |
| Fusion | Combining two models. Here: average the text model's probability and the image model's probability. |
| Train / val / test | Ads used to learn / to check while developing / to test at the end. |
| Cross-validation (5x5 grouped CV) | Split the data into 5 parts, train on 4 and test on the 5th, rotate, and repeat the whole thing 5 times. "Grouped" means ads from the same campaign or brand stay in the same part, so the model cannot cheat by seeing a near-copy. |
| Macro-F1 | A score from 0 to 1 that counts both classes equally. Higher is better. |
| Held-out | Ads the model never saw during training. |
| Confound | Two things that always occur together, so you cannot tell which one the model learned. |

## 3. How the project was built, step by step

```
Find YouTube ads
      |
Download videos  ->  ad_dataset/videos/   (not on GitHub)
      |
      +--> audio (.wav)  ->  speech to text  ->  speech.csv
      +--> keyframes     ->  read the text   ->  screen_text.csv
      +--> 5 frames      ->  frames/ and frames.csv
      |
Label each ad  ->  annotators.csv  ->  final label in ads.csv
      |
Split into train / val / test
      |
Turn text and frames into numbers (features/)
      |
Train classifiers  ->  models/ and results_*.json
      |
Demo (command line and web page)
```

1. **Background research** (`research_notes/`): existing datasets, Indian law on these ads, methods, and where to publish.
2. **Collection:** ads were found by hand on YouTube and downloaded with a tool called `yt-dlp`.
3. **Speech:** audio was extracted and sent to a cloud service (Sarvam) that returns text. Only audio was uploaded.
4. **Screen text:** still pictures were taken every few seconds and an AI (Claude) read the text in them. An earlier tool (EasyOCR) made too many mistakes.
5. **Labeling:** an AI labeled first. A teammate (called `ann2` in the files) then labeled all v1 ads with AI help, and two teammates watched the full videos and approved the labels. Five disagreements were adjudicated.
6. **Splits:** train 70, val 16, test 15, frozen (never to be changed for v1). The newer ads are marked `round4`.
7. **Baselines:** text only, image only, and both combined.
8. **Round 4:** 15 new videos, 11 usable, first used as a surprise test and then added to the data.

**Collection rounds:**

| Round | What was added |
|---|---|
| 1 | 70 ads |
| 2 | 36 ads found by brand name |
| 3 | 13 preventive ads |
| 4 | 15 videos (drink-driving films, old cigarette ads) |

**Versions (git tags):** `v1.0-labels` has 101 binary ads. `v1.1-round4` has 112.

## 4. Folder and file map

### Top level (`Add_Research-/`)

| File | What it is |
|---|---|
| `REMAINING_WORK.md` | The current to-do list. **Most up to date.** |
| `PROJECT_STATUS.md` | Handover document. Section 0 is current; later sections keep old history. |
| `AGENTS.md`, `CLAUDE.md` | Instructions for AI assistants working on the project. |
| `Indian Ad Classification Full Project Guide.pdf`, `Indian_Advertisement_Dataset_Complete_Guide.docx` | Planning documents for the project. |
| `.gitignore` | List of things git must not upload (secrets, videos, environments). |
| `.venv-text/` | Python environment on your computer only. Not on GitHub. |
| `TANVI_GUIDE.md` | This file. |

### `ad_dataset/` : the data

| Path | What it is |
|---|---|
| `annotations/` | **The main data tables** (see section 5). |
| `audio/` | One sound file per ad, used for speech to text. The Round 4 sound files are not on GitHub. |
| `frames/` | Still pictures from each ad, in subfolders by collection stage. `round4/` holds the new ones. |
| `videos/` | The videos. **Not on GitHub** (too large) and not on this computer. Ask the project owner, or download again from `source_url`. |
| `round4/` | A staging copy of the Round 4 data, kept separate so the first test of it can be traced. The 11 usable ads were later added into `annotations/`. |
| `candidates/` | Every YouTube link considered, with the keep or reject decision. `candidates_all.csv` covers rounds 1-3; `candidates_round3.csv` and `candidates_round4.csv` are the search lists for those rounds. |
| `tools/build_annotation_sheet.py` | Builds the web page used for labeling without seeing the answers. |
| `tools/make_splits.py` | Assigns train / val / test. **Do not run.** |
| `tools/merge_ann2.py` | Adds a person's exported labels and calculates kappa. |
| `annotation_sheet.html` | Labeling page for all v1 ads. |
| `annotation_sheet_human1.html` | Labeling page for the 30-ad independent check. |
| `labeling_guide.md` | The rules for choosing a label. **Read this early.** |
| `dataset_datasheet.md` | The formal description of the dataset. Section 9 is current; earlier sections show old counts. |
| `ann2_backup.json`, `annotation_sheet.before_edit.html` | Old leftover files. Not needed. |

### `scripts/` : turning videos into data

Most of these have the path `E:\Research_FF` written inside them (the machine they were made on), so **they will not run on your computer without editing the path**. You do not need to run them unless you add new ads.

| Script | What it does |
|---|---|
| `step1_audio_ocr.py` | Extracts audio and runs the first text reader (EasyOCR). Early version. |
| `step2_asr.py`, `step2b_asr_openai.py`, `step2c_asr_fw.py` | Speech to text with different Whisper tools (backup options). |
| `step2d_asr_sarvam.py` | Speech to text with Sarvam. **This is the one used.** Needs a secret key. |
| `step3_assemble.py` | Builds `speech.csv` and `screen_text.csv` from saved results. **Do not run** (overwrites). |
| `step3b_screen_text_vlm.py` | Builds `screen_text.csv` from the AI-read text. **Do not run** (overwrites). |
| `extract_keyframes.py` | Takes still pictures for text reading, skipping near-identical ones. |
| `make_contact_sheets.py` | Puts 4 pictures on one sheet to read them faster. |
| `search_candidates_round4.py` | Searches YouTube for new candidate links (downloads nothing). |
| `round4_ingest.py` | Round 4: copies videos, extracts audio and frames. |
| `round4_sheets.py` | Round 4: makes sheets of 6 pictures. |
| `round4_build.py` | Round 4: writes the tables in `ad_dataset/round4/`. |

### `baselines/` : the models and results

**Code**

| File | What it does |
|---|---|
| `text_baseline.py` | Tests text-only models (speech, screen text, both). |
| `extract_clip_features.py` | Turns frames into CLIP numbers. |
| `image_fusion_baseline.py` | Tests image-only and text + image. Other scripts import it to load the data. |
| `hard_subsets.py` | Checks accuracy on the difficult groups of ads. |
| `extract_text_embeddings.py` | Turns text into e5 numbers. |
| `text_embedding_comparison.py` | Compares 7 combinations of TF-IDF, e5 and CLIP. |
| `fused_model.py` | The definition of the combined TF-IDF + CLIP model. |
| `final_model.py` | Trains and saves that model, and scores the test ads. |
| `round4_eval.py` | Tests the saved model on Round 4. **Do not re-run** (it would replace the 14-ad result with an 11-ad one). |
| `clip_embed.py` | Low-memory CLIP, used for a new video. |
| `predict_video.py` | Classifies one new video. |
| `demo.py` | Command-line demo. |
| `build_demo_data.py` | Prepares the data shown on the web page. |
| `web_demo.py` + `web/index.html` | The web demo (server and page). `web/demo_data.json` holds what it shows. |
| `external_check.py` | An informal early test on unused videos. Not a real result. |

**Outputs**

| File or folder | What is inside |
|---|---|
| `features/` | Saved number versions of frames (`clip_...npz`) and text (`text_...npz`), plus `.json` notes on which versions made them. |
| `models/model_trainval.joblib` | Model trained on train + val only. Used for honest testing. |
| `models/model_all.joblib` | Model trained on all 112 ads. Used for brand-new videos. |
| `results_text.json` | Text-only scores. |
| `results_image_fusion.json` | Image and combined scores. |
| `results_hard_subsets.json` | Scores on difficult groups. |
| `results_text_embeddings_multilingual-e5-base.json` | The e5 comparison. |
| `results_final_test.json` / `.csv` | The 15 test ads, summary and per ad. |
| `results_round4.json` | The Round 4 surprise test (14 ads). |
| `README.md` | Explains every experiment. The last section is the newest. |

### `research_notes/`

| File | Topic |
|---|---|
| `existing_datasets.md` | Similar datasets that already exist. |
| `india_regulatory_surrogate_ads.md` | Indian law and surrogate advertising. |
| `multimodal_stance_methods.md` | Methods that use text, images and sound together. |
| `product_stance_detection.md` | Detecting products versus judging whether an ad promotes them. |
| `publication_venues_strategy.md` | Where a paper could be submitted. |

Check every citation against its original source before putting it in the paper.

## 5. The data tables explained

All are in `ad_dataset/annotations/`. They are CSV files, linked by `ad_id`.

### `ads.csv` : one row per ad (the master table)

| Column group | Columns | Meaning |
|---|---|---|
| Identity | `ad_id`, `video_file`, `source_url`, `youtube_video_id`, `video_title`, `platform` | Which video this is. |
| Source | `source_type`, `date_collected`, `year`, `duration_seconds`, `language_summary`, `collected_by`, `license_or_terms_note` | Where and when it came from. |
| Product | `product_category`, `brand`, `shown_product`, `implied_product` | What is shown and what is really meant. |
| Label | `main_label`, `label_confidence`, `final_reason` | **The answer** and why. |
| Details | `promotion_type`, `surrogate_basis`, `statutory_warning_present`, `celebrity_present`, `responsible_message_present` | Extra facts. Many were filled by AI and are **not verified**. |
| Bookkeeping | `exclude_reason`, `duplicate`, `campaign_id`, `split`, `search_target`, `video_status` | Used to manage the data. |

### The other tables

| File | One row is | Main use |
|---|---|---|
| `speech.csv` | One spoken segment, with start and end time | Model input |
| `screen_text.csv` | One piece of on-screen text, with a type (brand, warning, helpline, tagline...) | Model input |
| `frames.csv` | One saved picture and its time | Model input |
| `evidence.csv` | A note saying why an ad looks promotional or preventive | For humans only |
| `annotators.csv` | One label from one annotator for one ad | Record of who said what |
| `annotators_ann2.csv` | The teammate's original export | Record |
| `sample_ids_human1.txt` | The 30 ad IDs for the independent check | Task 1 |

**Annotator names:** `ann1` and `ai_draft` are the same single AI pass. `ai_ann2` is a second AI pass. `ann2` is a teammate working with AI help.

### Very important: the "answer key" rule

The model must **never** be given these as input, because they reveal the answer:
`main_label`, `final_reason`, `exclude_reason`, `label_confidence`, annotator columns, `search_target`, `source_type`, `evidence.direction`.

## 6. The models explained

For each ad the computer looks at two things.

```
speech + screen text  ->  numbers (TF-IDF)  ->  logistic regression  ->  P(promotional) from text
                                                                                    \
                                                                                     average -> final answer
                                                                                    /
5 frames              ->  numbers (CLIP)    ->  logistic regression  ->  P(promotional) from images
```

If the average probability of "promotional" is 0.5 or more, the answer is promotional, otherwise preventive.

**Two different "best" models, do not mix them up:**

- The **saved model and the demo** use **TF-IDF + CLIP** (score 0.96).
- The **best experiment score** is **e5 + CLIP** (0.99). It was only tested by cross-validation; it is not saved as the demo model.

Nothing large was trained from scratch. CLIP and e5 are downloaded ready-made; only the small final classifier is trained.

## 7. The results and what they mean

### Main results (5x5 grouped cross-validation, 112 ads)

| Model | Macro-F1 | In plain words |
|---|---|---|
| Always guess the bigger class | 0.38 | The "no skill" level |
| Speech only | 0.75 | Speech helps, but is not enough |
| On-screen text only | 0.90 | Screen text is very informative |
| TF-IDF (speech + screen) | 0.92 | |
| CLIP images only | 0.91 | Pictures alone also work well |
| TF-IDF + CLIP | 0.96 | The demo model |
| e5 text | 0.94 | |
| e5 + CLIP | 0.99 | Best so far |

### Other results

- **Test set (15 ads):** TF-IDF + CLIP got 15 of 15. This is too few to claim 100% accuracy (the likely true range is about 80-100%).
- **Round 4 surprise test:** the model, trained before seeing these ads, got **12 of 14**. Three Tamil/Telugu ads were then removed, and on the rest it is **11 of 11**. The removal happened **after** the results were seen, so **always report both numbers**.
- **Hardest group:** preventive ads that look like films or commercials instead of official campaigns (13 ads). TF-IDF + CLIP gets 0.77 there; e5 + CLIP gets 0.95.

### What these numbers do NOT show

They do **not** show that the computer understands persuasion. Preventive ads usually look like public campaigns and promotional ads look like commercials, so the model may be recognising the **style**.

## 8. What is done

- [x] Background research notes
- [x] 134 videos collected, 113 usable
- [x] Speech, screen text and frames for the ads (automatic, not corrected)
- [x] Labels: AI-assisted, then approved by two teammates who watched the videos
- [x] Frozen train / val / test split
- [x] Text, image and combined baselines
- [x] Style-versus-message check on difficult groups
- [x] e5 multilingual text comparison
- [x] Saved model, command-line demo and web demo
- [x] Round 4 added and everything re-evaluated
- [x] Pushed to GitHub

**Rough progress (estimates from `PROJECT_STATUS.md`):** research about 80%, dataset about 85%, labels about 80%, analysis about 30%, dataset expansion about 10%, paper and release about 5%.

## 9. What is remaining

### Must do before submitting

**1. Independent label check** (start first, since it depends on another person)
- Who: someone who has seen **no** labels or results, not one of the two reviewers, using no AI.
- Get the 30 videos listed in `ad_dataset/annotations/sample_ids_human1.txt` and put them in `ad_dataset/videos/`.
- Open `ad_dataset/annotation_sheet_human1.html` in Chrome or Edge, label all 30, click **Export CSV**.
- Then, from the repo root: `python ad_dataset/tools/merge_ann2.py <export.csv> human1 ann2`

**2. Update the paper** from 101 to 112 ads, add both Round 4 numbers, and describe the labeling honestly. The draft is **not on GitHub**; it is on the project owner's computer.

**3. Fill gaps in the paper:** authors, related work, law citations, license, maintainer, and whether each reviewer checked all ads or only some. Verify every citation.

**4. Choose a license and a maintainer** (ask your guide), then fill them in `dataset_datasheet.md`.

**5. Choose where to submit.** Check page limit, deadline and rules about AI use.

### Should do, to make it stronger

6. Check the AI-filled details in `ads.csv` (ad type, brand, year, warnings).
7. Correct the automatic speech and screen text, starting with brand names and warnings.
8. Test **message versus style** more carefully. This needs promotional ads that look like public campaigns, and more preventive ads that look like commercials.
9. Prepare the public release: labels, links and a download script, **no video files**.
10. Clean the old counts out of the datasheet.

### Good first tasks for a beginner

Task 10, then task 7 (only if you have the videos), then task 9.

## 10. How to run things on your computer

Open PowerShell in the `Add_Research-` folder.

### Get the latest version

```powershell
git pull origin main
```

### Command-line demo (tested on 2026-11-30)

Use the project's environment, **not** your normal Python:

```powershell
.\.venv-text\Scripts\python.exe baselines\demo.py --test-set
```

It lists the 15 test ads with the true label, the guess and the probability, ending with `15/15 correct`. To look at one ad:

```powershell
.\.venv-text\Scripts\python.exe baselines\demo.py --ad_id B_0028
```

If you use plain `python` instead, you get `NotFittedError: idf vector is not fitted`. Your normal Python has a different version of scikit-learn from the one that saved the model.

### Web demo (not re-tested while writing this guide)

```powershell
.\.venv-text\Scripts\python.exe baselines\web_demo.py
```

Then open http://127.0.0.1:8765 in a browser. Stop with `Ctrl+C`.

- The videos will not play unless they are in `ad_dataset/videos/`.
- Uploading a new video also needs the CLIP model downloaded and about 2 GB of free memory.

### If `.venv-text` is missing

Follow "How to reproduce" in `baselines/README.md`.

### Scripts that change saved files

`text_baseline.py`, `image_fusion_baseline.py`, `hard_subsets.py`, `final_model.py`, `text_embedding_comparison.py`, `build_demo_data.py` and the two `extract_...` scripts **rewrite result, model or feature files** when run. If you only wanted to try one, run `git status` to see what changed.

## 11. Rules so you do not break anything

1. **Never save `ads.csv` from Excel.** It changes the dates. Edit CSVs with a text editor or Python, keeping UTF-8 and the line endings.
2. **Do not run** `make_splits.py`, `step3_assemble.py`, `step3b_screen_text_vlm.py` or `round4_eval.py`.
3. **Add** new rows to `speech.csv` and `screen_text.csv`; never rebuild them.
4. **Never commit** videos, `.secrets/`, `.env` or model download caches.
5. **Never give the model the answer-key columns** (section 5).
6. Before changing data, run `git pull`. Before pushing, run `git status` and add files by name.
7. Some ads contain material that promotes addictive products. Take breaks while reviewing.

## 12. Weak points to be honest about

Say these openly in the paper and in any presentation.

| Weak point | Why it matters |
|---|---|
| No independent human agreement score | We cannot prove two people would label the same way. |
| Labels were AI-assisted | The 0.902 kappa is teammate **versus AI**, not human versus human. |
| Labels were set partly from the same text the model reads | Text scores may be too high. |
| Preventive and promotional ads look different | The model may learn style, not message. |
| No preventive pan masala ads | None suitable were found. |
| Small dataset | One or two ads can change a score noticeably. |
| Round 4 labels are AI labels, approved by teammates | A review, not independent labeling. |
| Three Round 4 ads removed after results were known | Report 12/14 as well as 11/11. |
| Speech and screen text are uncorrected | They contain mistakes, and long Round 4 ads have incomplete screen text. |
| Some Wills ads can fall on both sides of a fold | Scores may be slightly raised. |

## 13. Questions people may ask you

**What is your project?**
We built a small labeled dataset of Indian video ads about alcohol, tobacco and pan masala, and tested whether a computer can tell promotional ads from preventive ones.

**What is new in it?**
Our research notes did the survey; the datasheet states that no existing public dataset has this labeling. Verify that claim before using it in the paper.

**What is your best result?**
0.99 macro-F1 with multilingual text plus images, in 5x5 grouped cross-validation on 112 ads, on labels without an independent agreement check.

**Why grouped cross-validation?**
So that ads from the same campaign or brand are never in both training and testing.

**Why not report 100% from the test set?**
It has only 15 ads.

**Does the model understand the ad?**
We have not shown that. It may be using visual or writing style.

**Can it decide if an ad is illegal?**
No. It is a research classifier, not a legal tool.

## 14. What to read next

1. This guide
2. `ad_dataset/labeling_guide.md` (short)
3. `REMAINING_WORK.md` (short)
4. Open `ad_dataset/annotations/ads.csv` in a text editor or VS Code and follow one ad, such as `B_0001`, through `speech.csv`, `screen_text.csv` and `frames.csv`
5. Run the command-line demo (section 10)
6. `baselines/README.md`
7. `PROJECT_STATUS.md`

If two documents disagree about a number, trust the **newest dated section**: `REMAINING_WORK.md`, Section 0 and Section 5 of `PROJECT_STATUS.md`, the last section of `baselines/README.md`, and Section 9 of the datasheet.
