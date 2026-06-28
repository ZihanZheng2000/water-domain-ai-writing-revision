# Validation Package

## Current Status

- status: curated LLM validation complete; deterministic v1 retained as development evidence
- purpose: test whether the corpus-derived water-science revision skill improves AI-written passages beyond generic academic polishing
- main skill artifact: `deliverables/water-science-revision-skill.md`
- main manuscript evidence: curated v2 LLM validation

## Validation Question

> Does the corpus-derived water-science revision skill move AI-written passages closer to water-domain journal wording while preserving scientific meaning?

## Experimental Conditions

| Condition | Description | Main output field |
|---|---|---|
| original AI draft | public AI-written passage before revision | `original_ai_passage` |
| generic LLM polish v2 | ordinary academic polishing through the OpenAI Responses API | `generic_llm_revision` |
| water-skill LLM revision v2 | water-science skill prompt through the OpenAI Responses API | `water_skill_revision` |

Both LLM revision conditions used `gpt-4.1-mini` with temperature 0.2. The generic condition asked for clarity, concision, and formal academic style. The water-skill condition added corpus-derived water-science phraseology and scientific guardrails.

## Validation Set

Initial source:

- `artifacts/corpus/ai_baseline/cognisal_mdaigt_academic_sample.csv`

Automatic staging:

- script: `artifacts/code/stage_validation_set.py`
- output: `artifacts/validation/validation_passages_v1.csv`
- staged passages: 44

Manual curation:

- script: `artifacts/code/curate_validation_set.py`
- output: `artifacts/validation/validation_passages_curated.csv`
- retained passages: 10
- curation rule: retain only public AI passages defensible as water, aquatic, hydro-environmental, or adjacent fluid/environmental-process writing

The curated set is a proof-of-concept validation set, not a final representative water-science benchmark.

## Curated LLM Validation Results v2

Output files:

- `artifacts/validation/validation_results_v2_llm_curated.csv`
- `artifacts/validation/validation_scores_v2_llm_curated.csv`
- `artifacts/validation/validation_results_v2_llm_curated_summary.json`
- `validation-results-v2-llm-curated-summary.md`

Aggregate result:

| Condition | Mean words | AI markers / 1000 words | Water phrases / 1000 words | Water verbs / 1000 words |
|---|---:|---:|---:|---:|
| original AI | 218.8 | 24.547 | 0.386 | 4.170 |
| generic LLM polish | 188.3 | 14.111 | 2.110 | 3.698 |
| water-skill LLM revision | 194.8 | 6.295 | 7.262 | 16.439 |

Interpretation: the water-skill prompt reduced AI-generic wording more strongly than generic LLM polishing and increased water-style phraseology and verbs. The passage-length check suggests the result was not caused by empty outputs or extreme summarization.

## Archived Development Validation v1

The deterministic v1 validation is retained only as a development check:

- `artifacts/validation/validation_results_v1.csv`
- `artifacts/validation/validation_scores_v1.csv`
- `validation-results-summary.md`

It should not be treated as the main manuscript evidence because it used rule/protocol outputs rather than formal LLM prompt outputs, and the 44-passages set contained off-topic candidates.

## Metrics

| Metric | Purpose |
|---|---|
| AI-over-water marker reduction | check whether generic AI wording decreases |
| water-style phrase increase | check whether method/result/association frames increase |
| water-style verb increase | check whether operational reporting verbs increase |
| mean passage length | check whether outputs were aggressively compressed |
| expert rating, pending | assess field fit, precision, meaning preservation, and journal suitability |

## Gate Before Scaling

Proceed to publication-grade validation only if:

1. a larger water-specific AI validation set can be built;
2. the water-skill revision remains distinguishable from generic LLM polishing;
3. automatic marker scores improve without obvious semantic drift;
4. independent water-domain reviewers confirm field fit and meaning preservation.
