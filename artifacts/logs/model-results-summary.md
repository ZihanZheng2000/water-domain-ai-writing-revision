# Model Results Summary

## Status

- stage: Model
- status: completed for demo-scale corpus
- run date: 2026-06-02

## Corpus Completion

The success-driven rule was used: candidate links do not count. Only locally saved and text-extracted records count.

| Corpus group | Target | Actual usable texts | Status |
|---|---:|---:|---|
| water | 500 | 500 | complete |
| environmental near-neighbor | 500 | 500 | complete |
| general academic | 500 | 557 | complete |
| total human corpus | 1,500 | 1,557 | complete |
| AI machine baseline | 500 | 535 staged, 500 used in section manifest | complete |

## Human Corpus Sources Actually Used

| Group | Journal | Usable texts |
|---|---|---:|
| water | Hydrology and Earth System Sciences | 100 |
| water | Frontiers in Water | 100 |
| water | npj Clean Water | 100 |
| water | Environmental Science: Water Research & Technology | 100 |
| water | PLOS Water | 100 |
| environmental | Atmospheric Chemistry and Physics | 100 |
| environmental | Biogeosciences | 100 |
| environmental | Earth System Science Data | 100 |
| environmental | Environmental Sciences Europe | 100 |
| environmental | Frontiers in Environmental Science | 100 |
| general | Nature Communications | 100 |
| general | Scientific Reports | 100 |
| general | PLOS ONE | 100 |
| general | Royal Society Open Science | 100 |
| general | RSC Advances | 100 |
| general | eLife | 57 |

Some originally preferred top journals remained in the metadata candidate pool but were not used in the final successful-text count because direct full-text retrieval was blocked or unreliable in this environment.

## AI Baseline

Primary public AI baseline:

- dataset: `CogniSAL/MDAIGT`
- split: `train_academic_articles`
- staged rows: 1,100
- labels: 535 machine, 565 human
- used in model: first 500 machine passages

## Model Inputs and Outputs

| Artifact | Description |
|---|---|
| `artifacts/corpus/download_log.csv` | success/failure log for full-text retrieval |
| `artifacts/corpus/raw/` | raw downloaded sources |
| `artifacts/corpus/text/` | extracted plain text |
| `artifacts/corpus/section_manifest.csv` | section/passages manifest, 5,838 rows |
| `artifacts/corpus/sections/` | section-level text files |
| `artifacts/tables/unigram_frequencies.csv` | unigram frequency by corpus group |
| `artifacts/tables/phrase_frequencies.csv` | bigram and trigram frequency by corpus group |
| `artifacts/tables/per_journal_frequency_profiles.csv` | per-journal frequency profiles |
| `artifacts/tables/water_keyness_terms.csv` | water-over-human-control keyness |
| `artifacts/tables/environment_over_water_terms.csv` | environmental-over-water terms |
| `artifacts/tables/general_over_water_terms.csv` | general-over-water terms |
| `artifacts/tables/ai_over_water_phrases.csv` | AI-over-water phrase candidates |
| `artifacts/tables/water_over_ai_phrases.csv` | water-over-AI phrase candidates |
| `artifacts/tables/collocation_patterns.csv` | water-domain collocation patterns |
| `artifacts/tables/vocabulary_filter_report.csv` | stopword, artifact, and AI-topic filters |
| `artifacts/figures/water_keyness_top20.svg` | top water keyness chart |
| `artifacts/figures/ai_over_water_phrases_top20.svg` | top AI-over-water phrase chart |

## Model Summary

`artifacts/tables/model_run_summary.csv` reports:

| Group | Sections/passages | Tokens | Types |
|---|---:|---:|---:|
| ai_machine | 500 | 64,119 | 6,972 |
| environmental | 2,072 | 2,364,244 | 69,584 |
| general | 1,502 | 1,100,039 | 54,123 |
| water | 1,764 | 1,756,284 | 57,149 |

## Example Findings

Early water-distinctive terms include:

- `piped`
- `desalination`
- `post-wildfire`
- `wqi`
- `handwashing`
- `water-quality`
- `swat`

Early AI-over-water phrase candidates include:

- `key findings indicate`
- `key findings reveal`
- `key findings include`
- `conclusion highlights`
- `significant implications understanding`
- `contribute deeper understanding`
- `methodology employed involves`
- `utilizing combination`

These are candidates for writing-stage review, not automatic replacement rules.

## Caveats

- This is a demo-scale corpus model, not the final publishable corpus study.
- Some top-journal sources were blocked by publisher retrieval behavior and were replaced by OA-friendly sources to satisfy the actual 1,500-text corpus requirement.
- Section parsing is heuristic. The model uses both section-level and full-text-derived segments, with quality markers in `section_manifest.csv`.
- AI baseline is public general academic AI writing, not water-specific AI writing. User-provided AI water manuscripts can be added later for task-specific calibration.
- The lexical tables are evidence inputs. Human/domain review is still needed before turning any item into a hard writing rule.

## Handoff to Writing Stage

The Writing stage should use:

1. `water_keyness_terms.csv` to identify water-domain lexical preferences.
2. `water_over_ai_phrases.csv` to identify phrases AI may underuse.
3. `ai_over_water_phrases.csv` to flag generic AI-style expressions.
4. `collocation_patterns.csv` to revise local word combinations around water-domain terms.
5. `vocabulary_filter_report.csv` to avoid using extraction artifacts or topic-only terms as revision rules.

