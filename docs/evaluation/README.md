# Evaluation evidence

[Exact 13-method comparison](verified_results.csv) is the primary table. [Protocol](../research/PROTOCOL.md), [results discussion](../research/RESULTS.md), [figures](figures/) and [paper claim corrections](../research/PAPER_CLAIM_VERIFICATION.md) explain the evidence.

Repository-relative immutable outputs:

- `research_audit/runs/historical_v2/`: authoritative historical reproduction, summary, fold metrics and per-ad predictions.
- `research_audit/runs/corrected_v1/`: completed corrected evaluation on frozen folds.
- `research_audit/folds/corrected_v1/`: frozen fold manifest and connected groups.
- `research_audit/tables/`: comparisons, errors and subgroup tables.
- `research_audit/archive/manifest.json`: original artifact fingerprint list; the private bulk archive is excluded.

The run `COMPLETE.json` fingerprints bind the unchanged summaries/predictions. Original run configurations contain workstation paths and remain local; `provenance/*_config.public.json` are explicitly redacted copies with portable paths. They are not represented as byte-identical originals. No metrics or folds were changed for this handover.

Repeated folds are dependent; SD is not a confidence interval. Product/source shortcuts and historical label provenance remain limitations. Original14-ad Round4 is retained. Prepared prospective scripts/statistical plans are **future work**, not executed independent validation.
