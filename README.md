# Indian Addiction-Related Video Advertisement Classification

Research internship project distinguishing **promotional** and **preventive** messages using text, sampled images and late fusion. The application and verified internal evaluation are ready for team/mentor review. Independent generalization and publication acceptance are not claimed.

**Team review:** [Pull request #1](https://github.com/pritee175/Add_Research-/pull/1) targets `main` from `codex/research-validation`. No merge or force push has been performed.

## Latest deliverables

| Deliverable | Link |
|---|---|
| Final IEEE-style paper, 8 December 2026 | [PDF](docs/papers/2026-12-08/RESEARCH_PAPER.pdf), [LaTeX](docs/papers/2026-12-08/RESEARCH_PAPER.tex), [editable text](docs/papers/2026-12-08/RESEARCH_PAPER.md) |
| Final project report | [PDF](docs/reports/2026-12-08/PROJECT_REPORT.pdf), [text](docs/reports/2026-12-08/PROJECT_REPORT.md) |
| Previous manuscripts | [Chronological archive](docs/papers/README.md) |
| Architecture | [SVG](docs/papers/2026-12-08/architecture.svg), [PDF](docs/papers/2026-12-08/architecture.pdf) |
| Experiments and comparison tables | [Exact results](docs/evaluation/verified_results.csv), [methodology and evidence](docs/evaluation/README.md) |
| Application and handover | [Demonstration](docs/handover/DEMONSTRATION.md), [handover](docs/handover/README.md), [excluded materials](docs/handover/EXCLUSIONS.md) |
| Test evidence and progress | [Testing](docs/testing/README.md), [PROJECT_PROGRESS.md](PROJECT_PROGRESS.md) |

The paper is for mentor review. Author details, disclosures and venue-specific formatting need approval. Its PDF is an inspected IEEE-style rendering; the editable IEEEtran source was not compiled during finalization.

## Dataset and methodology

The register has 134 candidate entries; 112 binary-labeled ads are analyzed: 71 promotional and 41 preventive. Retained product counts: tobacco44, alcohol36, pan masala29, elaichi3. The team reported manually verifying all112 initially AI-assisted labels without corrections. Individual independent reviewer records were unavailable; **no agreement score is claimed**.

The main model uses word/character TF-IDF and frozen CLIP ViT-L/14 features, balanced logistic-regression heads and equal probability averaging. Frozen multilingual E5 is a comparison representation. Product/source metadata are diagnostic inputs only.

Corrected evaluation uses71 connected groups, five repetitions of five folds, both classes in every test fold and zero overlap of known related groups. Unknown semantic relationships can remain.

| Method | Historical macro-F1 | Corrected macro-F1 | Corrected accuracy |
|---|---:|---:|---:|
| TF-IDF | 0.9225 | 0.9487 | 0.9549 |
| CLIP | 0.9146 | 0.9216 | 0.9270 |
| TF-IDF + CLIP, main | 0.9580 | 0.9735 | 0.9766 |
| E5 + CLIP, comparison | 0.9932 | 0.9900 | 0.9910 |
| Product-only diagnostic | — | 0.8191 | 0.8300 |
| Source-only diagnostic | — | 0.8622 | 0.8841 |

These are dependent repeated-CV summaries, not independent test accuracy. Original Round4 fusion remains12/14; post-result filtered11/11 is selective. Historical fixed-test15/15 does not establish perfect generalization. Unsupported CNN comparison numbers are excluded from the final paper.

## Run the application

On the existing project computer with preserved packages:

```powershell
.\Start-Demo.ps1
# Or supply an existing Python 3.12 interpreter:
.\Start-Demo.ps1 -PythonPath 'C:/path/to/python.exe'
```

Open http://127.0.0.1:8765. `-CpuOnly` selects stored-results/live-text operation. The launcher installs nothing, downloads no models and retrains nothing. See the [demo guide](docs/handover/DEMONSTRATION.md) for fresh CPU setup and required local assets.

Stored cards reveal historical outputs; live text runs actual inference. Live video needs local CLIP weights and permitted videos. Fusion requires manually supplied transcript/screen text; automatic ASR/OCR is not integrated. CPU inference can take several minutes. The [offline fallback](research_audit/offline_demo.html) is explicitly stored-only.

## Limitations and future work

Small size, product/source confounding, incomplete independent annotation evidence, language imbalance, post-result exclusions and historical/live frame-sampling differences limit the findings. Independent unseen evaluation, duplicate adjudication and validated automatic speech/screen-text extraction remain future work. Acquisition and new experiments have stopped for this internship handover.

## Contributors

| Member | Documented contribution |
|---|---|
| **Ankita Narsing Lomte** ([AnkitaLomte26](https://github.com/AnkitaLomte26)) | Directed the documented validation and finalization workflow: evaluation corrections, application verification, evidence-preserving documentation, manuscript/handover preparation and this GitHub handover, with disclosed AI assistance. New commits use her identity; prior work is not reattributed. |
| **Pritee Karpe** ([pritee175](https://github.com/pritee175)) | Team repository maintainer. Existing history records her account's dataset, baseline/evaluation and documentation contributions. Those commits and authorship are preserved. |
| **Tanvi Mulik** | Named project collaborator and manuscript coauthor in the original documents. Available records do not establish a separate individual task allocation; none is invented. |

All three are credited in the original manuscript. Label verification was reported collectively, without individual reviewer-response attribution. This is not a finalized journal contribution statement.

**Mentor:** Rashmi Apte is separately acknowledged as the project guide/mentor in the original manuscript. Publication authorship remains for author/mentor approval.

AI assistance supported implementation, verification, documents and this handover. The team remains responsible for review and disclosure.

## Sharing and preservation

The user approved public sharing of the curated papers, reports, code and documentation on11December2026. This handover adds no videos/audio, private reviewer records, credentials, new model weights or bulk archives. Existing upstream content/history is preserved; no teammate artifacts are silently removed or reattributed. See [exclusions](docs/handover/EXCLUSIONS.md).

Do not overwrite historical outputs, tune against reported scores or describe prepared validation scripts as completed independent evaluation. Public papers do not grant redistribution rights to third-party media.
