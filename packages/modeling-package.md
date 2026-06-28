# Model Package

## Model Stage Status

- status: completed for demo-scale corpus
- model-stage purpose: build and analyze the demo corpus for water-domain lexical calibration
- approved demo scale: 500 successfully downloaded/extracted water articles, 500 successfully downloaded/extracted environmental near-neighbor articles, 500 successfully downloaded/extracted general academic articles, and 500 usable AI-machine baseline texts

## Model Objective

Run the computational part of the corpus study:

1. collect legally accessible article metadata and full text
2. extract section-level text from Abstract, Introduction, Methods, Results, and Discussion
3. clean and filter tokens
4. calculate word, phrase, keyness, and collocation statistics
5. produce tables that can become a water-domain lexical revision skill

## Demo Corpus Inputs

| Corpus | Journals or sources | Target size | Status |
|---|---|---:|---|
| water | OA-friendly water corpus, including HESS, Frontiers in Water, npj Clean Water, ESWRT, and PLOS Water | 500 successful full texts | complete |
| environmental near-neighbor | OA-friendly environmental corpus | 500 successful full texts | complete |
| general academic | OA-friendly general corpus | 557 successful full texts | complete |
| AI baseline | CogniSAL/MDAIGT public academic AI split | 535 machine texts staged; 500 used | complete |

## Data Collection Tasks

| Task | Output artifact | Status |
|---|---|---|
| collect source metadata | `artifacts/corpus/sources.csv` | complete |
| collect article metadata | `artifacts/corpus/metadata.csv` | complete |
| download or extract structured full text | `artifacts/corpus/raw/` | complete for demo |
| parse section text | `artifacts/corpus/sections/` | complete |
| stage public AI baseline and user AI manuscripts | `artifacts/corpus/ai_baseline/` | complete for public AI baseline |
| record download failures | `artifacts/corpus/download_log.csv` | complete |

## Analysis Tasks

| Task | Output artifact | Status |
|---|---|---|
| vocabulary filtering | `artifacts/tables/vocabulary_filter_report.csv` | complete |
| per-journal frequency profiles | `artifacts/tables/per_journal_frequency_profiles.csv` | complete |
| unigram frequencies | `artifacts/tables/unigram_frequencies.csv` | complete |
| bigram/trigram frequencies | `artifacts/tables/phrase_frequencies.csv` | complete |
| water keyness | `artifacts/tables/water_keyness_terms.csv` | complete |
| environment-over-water terms | `artifacts/tables/environment_over_water_terms.csv` | complete |
| general-over-water terms | `artifacts/tables/general_over_water_terms.csv` | complete |
| AI-over-water phrases | `artifacts/tables/ai_over_water_phrases.csv` | complete |
| water-over-AI phrases | `artifacts/tables/water_over_ai_phrases.csv` | complete |
| collocation patterns | `artifacts/tables/collocation_patterns.csv` | complete |
| writing-oriented verbs | `artifacts/tables/writing_oriented/writing_verbs_water_vs_controls.csv` | complete |
| writing-oriented descriptive adjectives | `artifacts/tables/writing_oriented/descriptive_adjectives_water_vs_controls.csv` | complete |
| writing-oriented hedges/boosters | `artifacts/tables/writing_oriented/hedges_boosters_water_vs_controls.csv` | complete |
| writing-oriented phrase frames | `artifacts/tables/writing_oriented/writing_phrase_patterns_by_group.csv` | complete |
| AI-over-water writing markers | `artifacts/tables/writing_oriented/ai_vs_water_writing_markers.csv` | complete |
| revision rule candidates | `artifacts/tables/writing_oriented/revision_rule_candidates.csv` | complete |

## Vocabulary Filtering Plan

Filtering should remove low-information words while preserving meaningful water-domain terminology.

| Filter layer | Action |
|---|---|
| standard stopwords | remove |
| punctuation, isolated numbers, citation markers | remove |
| extraction artifacts | remove |
| very common general academic words | track separately unless contrastive |
| water-domain terms | retain even if frequent |
| ambiguous high-frequency terms | send to manual review |

## Text Acquisition Plan

Prefer directly parseable text over PDF extraction.

| Priority | Source format | Use |
|---|---|---|
| 1 | JATS/XML | best for section-aware extraction |
| 2 | structured HTML | good for section-aware extraction |
| 3 | plain text | usable if section headings are preserved |
| 4 | PDF | fallback when structured text is unavailable |
| 5 | abstract only | fallback, marked separately and excluded from full-text-only runs |

Every record should store `text_source_format` so PDF-derived text can be analyzed separately or excluded if extraction quality is poor.

## Success-Driven Corpus Rule

Candidate links do not count as corpus articles. An article counts toward the 500-per-group demo only when:

1. a raw full-text source is saved locally in `artifacts/corpus/raw/`;
2. the source is legally accessible open text, HTML, XML/JATS, or PDF fallback;
3. text can be extracted into usable plain text;
4. at least Abstract is available, and preferably Introduction/Methods/Results/Discussion are identifiable;
5. the article is logged as `download_status=success`.

The downloader should continue collecting additional candidates and attempting retrieval until each selected journal reaches 100 successful articles or is explicitly marked infeasible.

## Model Gate Decision

- decision: approve revised writing-oriented outputs for skill construction; do not use the earlier noun-heavy keyness figures as paper results
- demo corpus complete? yes
- section parsing quality: usable heuristic parse; review section quality flags before section-specific claims
- top lexical signal plausible? yes for writing-oriented verbs, descriptive adjectives, hedges/boosters, and phrase frames; earlier broad keyness tables remain useful only as diagnostics
- unresolved download concerns: top-journal blocked sources remain in metadata but were not needed for demo completion
- handoff notes: use `writing-oriented-results-summary.md` and the tables in `artifacts/tables/writing_oriented/` as the main handoff for the revision skill
