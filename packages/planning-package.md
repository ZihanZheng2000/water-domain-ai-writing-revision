# Plan Package

## Research Identity

- working title: Water-Domain Lexical Calibration for Revising AI-Written Manuscripts
- field: water science / hydrology / water quality / water treatment
- research type: focused corpus-based writing research
- practical goal: build evidence-based revision guidance for changing AI-written prose into wording that better matches water-domain journal usage
- scope boundary: focus on vocabulary, phraseology, and collocation patterns; do not attempt full-paper writing or broad rhetorical analysis
- output target: a domain lexical profile plus a reusable revision skill card
- finalized framing: Experiment 1 constructs the corpus-derived skill; Experiment 2 validates whether the skill improves AI-draft water-domain fit

## Core Research Question

> Which words and short phrases are characteristic of mainstream water-domain journal writing, and which general academic or AI-typical expressions are comparatively overused outside the water-domain corpus but uncommon or awkward in water science manuscripts?

## Why This Research Exists

AI-written academic prose often uses broadly plausible wording that sounds formal but does not match the lexical habits of a specific field. In water science, the problem may appear in small choices: verbs, modifiers, nouns, collocations, and vague "impact/solution/challenge" phrasing that a general journal might tolerate but a water-focused journal may not naturally use.

This example therefore treats manuscript revision as a corpus-calibration problem. Before revising a draft, the workflow studies how water journals actually phrase claims, methods, results, mechanisms, uncertainty, and implications.

## Narrow Scope

| Included | Excluded |
|---|---|
| word frequency | full-text drafting |
| 2-gram and 3-gram phrase frequency | broad literature review |
| collocation around key water terms | novelty assessment of a study |
| comparison with a general/environmental corpus | full peer review |
| AI-typical or generic academic wording diagnosis | citation discovery beyond corpus sampling |
| revision rules for replacing awkward wording | new scientific analysis |

## Corpus Design

### Water-Domain Corpus

Candidate mainstream water journals:

| Journal | Domain role | Sampling notes |
|---|---|---|
| Water Research | water quality, treatment, environmental water science | strong candidate for water-treatment and water-quality wording |
| Water Resources Research | hydrology and water resources | strong candidate for hydrology and water-systems wording |
| Journal of Hydrology | hydrological sciences | useful for hydrology, catchment, runoff, drought, modeling language |
| Advances in Water Resources | theoretical, computational, and experimental water resources systems | useful for modeling and process-oriented language |
| Environmental Science: Water Research & Technology | engineered water systems and water technology | useful for treatment, monitoring, and engineered-system wording |

Full-scale target design: select 10 mainstream water-domain journals and sample about 100 research articles from each journal, for approximately 1,000 water-domain articles.

Approved demo design: select 5 representative water-domain journals and sample 100 research articles from each journal, for approximately 500 water-domain articles. The water demo must include `Water Resources Research`, `Journal of Hydrology`, and `Advances in Water Resources`.

### Comparison Corpora

Use more than one comparison group. A broad environmental corpus is useful, but it is too close to water science to represent the style problem created by general-purpose AI writing. The pilot should therefore separate three contrasts:

| Corpus type | Purpose | Candidate sources | Main contrast |
|---|---|---|---|
| broad environmental science | identify terms shared with nearby environmental fields but less specific to water journals | Science of the Total Environment or similar broad-scope environmental journals | water vs nearby-domain environmental writing |
| general academic science | identify broad scholarly wording that appears across disciplines | open-access research articles from mixed natural science / engineering journals, excluding water-focused articles | water vs general scientific writing |
| AI baseline corpus | identify formulaic or generic expressions produced by AI-style drafting | public AI-written academic/scientific datasets first; user drafts or small generated supplements only if needed | water vs AI-like academic prose |

The environmental comparison corpus should not be the only control group. It is a near-neighbor corpus, useful for distinguishing water-specific wording from environmental wording, but not sufficient for detecting general AI prose habits.

## Sampling Plan

| Parameter | Initial choice | Rationale |
|---|---|---|
| sample size | approved demo: 500 articles per human-written corpus group; full target: 1,000 articles per group | demo design is 5 journals x 100 articles; full design is 10 journals x 100 articles |
| AI baseline size | approved demo: 300-500 AI passages; full target: about 1,000 passages | should be large enough for phrase-frequency and section-specific analysis |
| publication window | articles published within the last 20 years | broad enough to capture stable field wording while still reflecting modern journal style |
| article type | research articles only | avoids review-article wording bias |
| sections | Abstract, Introduction, Methods, Results, Discussion | allows section-specific lexical guidance |
| access route | structured full text first; PDF only as fallback | HTML, XML, JATS, or clean text is easier to parse than PDF |
| AI baseline source | public AI-written academic/scientific datasets first | avoids unnecessary token cost; user drafts or small generated water-topic supplements can be added if needed |

## Corpus Scale Options

| Scale | Water corpus | Environmental near-neighbor corpus | General academic corpus | AI baseline | When to use |
|---|---|---|---|---|---|
| target study | 10 journals x 100 articles = 1,000 articles | 10 non-water environmental journals x 100 articles = 1,000 articles | 10 non-environment general science/engineering journals x 100 articles = 1,000 articles | about 1,000 AI passages across prompts and models | preferred design if access and runtime are manageable |
| approved demo | 5 journals x 100 successfully downloaded/extracted articles = 500 articles | 5 non-water environmental journals x 100 successfully downloaded/extracted articles = 500 articles | 5 non-environment general journals x 100 successfully downloaded/extracted articles = 500 articles | 500 usable AI-machine texts | recommended next step before full scale |
| reduced study | 5 journals x 100 articles = 500 articles, or 10 journals x 50 articles = 500 articles | matched 500 articles | matched 500 articles | 500 AI passages | use if full scale is too slow |
| pilot | 3-5 journals, 40-50 articles each = 120-250 articles | matched 120-250 articles | matched 120-250 articles | 200 AI passages | use to test scraping, cleaning, and analysis code |

## Approved Demo Journal Set

### Water-Domain Demo Corpus

| Journal | Articles | Why included | Feasibility note |
|---|---:|---|---|
| Water Resources Research | 100 | top water resources and hydrology journal; required by user | strong OA count; PDF-direct sample available |
| Journal of Hydrology | 100 | major hydrology journal; required by user | strong OA count; likely needs Elsevier-specific retrieval |
| Advances in Water Resources | 100 | top modeling/process-oriented water resources journal; required by user | enough OA count; likely needs Elsevier-specific retrieval |
| Water Research | 100 | leading water quality and treatment journal | strong OA count; likely needs Elsevier-specific retrieval |
| Hydrology and Earth System Sciences | 100 | high-quality OA hydrology journal and download-friendly source | PDF download tested successfully |

### Environmental Near-Neighbor Demo Corpus

This group should be environmental but not water-specialized.

| Journal | Articles | Why included | Feasibility note |
|---|---:|---|---|
| Environmental Science & Technology | 100 | leading environmental science journal | strong OA count; ACS retrieval may need source-specific handling |
| Environment International | 100 | high-impact broad environmental health/science journal | strong OA count; Elsevier retrieval may need source-specific handling |
| Environmental Research | 100 | broad environmental health and exposure journal | strong OA count; likely needs Elsevier-specific retrieval |
| Environmental Pollution | 100 | representative pollution-focused environmental journal | strong OA count; likely needs Elsevier-specific retrieval |
| Journal of Environmental Management | 100 | applied environmental management journal | strong OA count; likely needs Elsevier-specific retrieval |

Backup OA-friendly environmental journals if retrieval becomes too difficult: `Frontiers in Environmental Science`, `Atmospheric Chemistry and Physics`, `Biogeosciences`, `Environmental Sciences Europe`, and `Earth System Science Data`.

### General Academic Demo Corpus

This group should be broad academic science and should exclude water, environmental, and ecology-heavy articles during article-level screening.

| Journal | Articles | Why included | Feasibility note |
|---|---:|---|---|
| Nature Communications | 100 | broad high-impact science journal | strong OA count; PDF download likely stable |
| Science Advances | 100 | broad high-impact science journal | strong OA count; sample PDF URL available |
| Proceedings of the National Academy of Sciences | 100 | broad elite multidisciplinary journal | strong OA count; DOI/PDF retrieval needs handling |
| eLife | 100 | broad open-access life science journal | strong OA count; good contrast against water/engineering prose |
| Scientific Reports | 100 | broad multidisciplinary OA journal | very strong OA count; PDF download tested successfully |

Backup OA-friendly general journals if retrieval becomes too difficult: `PLOS ONE`, `Royal Society Open Science`, `PeerJ`, `RSC Advances`, and `Heliyon`.

## Corpus Separation Rules

| Corpus | Inclusion rule | Exclusion rule |
|---|---|---|
| water-domain corpus | journals primarily focused on water science, hydrology, water resources, water quality, wastewater, or water treatment | exclude review articles and inaccessible full text unless using abstract-only fallback |
| environmental near-neighbor corpus | environmental journals that are not primarily water journals | exclude the selected water-domain journals and water-specialized journals |
| general academic corpus | broad science, engineering, or natural-science journals not centered on water or environment | exclude water journals, environmental journals, ecology-heavy journals, and articles whose main topic is water |
| AI baseline corpus | public AI-written academic/scientific text, plus optional user AI drafts or small generated water-topic supplements | keep separate from human-written corpora; record dataset, model if known, prompt if available, date, and section |

## Full-Text Acquisition Preference

Prefer article formats that can be directly parsed into text:

1. JATS/XML full text
2. structured publisher HTML
3. clean plain text
4. PDF only as fallback
5. abstract-only fallback, marked separately

PDFs are allowed, but they are not preferred because section splitting, hyphenation repair, figure-caption removal, and reference removal are less reliable after PDF extraction.

## AI Baseline Design

The AI baseline should not rely primarily on new token-expensive generation.

| AI baseline layer | Role | Preferred source | Notes |
|---|---|---|---|
| public general AI-academic/scientific baseline | main AI contrast | public datasets containing AI-written academic, scientific, or essay-like prose | may be paragraph-level or article-level; best for detecting generic AI phraseology |
| user-provided AI water manuscripts | task-specific supplement | the user's complete AI-written manuscripts or major sections | best for real revision behavior and water-topic AI wording |
| optional generated water-topic subset | small calibration supplement only if needed | fixed prompts across selected models | useful if public data are too general, but should not be the main source |

For the demo, use 300-500 public AI passages or article sections where possible. Add several user-provided complete AI manuscripts if available. Analyze the user manuscripts both as whole documents and as section-level passages so they are comparable with the human article sections.

## Data Collection Rules

| Rule | Reason |
|---|---|
| Use legally accessible full text only. | Avoid copyright and access issues. |
| Store article metadata separately from extracted text. | Makes sampling auditable. |
| Keep exact source URL, DOI, journal, year, section labels, and article type. | Enables later verification. |
| Do not redistribute full article text in final outputs. | Use aggregate statistics and short compliant examples only. |
| Prefer abstracts if full text is unavailable. | Still useful for lexical comparison, but mark as abstract-only. |

## Analysis Plan

### Step 1: Build Corpora

- collect water-domain articles
- collect near-neighbor environmental comparison articles
- collect general academic science comparison articles
- collect a public AI baseline corpus; supplement with user drafts or small fixed-prompt water-topic samples only if needed
- split text by section when possible
- clean references, captions, equations, tables, author information, and boilerplate
- normalize case, hyphenation, units, and Greek-symbol variants where appropriate

### Step 2: Extract Frequency Features

| Feature | Purpose |
|---|---|
| unigram frequency | identify common and uncommon individual terms |
| bigram/trigram frequency | identify natural phrase patterns |
| keyness score | find words disproportionately common in water corpus |
| comparison ratio | find words common in general corpus but rare in water corpus |
| AI-over-water ratio | find words and phrases common in AI baseline but rare or awkward in water corpus |
| water-over-AI ratio | find water-domain wording that AI drafts tend to miss |
| section-specific frequency | distinguish Methods wording from Discussion wording |
| collocation windows | identify what verbs/adjectives commonly surround terms such as `water quality`, `effluent`, `runoff`, `catchment`, `contaminant`, `treatment`, and `removal` |

### Step 2a: Vocabulary Filtering

Remove or separately track words that are too common to be analytically useful:

- standard English stopwords
- punctuation tokens, numbers, isolated units, and citation markers
- very high-frequency general academic function words
- corpus-wide terms with high frequency but low keyness and low interpretive value

Do not remove water-domain terms merely because they are frequent. For example, terms such as `runoff`, `catchment`, `effluent`, `groundwater`, `removal`, `treatment`, `concentration`, and `discharge` may be common but still analytically valuable.

### Step 3: Identify Revision Targets

| Target type | Example question |
|---|---|
| AI-typical abstract nouns | Does the draft overuse vague words such as `challenge`, `crucial`, `complex`, `robust`, or `significant`? |
| awkward verbs | Does the draft use verbs that water papers rarely use with a given noun? |
| generic modifiers | Does the draft use broad adjectives where water papers prefer measured, process-specific, or material-specific modifiers? |
| missing field collocations | Does the draft say something grammatically correct but unlike common water-domain phrasing? |
| section mismatch | Is a Discussion-style verb appearing in Methods, or a Methods-style construction appearing in Introduction? |
| AI baseline overlap | Does the draft share phrases that appear often in the AI baseline but rarely in water journals? |

### Step 4: Produce a Lexical Calibration Table

| Draft expression | Problem type | Water-corpus evidence | Preferred alternatives | Section fit | Confidence |
|---|---|---|---|---|---|
|  | generic / rare collocation / overclaim / vague modifier / AI-typical | frequency or keyness summary |  | Abstract / Introduction / Methods / Results / Discussion | high / medium / low |

### Step 5: Convert Findings Into a Skill

The research should produce a practical revision skill card:

- detect non-water-domain wording
- flag AI-typical expressions
- suggest water-domain alternatives
- preserve scientific meaning
- avoid replacing terms when the draft's wording is technically necessary
- mark uncertain substitutions instead of forcing them

## Expected Artifacts

| Artifact | Purpose |
|---|---|
| `literature-review.md` | prior work on water-adjacent corpus studies, discipline-specific academic phraseology, lexical bundles, and AI-generated academic writing |
| `external-humanizer-scan.md` | scan of public AI-humanizer/GitHub approaches and how our method differs |
| `final-experiment-plan.md` | finalized two-experiment design: method construction and validation |
| `feasibility-analysis.md` | article-count, download, and demo-scale feasibility assessment before corpus collection |
| `notes/corpus-protocol.md` | exact sampling, collection, cleaning, and analysis rules |
| `artifacts/corpus/metadata.csv` | article-level metadata and source trace |
| `artifacts/tables/water_keyness_terms.csv` | water-domain distinctive terms |
| `artifacts/tables/environment_over_water_terms.csv` | terms more common in nearby environmental corpus than water corpus |
| `artifacts/tables/general_over_water_terms.csv` | terms more common in general academic corpus than water corpus |
| `artifacts/tables/ai_over_water_phrases.csv` | expressions common in AI baseline but uncommon in water corpus |
| `artifacts/tables/water_over_ai_phrases.csv` | water-domain expressions that AI baseline tends to miss |
| `artifacts/tables/collocation_patterns.csv` | common water-domain collocations |
| `artifacts/tables/per_journal_frequency_profiles.csv` | per-journal word and phrase frequency profiles for the 100-article samples |
| `artifacts/tables/vocabulary_filter_report.csv` | terms removed, retained, or separately tracked during filtering |
| `lexical-calibration-skill-card.md` | revision rules derived from the corpus |
| `skill-construction-method.md` | reproducible method for converting corpus evidence into a revision skill |
| `deliverables/water-science-revision-skill.md` | first executable corpus-derived revision skill |
| `packages/reporting-package.md` | applies the lexical skill to a user's AI draft |

## Quality Gates

| Gate | Pass condition |
|---|---|
| Feasibility Gate | article counts, open-access availability, and sample downloads support either the full-scale design or a reduced demo |
| Corpus Gate | articles are traceable, legally accessible, and divided into water vs comparison corpora |
| Analysis Gate | frequency, keyness, and collocation methods are documented and reproducible |
| Interpretation Gate | terms are not labeled "wrong" only because they are rare; context is checked |
| Skill Gate | each replacement rule preserves scientific meaning and states confidence |
| Revision Gate | the final manuscript revision uses corpus evidence rather than generic style preferences |

## Gate Decision

- decision: approve corpus collection / revise research scope / request target subfield / request article access plan
- preferred water subfield: water treatment / hydrology / water quality / groundwater / wastewater / other
- comparison corpus:
- minimum pilot size:
- blocking missing inputs:
- next action:
