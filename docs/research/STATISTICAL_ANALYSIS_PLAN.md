# Prospective statistical plan for mentor approval

Status: prepared, **not executed or preregistered**. No genuine holdout labels or predictions exist. Existing corrected results are reused unchanged. Adopting this plan must precede predictions; do not retrofit a favorable uncertainty procedure.

1. Estimand: accuracy and macro-F1 on a deliberately documented, convenience-collected 20-30-ad holdout, not a national population estimate. Freeze the final main TF-IDF+CLIP artifact, threshold strictly greater than.5, feature/text policy and all inclusion/exclusion rules. Report collection coverage and failures. Do not select E5 or thresholds using holdout outcomes.
2. Prefer one ad per new connected group to maximize independent information. If several ads belong to one campaign/brand group, keep that relation and report both n_ads and n_groups. Translations/re-edits must not count as unrelated evidence. Verify no relation to any of 134 historical records, including excluded/unclear items.
3. Before adjudication, report three-rater Fleiss kappa across all four categories, pairwise Cohen kappa, raw agreement, prevalence and disagreements. Undefined kappa stays undefined. Do not exclude disagreements to improve agreement. After adjudication retain reasons, raw labels and excluded/mixed items. A forced binary or previously exposed rater process must be disclosed.
4. Score once with exact-ID coverage. Report confusion matrix, both class support/precision/recall/F1, macro-F1 and accuracy. Report n_correct/n, class balance and each individual prediction; do not hide failed extraction. The mentor must fix whether a failure counts as failure/abstention and report coverage before observing results.
5. If exactly one item per independently sampled group, give a95% Wilson accuracy interval with its sampling caveat. The convenience sample still limits generalization. With related items, do not use an independent-ad Wilson interval as the primary uncertainty claim. A group-resampling percentile bootstrap (fixed seed 0,2,000 resamples of whole groups, all member ads retained) is a possible descriptive sensitivity analysis after approval. Fix both labels for macro-F1, report resamples lacking a class, group counts and degeneracy. Tiny samples or perfect predictions can produce misleadingly narrow bootstrap intervals; never present these as proof of certainty.
6. Do not apply a t-test to25 overlapping CV folds or treat 560 repeated OOF predictions as independent. No significance claim is needed for the present exploratory paper. Any future paired model comparison must be preregistered at the independent-group level, with multiplicity and sample-size limitations, rather than chosen after inspecting rankings.
7. Hash manifest, media, transcripts, model, extraction code/config, raw reviewer exports, agreement, adjudication and exclusions. Include those hashes in the bundle's `files` or hashed provenance records. Preserve freeze.json hash in the prediction package and obtain an external dated mentor receipt. Local timestamps alone cannot prove prospective freezing.

Prepared commands (substitute only genuine paths; do not run placeholders):

```powershell
& $ResearchPython scripts/run_preserved_env.py --env cpu -m research_validation.annotation agreement --packet <private-packet> --files <rater1.csv> <rater2.csv> <rater3.csv> --out <new-agreement-dir>
& $ResearchPython scripts/run_preserved_env.py --env cpu -m research_validation.holdout --bundle <frozen-human-bundle>
# Only AFTER freeze, approved extraction and one inference pass:
& $ResearchPython scripts/run_preserved_env.py --env cpu -m research_validation.holdout --bundle <frozen-human-bundle> --predictions <predictions.json> --out <new-result-dir>
```

The present scorer produces point estimates and class reports; it does not implement the proposed uncertainty analysis or authenticate reviewer identities. Those steps must be implemented/tested once the mentor selects the design, before final predictions. This is an explicit remaining dependency, not claimed complete scientific validation.
