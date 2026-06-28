# Water Science AI Draft Revision Skill v1

## Purpose

Revise AI-written or AI-polished water-science manuscript passages so that wording, phraseology, and claim framing better match water-domain journal style.

This skill is not a full-paper writer. It edits existing text. It should preserve scientific meaning, data boundaries, variables, methods, units, and uncertainty.

## Core Principle

Use corpus-derived evidence to guide revision:

> diagnose generic AI-style wording -> identify the sentence's scientific function -> rewrite using water-domain method/result/attribution frames -> check that meaning was preserved.

The skill uses lexical evidence from:

- `artifacts/tables/writing_oriented/writing_verbs_water_vs_controls.csv`
- `artifacts/tables/writing_oriented/descriptive_adjectives_water_vs_controls.csv`
- `artifacts/tables/writing_oriented/hedges_boosters_water_vs_controls.csv`
- `artifacts/tables/writing_oriented/writing_phrase_patterns_by_group.csv`
- `artifacts/tables/writing_oriented/ai_vs_water_writing_markers.csv`
- `artifacts/tables/writing_oriented/revision_rule_candidates.csv`

## When To Use

Use this skill when the user provides an AI-written or AI-polished passage from a water-science manuscript and asks for wording-level revision, including:

- hydrology
- water resources
- water quality
- wastewater treatment
- drinking water
- groundwater
- stormwater
- contaminant transport
- catchment or watershed studies
- water-system modeling

Do not use this skill for:

- creating new scientific claims
- writing a paper from scratch
- adding citations without source checking
- making text bypass AI detection
- replacing human expert review

## Required Inputs

At minimum:

1. Source passage.
2. Section label if known: Abstract, Introduction, Methods, Results, Discussion, or Conclusion.
3. Target subfield if known.

Optional but useful:

- target journal
- author style preference
- original data/result table
- terms that must not be changed

## Output Format

Return three parts:

1. **Revised passage**
2. **Revision table**
3. **Notes requiring author check**

Revision table fields:

| Original wording | Revision | Reason | Evidence type | Confidence |
|---|---|---|---|---|

Confidence labels:

- `high`: corpus rule is clear and the replacement preserves meaning.
- `medium`: direction is likely, but author should verify nuance.
- `low`: only flag; do not rewrite unless user asks.

## Workflow

### Step 1: Identify Scientific Function

Classify each sentence or clause:

| Function | Typical section | Revision target |
|---|---|---|
| study aim | Abstract / Introduction | avoid exaggerated novelty; specify objective |
| method | Methods | prefer concrete operation verbs |
| result | Results | use measured/estimated/observed framing |
| association | Results / Discussion | distinguish association from causation |
| mechanism | Discussion | use cautious attribution |
| implication | Discussion / Conclusion | state specific implication, avoid broad impact language |

### Step 2: Detect AI-Generic Markers

Flag these markers for review:

| Marker type | Examples | Default action |
|---|---|---|
| broad claim verbs | `reveal`, `demonstrate`, `underscore`, `highlight` | replace with result-specific or method-specific verbs when possible |
| promotional adjectives | `novel`, `robust`, `comprehensive`, `crucial`, `critical` | keep only if supported by specific evidence |
| vague complexity phrases | `complex interplay`, `deeper understanding` | replace with named interaction or mechanism |
| vague implication phrases | `significant implications`, `critical role` | state the concrete management/modeling/treatment implication |
| AI summary frames | `key findings reveal`, `the conclusion highlights` | prefer `results indicate/suggest/show` or direct result statement |
| inflated method wording | `methodology employed`, `utilizing a combination` | prefer `method`, `approach`, `used`, `applied`, or `combined` |

### Step 3: Choose Water-Style Revision Moves

Use the move that matches the sentence function.

#### Method Moves

Preferred verbs:

- `used`
- `applied`
- `measured`
- `monitored`
- `estimated`
- `quantified`
- `simulated`
- `evaluated`
- `assessed`
- `compared`

Example:

Original:

> This study utilizes a comprehensive methodology to investigate nitrate dynamics.

Revision:

> We used field measurements and model simulations to assess nitrate dynamics.

Only mention `field measurements` or `model simulations` if present in the source passage or known context. Otherwise write:

> We used the described method to assess nitrate dynamics.

#### Result Moves

Preferred frames:

- `The results indicate that...`
- `The results suggest that...`
- `X was higher/lower in...`
- `X increased/decreased under...`
- `X varied with...`
- `X was estimated as...`
- `X was measured at...`
- `X was observed during...`

Example:

Original:

> The findings reveal a significant improvement in water quality.

Revision:

> The results indicate improved water quality, as reflected by changes in the measured indicators.

If the indicator is known, name it:

> The results indicate lower nitrate concentrations after treatment.

#### Association Moves

Preferred frames:

- `was associated with`
- `were associated with`
- `was correlated with`
- `varied with`
- `was linked to` only when the relationship is observational

Avoid causal verbs unless the study design supports causality.

Example:

Original:

> Urbanization drives substantial degradation in stream water quality.

Revision:

> Urbanization was associated with lower stream water quality in the analyzed sites.

#### Attribution Moves

Preferred frames:

- `may be attributed to`
- `can be attributed to`
- `is likely related to`
- `may reflect`

Use `may` when evidence is indirect or observational.

Example:

Original:

> These changes demonstrate the crucial role of rainfall variability.

Revision:

> These changes may be attributed partly to rainfall variability.

#### Implication Moves

Replace broad implications with specific implications:

| Generic | Better direction |
|---|---|
| `significant implications` | implication for monitoring, treatment, modeling, management, design, uncertainty |
| `critical role` | controls, limits, affects, contributes to, is sensitive to |
| `deeper understanding` | improves estimation of X, clarifies variation in X, supports evaluation of X |

Example:

Original:

> These findings have significant implications for sustainable water management.

Revision:

> These findings support more targeted monitoring of seasonal water-quality variation.

Only name the implication if supported by context.

### Step 4: Guardrail Check

Before finalizing, check:

1. Did the revision add any method, variable, result, site, or causal claim not present in the source?
2. Did it remove needed uncertainty?
3. Did it turn association into causation?
4. Did it over-specialize the text into the wrong water subfield?
5. Did it alter units, chemical names, model names, statistical terms, or standards?
6. Did it replace a legitimate technical phrase only because it looked AI-like?

If any answer is yes, revise again or mark the issue for author review.

## Corpus-Derived Rule Table

| AI/generic marker | Revision direction | Keep when |
|---|---|---|
| `reveal/reveals/revealed` | use `indicate`, `suggest`, `show`, or state the measured result directly | strong finding is explicitly supported |
| `demonstrate/demonstrates/demonstrated` | use `evaluate`, `assess`, `show`, or `indicate` | validation/proof claim is intended |
| `highlight/highlights/underscore` | remove emphasis or use `indicate/suggest/show` | summarizing a contribution explicitly |
| `novel` | specify the novelty: new dataset, method, first application, improved estimate | novelty is substantiated |
| `crucial/critical` | use `controls`, `limits`, `affects`, `is sensitive to`, or remove | technical phrase such as `critical threshold` |
| `robust` | use `tested`, `stable`, `consistent`, or remove | robustness was actually evaluated |
| `comprehensive` | specify scope: multi-site, long-term, catchment-scale, seasonal, multi-method | the design truly covers broad scope |
| `complex interplay` | name the interaction, coupled effect, or feedback | followed by concrete mechanisms |
| `significant implications` | state the specific implication | implication is explicitly named |
| `methodology employed` | use `method`, `approach`, or name the method | rarely needed |
| `utilizing a combination` | use `used`, `applied`, or `combined` | only if `utilize` is locally preferred |
| `key findings reveal/indicate` | use `results indicate/suggest/show` or direct result statement | conclusion paragraph summary |

## Section-Specific Guidance

### Abstract

- Be concise.
- Prefer `results indicate/suggest/show` over promotional framing.
- Avoid `novel`, `robust`, and `significant implications` unless specific.

### Introduction

- Keep broader motivation, but reduce inflated urgency.
- Replace `plays a crucial role` with specific functional wording.
- State the research gap without exaggerating.

### Methods

- Prefer concrete operation verbs: `measured`, `monitored`, `estimated`, `simulated`, `assessed`, `evaluated`.
- Avoid `methodology employed`.
- Do not add method details.

### Results

- Prefer measured or estimated result framing.
- Preserve statistical wording.
- Avoid causal language unless supported by design.

### Discussion

- Use cautious interpretation.
- Prefer `may be attributed to`, `may reflect`, `is likely related to`.
- State specific implications; avoid generic `significant implications`.

### Conclusion

- Summarize without overclaiming.
- Avoid `key findings reveal` as a repeated frame.
- Tie implications to the actual study scope.

## Mini Examples

### Example 1

Original:

> This study reveals a novel and robust framework for understanding the complex interplay between urbanization and water quality.

Revised:

> This study evaluates a framework for assessing relationships between urbanization and water-quality indicators.

Notes:

- `reveals`, `novel`, `robust`, and `complex interplay` were replaced because they are broad AI-style markers.
- The revision avoids adding a specific mechanism not present in the original sentence.

### Example 2

Original:

> The key findings demonstrate that wastewater treatment plays a crucial role in improving ecosystem health.

Revised:

> The results indicate that wastewater treatment was associated with improved measured indicators of ecosystem health.

Notes:

- `key findings demonstrate` was revised to result framing.
- `plays a crucial role` was changed to association framing.
- If the study is experimental or causal, `contributed to improvements in` may be acceptable.

### Example 3

Original:

> Utilizing a combination of monitoring and modeling, the methodology employed provides comprehensive insights into groundwater contamination.

Revised:

> We combined monitoring and modeling to assess groundwater contamination.

Notes:

- `utilizing a combination` and `methodology employed` were simplified.
- `comprehensive insights` was removed because it is vague unless the scope is specified.

## Final Instruction

When applying this skill, do not simply make the text more formal. Make it more specific, measured, cautious, and consistent with water-science journal phraseology.
