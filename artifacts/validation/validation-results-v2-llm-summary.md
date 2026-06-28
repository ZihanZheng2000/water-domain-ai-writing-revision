# Validation Results v2: Formal LLM Prompt Validation

## Dataset

- passages: 44
- source: `artifacts/validation/validation_results_v2_llm.csv`

## Aggregate Automatic Metrics

| Condition | Mean words | AI markers / 1000 words | Water phrases / 1000 words | Water verbs / 1000 words |
|---|---:|---:|---:|---:|
| original AI | 211.364 | 18.541 | 1.566 | 6.812 |
| generic LLM polish | 144.659 | 9.751 | 3.69 | 8.673 |
| water-skill LLM revision | 95.432 | 1.021 | 12.719 | 23.618 |

## Similarity to Original

- generic LLM polish: 0.1404
- water-skill LLM revision: 0.0876
