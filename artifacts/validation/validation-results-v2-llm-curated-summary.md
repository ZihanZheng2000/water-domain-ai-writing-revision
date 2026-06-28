# Validation Results v2: Formal LLM Prompt Validation

## Dataset

- passages: 10
- source: `artifacts\validation\validation_results_v2_llm_curated.csv`

## Aggregate Automatic Metrics

| Condition | Mean words | AI markers / 1000 words | Water phrases / 1000 words | Water verbs / 1000 words |
|---|---:|---:|---:|---:|
| original AI | 218.8 | 24.547 | 0.386 | 4.17 |
| generic LLM polish | 188.3 | 14.111 | 2.11 | 3.698 |
| water-skill LLM revision | 194.8 | 6.295 | 7.262 | 16.439 |

## Similarity to Original

- generic LLM polish: 0.1707
- water-skill LLM revision: 0.1287
