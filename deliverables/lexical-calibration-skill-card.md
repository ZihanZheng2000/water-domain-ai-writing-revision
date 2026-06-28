# Research Skill Card: Water-Domain Lexical Calibration

Detailed executable v1 skill: `deliverables/water-science-revision-skill.md`.

## Purpose

Revise AI-written academic prose so that vocabulary, phraseology, and collocations better match water-domain journal writing.

## When To Use

Use this skill when the author has an existing manuscript draft in water science and wants wording-level revision rather than full-paper drafting.

## Inputs

| Input | Required? | Notes |
|---|---|---|
| AI-written draft | yes | The text to diagnose and revise. |
| Water lexical tables | yes | Corpus-derived frequency, keyness, and collocation outputs. |
| Comparison lexical tables | yes | Environmental-over-water, general-over-water, AI-over-water, and water-over-AI tables. |
| Target subfield | recommended | Hydrology, water quality, wastewater, treatment, groundwater, etc. |
| Target journal | optional | Improves section and register calibration. |

## Procedure

1. Segment the draft by section.
2. Extract candidate expressions from each section.
3. Compare candidate expressions against water-domain frequency and collocation tables.
4. Compare candidate expressions against three contrast groups: near-neighbor environmental writing, general academic writing, and AI baseline writing.
5. Flag expressions that are generic, AI-typical, rare in water-domain usage, or collocationally awkward.
6. Suggest alternatives that preserve scientific meaning.
7. Mark confidence and evidence basis for each suggestion.
8. Apply only high-confidence replacements automatically; leave medium/low-confidence cases for author review.

## Skill Construction Logic

The skill is not a word list alone. It combines:

1. corpus-derived evidence tables;
2. diagnostic categories for AI-generic wording;
3. water-style revision operations;
4. scientific guardrails;
5. an output table that makes each major change auditable.

## Revision Table

| Original expression | Issue | Suggested revision | Evidence basis | Contrast source | Confidence | Apply? |
|---|---|---|---|---|---|
|  | generic / awkward collocation / AI-like phrase / overclaim / section mismatch |  | frequency / keyness / collocation / section pattern | water vs general / water vs AI / water vs environment | high / medium / low | yes / ask author |

## Guardrails

- Do not replace a technically correct term only because it is uncommon.
- Do not make the prose more field-specific by adding unsupported scientific claims.
- Do not remove necessary hedging from uncertain findings.
- Do not force a water-treatment term into a hydrology paper, or a hydrology term into a wastewater paper.
- Preserve units, chemical names, standards, model names, and statistical terms unless there is a verified error.

## Output

- a revised passage
- a revision table explaining major lexical changes
- a list of unresolved wording choices requiring author judgment
