# Independent validation: coordinator instructions

## Existing dataset annotation

Three generated rater directories are under ignored `annotations/round1/`.
They use unpredictable neutral IDs, independently shuffled orders and video-only
review. No original labels, A/B IDs, transcripts, AI metadata, source/search fields,
predictions or example answers are embedded. A coordinator-only mapping is in
`private/key.csv`. Keep the mapping, repository, study guides and model results
away from raters. Only share each person's own rater directory, including neutral media.

All 112 required videos are now attached to each of the three existing packets.
All 336 copies match their original source hashes. The first packet passed browser
decoded-readiness checks for all 112 videos, playback advancement and empty CSV export;
the other packets contain byte-identical media and the same interface. Sheets require
playable media and a full-view confirmation before saving. Disclose to the mentor that
previously exposed team members may remember prior labels. Neutral IDs cannot undo prior exposure; independent new
reviewers are preferable where feasible. Record prior exposure and reviewer roles.

1. Freeze definitions and all 112 IDs before annotation. Labels: promotional,
   preventive, unclear_mixed, excluded. Do not force ambiguous items into binary labels.
2. Each person watches full videos independently, supplies label/confidence/reason,
   and exports their CSV. No AI suggestions, discussion or looking up old answers.
3. Coordinator hashes and retains original exports. Run agreement before adjudication;
   no dropping disagreements. The script requires all 112 items from three unique
   raters, rejects blank templates, and reports Fleiss kappa, pairwise Cohen kappa,
   agreement/prevalence and disagreements. Undefined kappa is reported as null.
4. Only afterward adjudicate disagreements with a named reviewer, reason and date.
   Preserve all three original answers. Agree with the mentor how prior annotators
   participate in adjudication. A score alone does not establish semantic validity.
5. Revised labels require a new versioned manifest and new evaluation, never silent
   edits to historical files. Compare label changes and model consequences explicitly.

Attachment already completed (112 attached, 0 missing); do not regenerate packets.
Commands from the project root:

```powershell
.\.venv-cpu\Scripts\python.exe -m research_validation.annotation attach-media --packet research_audit/annotations/round1 --videos ad_dataset/videos
.\.venv-cpu\Scripts\python.exe -m research_validation.annotation agreement --packet research_audit/annotations/round1 --files <rater1.csv> <rater2.csv> <rater3.csv> --out research_audit/annotations/agreement_round1
```

The HTML uses browser-local storage; export CSV before switching browsers/profiles.
Do not share a browser profile between raters. Test a save/export locally before the
real session. Generated blank templates contain no human responses.

## Genuinely unseen holdout, frozen before predictions

Target 20-30 ads initially if feasible; report scarcity and sample sizes honestly.
Humans collect permitted videos independently of model predictions and seek diversity
in product, language, source/style and difficult message/style combinations. Avoid
selecting only ads expected to succeed. No automated video download is authorized.

Before viewing predictions, coordinator and mentor must:

- Fix inclusion/exclusion rules, language scope, sample target and label definitions.
  Include hard/non-institutional preventive ads and underrepresented products where
  genuine examples exist. No outcome-based language exclusions.
- Record source URL/video ID, collection date, country evidence, brand aliases,
  campaign, rights/use basis, duration, source/product/language and content hashes.
- Compare against all historical videos, brand families and campaigns, including
  excluded examples and Round 4. Humans inspect near-duplicates, edits and reuploads.
  Groups must be disjoint from all data used to develop/select/train the model.
- Obtain three independent blinded video labels, calculate agreement and adjudicate.
  Freeze manifest, labels, exclusions/reasons and hashes before prediction.
- Freeze one model/artifact hash and threshold 0.5; main model remains TF-IDF+CLIP.
  Record extraction versions and text correction rules before extraction/predictions.
  Do not use this holdout to select TF-IDF versus E5 or retrain on its examples.
- Evaluate once, report all included examples and failures, class metrics/confusion,
  sample sizes and suitable small-sample uncertainty. Explain any protocol deviations.

The existing `model_all.joblib` is a possible frozen demonstration model, not
independently validated. Choose the final paper model with the mentor before a fresh
holdout. If human labels/data are unavailable, mark these gates PENDING; the college
presentation can still demonstrate a reproducible research baseline transparently.

## Exact packet distribution paths (restoration complete)

Give each reviewer ONLY their corresponding entire folder, including `media/`,
`index.html`, `responses_template.csv`, and `REVIEWER_INSTRUCTIONS.txt`:

- Reviewer 1: `<repository-root>/research_audit/annotations/round1/rater_1/`
- Reviewer 2: `<repository-root>/research_audit/annotations/round1/rater_2/`
- Reviewer 3: `<repository-root>/research_audit/annotations/round1/rater_3/`

Each contains 112 videos totaling 1,589,652,640 bytes (about 1.48 GiB), plus the
small interface/instruction files. Do not share the parent `round1` folder or `private/`.
Do not rename neutral media files. Reviewers use separate browser profiles/computers.
They may open index.html in Chrome/Edge; if local-file behavior is restricted, run
`python -m http.server 8766 --bind 127.0.0.1` from inside their own folder, then
open http://127.0.0.1:8766. Keep the same profile/origin throughout a session.

Watch each full clip, label independently, give a reason, save, and export often.
Submit the completed `rater_1_responses.csv`, `rater_2_responses.csv` or
`rater_3_responses.csv` to the coordinator. The UI smoke export in Downloads is
header-only and is NOT human annotation data. Completed-response saving/export
requires actual human work; no labels were supplied during our browser checks.

Human semantic review and adjudication remain pending. Five candidate duplicate
pairs are listed in `media_restore_v1/duplicate_review.csv`; the coordinator should
review them without exposing model outputs to blind raters. No labels, groups,
exclusions or frozen evaluation folds were changed by video restoration.

## Reviewer quick start

1. Receive only your assigned rater folder. Keep media/, index.html and instructions together.
2. Open index.html in Chrome/Edge. If file access is restricted, open a terminal inside
   your own folder, run `python -m http.server 8766 --bind 127.0.0.1`, then visit
   http://127.0.0.1:8766. Keep the same browser profile and address for all sessions.
3. Select a neutral ID. Watch the entire video with audio, independently.
4. Select the appropriate label and confidence, write your reason, confirm full viewing,
   and click Save this response. Check that the saved counter increases.
5. Export my responses after each session. Saving uses browser-local storage; exporting
   creates a CSV backup. A page refresh should retain saved answers in the same profile.
6. At 112/112 saved, export again and send the final rater-specific CSV to the coordinator.
   Do not edit neutral IDs or consult other reviewers. Report unclear/unplayable clips.
7. Coordinator retains raw exports, computes agreement BEFORE discussion, and only then
   conducts adjudication. No agreement score exists until genuine reviews are complete.

## Holdout collection and freeze checklist

- Mentor/coordinator first sign a dated protocol targeting approximately 20–30 NEW ads,
  with fixed language/date/geography and inclusion rules. Log every candidate and exclusion;
  do not choose examples based on model success. Do not force nonexistent product/class cells.
- Use permitted sources. Record URL, source video hash, date, rights basis, brand family,
  campaign, language, product and source/style. Templates are in holdout_preparation/.
- Compare against ALL 134 historical register entries, including exclusions/Round 4,
  aliases and reuploads. Review content, not filenames alone. Reject any overlap with
  development/training groups; document new-set relationships as connected groups too.
- Coordinator creates a NEW neutral-ID packet for the holdout only after its candidate
  list is fixed. Do NOT run the existing `annotation prepare` command: it selects the
  original 112. New holdout packet creation awaits actual files and the frozen manifest.
- Three unexposed reviewers independently label videos. The agreement command can operate
  on another packet manifest with three rater IDs and neutral IDs; it is not inherently
  limited to 112. Retain raw exports, calculate agreement, adjudicate, record exclusions.
- Freeze the adjudicated binary subset with BOTH classes and report all ambiguous/excluded
  examples separately. Freeze group review, raw annotation evidence, agreement, labels,
  exclusions, model SHA-256, extraction/code versions and threshold 0.5 BEFORE predictions.
- `freeze.json.example` is an intentionally incomplete contract, NOT a valid freeze.
  Copy to a private holdout bundle, fill genuine reviewer/mentor evidence and UTC timestamp,
  and SHA-256 hash every frozen file into `files`. Store all referenced evidence inside
  the bundle. Include model hash and recorded preprocessing policy. Publish the freeze
  to the mentor or other dated record; local timestamps alone cannot prove chronology.
- Run preflight only: `.\.venv-cpu\Scripts\python.exe -B -m research_validation.holdout --bundle <bundle>`
- After preflight and mentor sign-off, generate predictions ONCE with the frozen model
  and extraction procedure. Do not retrain/select models or tune thresholds on this set.
  Save JSON with `created_at_utc`, `model_sha256`, `freeze_sha256`, and `predictions`
  containing exactly one `{neutral_id, p_promotional}` per frozen included item.
- Score only then: `.\.venv-cpu\Scripts\python.exe -B -m research_validation.holdout --bundle <bundle> --predictions <predictions.json> --out <new-output-directory>`
  The scorer checks hashes, IDs, classes, provenance and chronology, refuses existing
  output directories, and saves individual predictions, class metrics/confusion, accuracy
  and macro-F1. It cannot authenticate human identity or discover semantic group overlap;
  those remain signed human-review gates. Report small sample/group counts and uncertainty
  appropriately; no independent-ad confidence claim when ads share groups.

Current readiness: agreement implementation already tested; holdout scorer and negative
preflight checks prepared. No genuine holdout exists yet, no valid freeze was fabricated,
no predictions generated and no final evaluation executed. Real-data end-to-end validation
remains pending the team's files and approvals.
