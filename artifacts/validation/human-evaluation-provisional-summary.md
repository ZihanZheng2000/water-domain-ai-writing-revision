# Provisional Human Evaluation v1

## Status

This is a temporary proxy human evaluation performed by Codex at the user's request. It should not be treated as a blinded independent expert evaluation.

## Sample

- passages evaluated: 44
- conditions evaluated: generic academic polish and water-skill revision
- source: `artifacts/validation/validation_results_v1.csv`
- per-passage ratings: `artifacts/validation/human_eval_provisional_v1.csv`

## Mean Ratings

Scale: 1 = poor, 5 = strong.

| Condition | Field fit | Scientific precision | Journal register | AI-style reduction | Meaning preservation | Overall |
|---|---:|---:|---:|---:|---:|---:|
| generic polish | 3.418 | 4.609 | 3.518 | 3.455 | 4.707 | 3.941 |
| water-skill revision | 4.134 | 4.461 | 4.33 | 4.009 | 4.525 | 4.292 |

## Winner Counts

By overall provisional rating:

- water-skill revision: 41
- generic polish: 1
- tie: 2

## Interpretation

The water-skill revision is rated higher for field fit, journal register, and AI-style reduction. Generic polish is expected to remain slightly stronger on meaning preservation because it changes less.

This supports the value of corpus-derived revision, but the next paper-grade step should use independent human raters and LLM-generated revisions from the v2 API script.
