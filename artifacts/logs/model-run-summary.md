# Model Run Summary

## Run Status

- run date: 2026-06-01
- stage: metadata collection and retrieval feasibility probe
- status: success-driven full-text download started

## Completed

| Task | Output | Result |
|---|---|---|
| create corpus scripts | `artifacts/code/` | complete |
| collect source metadata | `artifacts/corpus/sources.csv` | complete |
| collect article metadata | `artifacts/corpus/metadata.csv` | complete: 1,500 candidate article records |
| record skipped records | `artifacts/corpus/metadata_failures.csv` | complete: 24 skipped general-corpus records |
| probe text-source URLs | `artifacts/corpus/text_source_probe.csv` | complete: 60 URL probes, 11 direct successes |
| search AI baseline candidates | `artifacts/corpus/ai_baseline_candidates.csv` | complete: candidate list created |
| stage public AI academic baseline sample | `artifacts/corpus/ai_baseline/cognisal_mdaigt_academic_sample.csv` | complete: 500 rows, 255 machine and 245 human |
| success-driven full-text download | `artifacts/corpus/raw/`; `artifacts/corpus/text/`; `artifacts/corpus/download_log.csv` | started: 200 unique usable full texts extracted |

## Human Corpus Metadata

| Corpus | Journals | Records |
|---|---|---:|
| water | Water Resources Research; Journal of Hydrology; Advances in Water Resources; Water Research; Hydrology and Earth System Sciences | 500 |
| environmental near-neighbor | Environmental Science & Technology; Environment International; Environmental Research; Environmental Pollution; Journal of Environmental Management | 500 |
| general academic | Nature Communications; Science Advances; PNAS; eLife; Scientific Reports | 500 |

## Important Finding

OpenAlex metadata collection is stable as a candidate pool, but candidate links do not count as corpus articles. The success-driven rule is now active: only articles saved to `raw/` and extracted to usable text in `text/` count toward the corpus.

Current actual usable full-text count:

| Journal | Unique usable texts |
|---|---:|
| Hydrology and Earth System Sciences | 100 |
| Nature Communications | 100 |
| Total | 200 |

Direct naive URL retrieval is not sufficient for all publishers. The successful first full-text batch came from HESS and Nature-style HTML. Elsevier, ACS, PNAS, and some Wiley links require source-specific retrieval adapters.

This confirms the plan's decision to prefer structured HTML/XML/JATS and treat PDF as fallback.

## AI Baseline Status

Public AI baseline candidates were identified. The strongest immediate candidate is `CogniSAL/MDAIGT`, which has a `train_academic_articles` split with `text` and `label` columns.

Current staged sample:

- dataset: `CogniSAL/MDAIGT`
- split: `train_academic_articles`
- rows staged: 500
- label counts: 255 `machine`, 245 `human`

The next run should either continue staging more rows from this dataset with retry/backoff or add a second public scientific/abstract-level dataset such as `PursuitOfDataScience/arxiv-llama4-maverick-abstract`.

## Next Technical Steps

1. Build a success-driven downloader that continues until 100 usable full texts per journal are saved.
2. Build source-specific full-text adapters:
   - Nature/Springer HTML/PDF
   - eLife JATS/XML
   - Copernicus HTML/PDF
   - Wiley PDF-direct or HTML
   - Elsevier OA landing pages
   - ACS article pages
   - PNAS article pages
3. Add article-level exclusion filters for the general academic corpus using title, abstract, and concepts.
4. Extract and save section-level text:
   - Abstract
   - Introduction
   - Methods
   - Results
   - Discussion
5. Continue staging AI baseline to reach 500 usable machine-labeled AI academic samples.
6. Run first lexical feature extraction only after section extraction quality is acceptable.

## Commands Run

```powershell
python artifacts\code\collect_metadata.py
python artifacts\code\probe_text_sources.py
python artifacts\code\find_ai_baseline_candidates.py
python artifacts\code\stage_ai_baseline.py
python artifacts\code\download_full_text.py --journal "Hydrology and Earth System Sciences" --max-attempts 40
python artifacts\code\download_full_text.py --journal "Nature Communications" --max-attempts 30
```
