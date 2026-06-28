# Final Experiment Plan

## Research Logic

This project should not be presented as "we wrote a prompt that makes AI text better." The stronger research logic is:

> Water-science manuscript revision can be treated as a corpus-calibrated lexical and phraseological alignment problem.

The output is a revision skill, but the method is the important contribution. The skill is constructed from corpus evidence and then validated on AI-written water-science passages.

## Experiment 1: Method Construction

### Aim

Construct a transparent water-domain AI-draft revision skill from corpus evidence.

### Role in the Paper

This is the main Method section, not just a preliminary experiment.

### Inputs

| Corpus | Role |
|---|---|
| Water science articles | Target domain register |
| Environmental near-neighbor articles | Close disciplinary control |
| General academic articles | Broad academic control |
| Public AI-written academic text | Generic AI-writing control |
| Optional user AI water drafts | Task-specific calibration supplement |

### Main Analyses

1. Corpus construction and cleaning.
2. Section splitting: Abstract, Introduction, Methods, Results, Discussion.
3. Frequency and keyness analysis.
4. Writing-oriented lexical analysis:
   - method/result verbs
   - descriptive adjectives
   - hedges and boosters
   - phrase frames
5. AI-over-water marker detection.
6. Water-over-AI missing-pattern detection.
7. Manual interpretation and filtering:
   - remove pure topic nouns from the skill rules
   - keep topic nouns in diagnostic figures if useful
   - prioritize verbs, modifiers, and reusable frames
8. Convert evidence into a revision skill:
   - detect generic AI markers
   - identify water-style alternatives
   - preserve scientific meaning
   - provide confidence and evidence basis

### Outputs

| Output | Purpose |
|---|---|
| corpus statistics | proves data scale and traceability |
| water vs control frequency/keyness figures | shows domain contrast |
| AI-over-water writing marker table | identifies generic AI wording |
| water-style verb and phrase-frame table | identifies preferred revision resources |
| revision rule candidate table | bridge from corpus evidence to skill |
| first-version skill card | operational output of Experiment 1 |

### Important Figure Strategy

Do not discard frequency figures. Rebuild them around writing-useful features:

1. Water-style method/result verbs vs controls.
2. AI-over-water generic academic markers.
3. Phrase-frame contrast: AI summary frames vs water method/result frames.
4. Optional diagnostic figure for topic nouns, clearly labeled as corpus-domain validation rather than revision guidance.

## Experiment 2: Validation

### Aim

Test whether the corpus-derived skill reliably revises AI-written water-science passages toward water-journal style while preserving meaning.

### Role in the Paper

This is the validation/evaluation experiment.

### Test Set

Preferred order:

1. Public AI-written scientific or academic passages that are water/environment-related.
2. Public general AI-written academic passages filtered for water/environment topics.
3. User-provided AI water-science manuscript paragraphs, stored separately and not redistributed.
4. Small generated supplement only if public water-related AI data are insufficient.

The validation unit should be paragraph-level or section-paragraph-level, not full manuscripts. This makes revision and evaluation easier to inspect.

### Conditions

| Condition | Description |
|---|---|
| original AI draft | unmodified input |
| generic LLM revision | ask the LLM to improve academic style without our corpus skill |
| corpus-derived water skill revision | revise using the constructed skill |

The generic LLM revision condition is important. It lets us show that the corpus-derived method adds value beyond "just ask the model to polish it."

### Metrics

| Metric | What it tests |
|---|---|
| AI-over-water marker reduction | fewer generic AI phrases after revision |
| water-style marker increase | more water-style verbs and phrase frames after revision |
| lexical distance to water corpus | revised text moves closer to water corpus than original AI text |
| distance from general/AI baseline | revised text moves away from generic AI academic writing |
| meaning preservation | revision does not add or remove scientific claims |
| human expert rating | water-domain researchers judge field fit, clarity, and overclaiming |

### Human Evaluation Rubric

Rate each paragraph on a 1-5 scale:

1. Field-appropriate wording.
2. Scientific precision.
3. Natural water-journal register.
4. Reduction of generic AI style.
5. Meaning preservation.

### Expected Validation Claim

The expected claim should be modest:

> Corpus-derived revision improves water-domain lexical and phraseological fit compared with the original AI draft and a generic academic-polishing baseline.

Do not claim that the skill makes a manuscript publishable by itself.

## Paper Framing

### Suggested Paper Structure

1. Introduction: AI academic prose has field-register mismatch; water science needs domain-specific wording calibration.
2. Related work: discipline-specific academic phraseology, lexical bundles, AI-generated academic writing, humanizer tools.
3. Experiment 1 / Method construction: corpus design, lexical profiling, rule extraction, skill construction.
4. Experiment 2 / Validation: test-set design, baselines, metrics, results.
5. Discussion: what the skill can and cannot do.
6. Conclusion: transparent corpus-guided revision is a stronger alternative to generic AI humanization.

### Contribution Statement

The contribution is not the prompt alone. The contribution is:

1. A water-science corpus design for lexical calibration.
2. A contrastive analysis against environmental, general academic, and AI-written text.
3. A transparent method for turning corpus evidence into revision rules.
4. A validation protocol showing whether the rules improve AI-draft field fit.

## Immediate Next Steps

1. Rebuild figures from writing-oriented tables rather than noun-heavy keyness outputs.
2. Search and stage public AI-written paragraphs suitable for validation.
3. Build the first `deliverables/water-science-revision-skill.md` from `artifacts/tables/writing_oriented/revision_rule_candidates.csv`.
4. Run a small validation on 20-50 paragraphs before scaling.
5. Compare original AI, generic LLM revision, and corpus-derived skill revision.

## Current Validation Artifact

Validation has been initialized in `validation-package.md`.

The first staging script is `artifacts/code/stage_validation_set.py`; it creates `artifacts/validation/validation_passages_v1.csv` from the public AI baseline by selecting machine-labeled water/environment-related passages.

The prompt templates for the two revision conditions are in `validation-prompt-templates.md`.

Formal LLM validation script: `artifacts/code/run_llm_validation_v2.py`. It is prepared but was not run in the current environment because `OPENAI_API_KEY` is not configured.

Provisional human evaluation has been generated in `human-evaluation-provisional-summary.md` and `artifacts/validation/human_eval_provisional_v1.csv`.

## Current Skill Artifact

The first executable skill draft has been created as `deliverables/water-science-revision-skill.md`. It implements:

- corpus-evidence entry points;
- sentence-function diagnosis;
- AI-generic marker detection;
- water-style method/result/association/attribution revision moves;
- section-specific guidance;
- guardrail checks;
- required revision-table output.
