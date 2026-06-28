# Writing Package

## Revision Identity

- manuscript title: Corpus-Calibrated Revision of AI-Written Water-Science Manuscripts: A Lexical and Phraseological Alignment Study
- field: water science
- target venue: (not yet specified)
- revision mode: research manuscript construction — this project constructs and validates the revision skill; the skill was applied to validation passages via LLM API (see `artifacts/validation/`), not to a separately supplied user AI draft
- status: revised draft
- source draft path: not applicable (no externally supplied AI draft; manuscript is the study output)
- revised manuscript path: `deliverables/manuscript-draft.md`

## Revision Principles

1. Preserve the author's study, evidence boundaries, and intended contribution.
2. Focus on vocabulary, phraseology, collocation, and section-specific wording.
3. Do not invent data, methods, citations, findings, or journal requirements.
4. Replace generic AI prose only when corpus evidence or field convention supports the change.
5. Keep a revision log so the author can review what changed and why.

## Upstream Inputs

| Input | Status | Notes |
|---|---|---|
| Plan Package | complete | `packages/planning-package.md` |
| Model Package, if activated | complete | `packages/modeling-package.md` |
| AI manuscript draft | not applicable | No externally supplied draft; manuscript is the study output |
| Target venue guidelines | not specified | Venue not yet chosen; to be applied before submission |
| Figures and tables | complete | 3 publication figures in `artifacts/figures/publication/`; 6 writing-oriented tables in `artifacts/tables/writing_oriented/` |
| Reference list | complete (concern) | In-text citation gaps fixed; verify Zhao & Lei (2026) DOI is published |
| Author constraints/style notes | not provided |  |
| Water lexical tables | complete | `artifacts/tables/writing_oriented/` |
| Lexical calibration skill card | complete | `deliverables/lexical-calibration-skill-card.md` |

## Venue or Format Calibration

Use official author instructions when a target venue is specified.

| Requirement | Venue rule | Manuscript response | Status |
|---|---|---|---|
| article type |  |  |  |
| manuscript structure |  |  |  |
| word/page limit |  |  |  |
| abstract format |  |  |  |
| reference style |  |  |  |
| figure/table rules |  |  |  |
| graphical abstract/highlights |  |  |  |
| data availability |  |  |  |
| ethics/funding/COI/AI disclosure |  |  |  |

## AI-Draft Lexical Diagnosis

| Issue type | What to look for | Findings | Revision action |
|---|---|---|---|
| generic academic wording | broad terms common in general prose but weakly represented in water corpus |  |  |
| awkward collocation | verbs/adjectives that rarely pair with water-domain nouns |  |  |
| vague modifiers | broad adjectives where water papers use measured, process-specific, or material-specific terms |  |  |
| AI-typical phrasing | formulaic expressions that appear polished but non-domain-specific |  |  |
| section mismatch | wording more typical of another section than the current one |  |  |
| overclaiming verbs | verbs that imply causality or certainty beyond the evidence |  |  |
| missing field phraseology | places where the draft is grammatical but unlike common water-domain wording |  |  |

## Lexical Calibration Map

| Draft expression | Issue type | Corpus evidence | Suggested revision | Confidence | Author review? |
|---|---|---|---|---|
|  | generic / awkward collocation / vague modifier / AI-typical / section mismatch |  |  | high / medium / low | yes / no |

## Section-Level Lexical Revision Plan

### Title

- current issue:
- lexical revision goal:
- proposed action:

### Abstract

- current issue:
- lexical revision goal:
- proposed action:
- target format: structured / unstructured / venue-specific

### Introduction

- current issue:
- lexical revision goal:
- proposed action:
- contribution statement:

### Literature Review or Background

- current issue:
- lexical revision goal:
- proposed action:
- citation gaps:

### Materials and Methods

- current issue:
- lexical revision goal:
- proposed action:
- missing reproducibility details:

### Results

- current issue:
- lexical revision goal:
- proposed action:
- figure/table consistency checks:

### Discussion

- current issue:
- lexical revision goal:
- proposed action:
- mechanisms, comparisons, implications, and limitations to add:

### Conclusion

- current issue:
- lexical revision goal:
- proposed action:
- boundary of final claim:

### Declarations

- data availability:
- ethics:
- funding:
- conflict of interest:
- author contributions:
- AI usage disclosure:

## Revision Log

| ID | Section | Original expression | Revision made | Corpus or field basis | Needs author approval? |
|---|---|---|---|---|---|
| W1 |  |  |  |  |  |

## Citation and Evidence Gaps

| Gap | Type | Needed action | Blocks Review? |
|---|---|---|---|
| Alasmary (2022) had no in-text citation | citation | Added in §2.1 alongside Liu (2012) | no |
| Xolmo'minov et al. (2025) had no in-text citation | citation | Added in §2.2 | no |
| Juzek & Ward (2024) had no in-text citation | citation | Added in §2.3 | no |
| Geng & Trotta (2025) had no in-text citation | citation | Added in §2.3 | no |
| Zhao & Lei (2026) had no in-text citation | citation | Added in §2.3 | no |
| Data availability path prefix was wrong | method detail | Removed incorrect `ai-native-research-workflow/examples/…` prefix; fixed `skill-construction-method.md` → `notes/skill-construction-method.md` | no |
| Similarity metric unnamed in §5.3 | method detail | Added `difflib.SequenceMatcher` description and scores (0.171, 0.129) | no |
| Target venue not specified | venue rule | Author must select venue and apply guidelines before submission | yes |
| Independent expert evaluation pending | author clarification | Noted in manuscript §8 as a limitation; required before publication-grade claims | yes |

## Writing Gate Decision

- decision: approve with limitations
- user notes:
- strongest revised sections: §4 Modeling and Skill Construction; §8 Limitations (unusually honest)
- weakest remaining sections: §5.1 Validation Set (only 10 passages; clearly acknowledged); Data and Code Availability (venue-dependent fields cannot be filled yet)
- required changes before Review: (1) specify target venue and apply its guidelines; (2) complete independent expert evaluation

## Handoff to Review

- revised manuscript path: `deliverables/manuscript-draft.md`
- most important claims: corpus-calibrated revision reduces AI-generic markers more effectively than generic polishing (24.547 → 6.295 vs 14.111); increases water-style phrases and verbs
- claims that were qualified or removed: none removed; all major claims carry explicit hedges (proof-of-concept, demo-scale, pending expert review)
- unresolved citation concerns: Zhao & Lei (2026) — verify DOI is published; all other references now have in-text citations
- unresolved method/data concerns: section parsing is heuristic; AI baseline is general academic, not water-specific; validation set is 10 passages only
- venue compliance concerns: formatting, word limit, abstract structure, and reference style cannot be checked until a venue is selected
