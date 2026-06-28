# Corpus Protocol

## Purpose

This protocol defines how to build a small corpus for studying water-domain wording. The goal is not to summarize article content, but to identify lexical patterns that can guide revision of AI-written manuscripts.

## Corpus Groups

### Water Corpus

Use recent research articles from mainstream water journals. Candidate journals include:

- Water Research
- Water Resources Research
- Journal of Hydrology
- Advances in Water Resources
- Environmental Science: Water Research & Technology

### Comparison Corpora

Use several comparison corpora, because each one answers a different question.

| Corpus | Role |
|---|---|
| near-neighbor environmental corpus | Controls for environmental science language that overlaps with water science. |
| general academic science corpus | Controls for broad scientific wording that is not water-specific. |
| AI baseline corpus | Controls for generic AI-style academic phrasing. |

The near-neighbor environmental corpus should not be treated as the only contrast. It is close to water science, so it may hide the generic wording problem the project is meant to detect.

## AI Baseline Design

The AI baseline should use public datasets first.

| Source | Use case | Risk |
|---|---|---|
| public AI-written academic/scientific datasets | main baseline for generic AI writing | may not be water-specific |
| user-provided complete AI manuscripts | closest to the real revision task | may be too small or topic-specific, but very useful as a supplement |
| controlled AI-generated water-topic passages | optional supplement if public data are too general | costs tokens and depends on prompt design/model behavior |

For controlled AI passages, use only a small supplement and fixed prompts matched to manuscript section and broad topic. For example:

- "Write an academic abstract about water quality monitoring."
- "Write an introduction paragraph about wastewater treatment and emerging contaminants."
- "Write a discussion paragraph about hydrological drought and climate variability."

For user-provided complete AI manuscripts, preserve document-level metadata and split the manuscript into comparable sections when possible. Record source, model if known, date if known, section target, and topic for every AI text unit. Do not mix AI baseline text with human-written corpora.

## Sampling Rules

| Field | Rule |
|---|---|
| year range | articles published within the last 20 years |
| article type | research articles only |
| sample size | approved demo: 500 articles per human-written corpus group; full target: 1,000 articles per group; AI baseline demo: 300-500 passages |
| full text | legally accessible open full text only |
| fallback | use abstracts only if full text is unavailable and mark `text_scope=abstract_only` |
| sections | preserve section labels when possible |

## Target Corpus Scale

| Corpus group | Target size | Selection rule |
|---|---|---|
| water demo | 5 journals x 100 research articles = 500 articles | representative water-domain journals, including WRR, Journal of Hydrology, and Advances in Water Resources |
| environmental_near_neighbor demo | 5 journals x 100 research articles = 500 articles | environmental journals excluding water-specialized journals |
| general_academic demo | 5 journals x 100 research articles = 500 articles | broad academic science journals excluding water and environmental articles |
| ai_baseline demo | 300-500 passages | public AI-written academic/scientific datasets first; user drafts or generated water-topic passages only as supplements |
| water | 10 journals x 100 research articles = 1,000 articles | mainstream water-domain journals |
| environmental_near_neighbor | 10 journals x 100 research articles = 1,000 articles | environmental journals excluding water-specialized journals |
| general_academic | 10 journals x 100 research articles = 1,000 articles | broad academic science/engineering journals excluding water and environmental fields |
| ai_baseline | about 1,000 passages | public AI-written academic/scientific datasets first; user drafts or generated water-topic passages only as supplements |

Candidate metadata does not count toward the corpus. Counts refer to successfully downloaded or extracted usable full texts. If access, runtime, or cleaning quality becomes limiting, use a reduced matched design rather than reducing only one corpus group.

## Success Criteria

An article counts toward the demo only if:

- a raw source file is saved locally;
- the source is legally accessible;
- extracted text is usable for lexical analysis;
- article metadata records `download_status=success`;
- duplicate DOI/title checks pass.

The collection process should continue past the first 100 candidate links for a journal if some links fail. Stop only after 100 successful usable articles per journal, or after a documented infeasibility decision.

## Metadata Schema

`artifacts/corpus/metadata.csv`

| Column | Description |
|---|---|
| corpus_group | `water` or `comparison` |
| corpus_subgroup | `water`, `environmental_near_neighbor`, `general_academic`, or `ai_baseline` |
| journal | journal name |
| year | publication year |
| title | article title |
| doi | DOI if available |
| url | source URL |
| article_type | research article / review / other |
| text_scope | full_text / abstract_only |
| text_source_format | xml / jats / html / txt / pdf / abstract |
| section_parse_quality | high / medium / low |
| notes | sampling or extraction notes |
| prompt | AI prompt if `corpus_subgroup=ai_baseline` |
| model | AI model if `corpus_subgroup=ai_baseline` |
| ai_text_unit | paragraph / section / full_manuscript |
| ai_source_type | public_dataset / user_manuscript / generated_supplement |

## Full-Text Acquisition Order

Use this order for article text acquisition:

1. JATS/XML full text
2. structured publisher HTML
3. clean plain text
4. PDF
5. abstract-only fallback

PDF is allowed only when no structured full text is available or when a source's PDF is demonstrably cleaner than its HTML. Record `text_source_format` for every article.

## Text Cleaning Rules

- remove references, acknowledgements, declarations, captions, and publisher boilerplate
- keep section headings
- normalize case for frequency analysis
- preserve technical units and chemical notation in a separate raw-text copy
- remove citation parentheticals only for lexical frequency runs, but keep a copy with citations for phrase-context checking
- do not manually rewrite source text before analysis

## Analysis Outputs

| Output | Description |
|---|---|
| unigram frequencies | individual word counts by corpus and section |
| bigram/trigram frequencies | phrase counts by corpus and section |
| keyness table | terms disproportionately common in water corpus |
| environmental-over-water table | terms disproportionately common in near-neighbor environmental corpus |
| general-over-water table | terms disproportionately common in general academic corpus |
| AI-over-water table | words and phrases common in AI baseline but rare in water corpus |
| water-over-AI table | water-domain expressions underused by AI baseline |
| collocation table | words near target water-domain terms |
| draft-diagnosis table | expressions in the user's draft that do not match water-domain patterns |

## Vocabulary Filtering

Use a layered filtering strategy:

1. Remove standard English stopwords.
2. Remove punctuation-only tokens, citation markers, isolated page numbers, and malformed extraction artifacts.
3. Track but do not foreground very high-frequency general academic words unless they show strong contrast across corpora.
4. Keep domain terms even when frequent if they carry water-science meaning.
5. Use lemmatized and unlemmatized versions where possible, because technical terms may change meaning when lemmatized too aggressively.

Recommended outputs:

- `vocabulary_filter_report.csv`
- retained domain terms
- removed stopwords
- high-frequency low-information words
- ambiguous terms requiring manual review

## Interpretation Rules

Rare does not automatically mean wrong. A term should be flagged only if at least one of these applies:

- it is frequent in general academic writing but rare in water corpus
- it forms an unusual collocation with a water-domain noun or verb
- it is vague where water papers usually use process-specific wording
- it creates overclaiming or causal language not supported by the study
- it appears in the wrong manuscript section for its usual function

## Legal and Ethical Boundary

Do not redistribute full article text. Store source text only for local analysis when access is lawful. Final outputs should report aggregate frequencies, ratios, and short compliant examples only.
