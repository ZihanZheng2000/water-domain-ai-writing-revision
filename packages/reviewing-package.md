# Review Package

## Review Identity

- manuscript title: Corpus-Calibrated Revision of AI-Written Water-Science Manuscripts: A Lexical and Phraseological Alignment Study
- target venue: (not yet specified)
- review date: 2026-06-28
- review status: initial
- recommendation: minor revision

## Inputs Reviewed

| Input | Status | Notes |
|---|---|---|
| Plan Package | pass | `packages/planning-package.md` is complete |
| Model Package, if activated | pass | `packages/modeling-package.md` is complete; corpus counts verified |
| Writing Package | concern | `packages/reporting-package.md` now updated; venue not yet specified |
| Revised manuscript | pass (with notes) | `deliverables/manuscript-draft.md` is complete; `manuscript-revised.md` is a placeholder (no external AI draft to revise) |
| Original AI draft | not applicable | No user-supplied AI draft; manuscript IS the study output |
| Figures and tables | pass | 3 SVG publication figures exist and match manuscript figure references; 6 writing-oriented tables exist |
| Reference list | pass (fixed) | 5 missing in-text citations added; Zhao & Lei (2026) DOI should be verified |
| Venue guidelines | not applicable | No venue specified yet |

## Review Criteria

| Criterion | Pass/Concern/Fail | Notes |
|---|---|---|
| objective and contribution are clear | Pass | Four contributions clearly stated in §1; RQ well-formed in §3.1 |
| water science framing is specific | Pass | Corpus journals and subfields named; near-neighbor corpus rationale explained |
| methods are reproducible | Pass | 17 scripts in `artifacts/code/`; dataset source named (CogniSAL/MDAIGT); model/temperature reported for LLM validation |
| results are traceable to data/figures/tables | Pass | Validation numbers in §5.3 match `validation-results-v2-llm-curated-summary.md` exactly; all 3 figures referenced in order |
| claims are appropriately hedged | Pass | "proof-of-concept," "demo-scale," "preliminary," and "pending expert review" consistently used |
| citations exist and support claims | Pass (fixed) | 5 missing in-text citations added (§2.1, §2.2, §2.3); Zhao & Lei (2026) DOI should be verified |
| discussion adds interpretation and implications | Pass | §7 addresses humanizer distinction, human interpretation role, and broader workflow implications |
| limitations are honest and specific | Pass | §8 has 6 named, specific limitations including corpus scope, section heuristics, n=10 validation, metric alignment, and absent expert review |
| journal structure and formatting fit | Concern | Cannot assess until target venue is selected |
| declarations and AI disclosure are present | Pass | AI Use Disclosure section present; data availability section present |
| prose is formal, concise, and non-generic | Pass | Manuscript avoids the AI-generic markers it critiques; writing is measured and field-appropriate |

## Reviewer Role Findings

### Water Science Domain Reviewer

- strengths: corpus journals are open-access water-domain publications (HESS, PLOS Water, npj Clean Water, etc.); near-neighbor environmental corpus rationale is explicitly stated; water-specific subfields listed in §1
- concerns: top journals (Water Resources Research, Journal of Hydrology, Advances in Water Resources) excluded due to access limitations; this may affect whether the lexical profile represents prestige water-journal usage
- required actions: note the journal-access limitation clearly (already done in §3.2 and §8); author should consider whether accessible journals are sufficient for the claimed contribution

### Methods and Reproducibility Reviewer

- strengths: all scripts named and retrievable; corpus sources named; AI baseline dataset identified with split and label counts; model and temperature reported for LLM validation
- concerns: section parsing described as heuristic; no automated section quality audit reported
- required actions: confirm `artifacts/corpus/section_manifest.csv` contains quality markers as described in §3.3

### Citation Auditor

- strengths: reference list entries are complete with DOIs; Liu (2012), Rees (2016, 2020), Liu & Han (2015) all have parenthetical citations
- concerns: Zhao & Lei (2026) — a 2026 publication that should be verified as published (not just accepted/in press)
- required actions: verify Zhao & Lei (2026) DOI resolves to a published article; all other references now have in-text citations

### Writing and Structure Reviewer

- strengths: section structure is logical (Intro → Related Work → Design → Modeling → Validation → Results → Discussion → Limitations → Conclusion); abstract matches body content
- concerns: Results (§6) follows Validation (§5) in a way that may feel redundant to some reviewers, as §6 largely interprets findings already reported in §5
- required actions: author may wish to fold §6 into §5 or restructure depending on target venue conventions

### Venue Compliance Reviewer

- strengths: AI disclosure, data availability, and keyword sections are present
- concerns: word/page limit, abstract format, reference style, and figure requirements cannot be checked without a target venue
- required actions: select target venue and apply its author guidelines before submission

### Ethics and Disclosure Reviewer

- strengths: AI use is explicitly disclosed; data boundary is documented in `DATA.md`; raw copyrighted texts are excluded from the repo
- concerns: the validation used OpenAI API (`gpt-4.1-mini`); no mention of data privacy, participant consent, or IRB (not applicable for corpus/text study, but a reviewer might note the use of a third-party model API)
- required actions: add model API provider and version to methods or declarations if the target venue requires it

### Adversarial Reviewer

- strongest rejection argument: the validation set is only 10 manually curated passages and the automatic metrics are partially aligned with the skill's own rule set — a circular evaluation concern
- most vulnerable claim: "the water-skill prompt reduced AI-generic markers from 24.547 to 6.295 per 1,000 words" — this is measured by the same marker list used to build the skill, so improvement is structurally guaranteed
- missing evidence: independent blinded expert ratings (acknowledged but pending); a held-out marker set not used in skill construction
- required actions: §5.4 and §8 already flag these concerns explicitly; the adversarial argument is anticipated and partially answered; adding a note about the metric alignment issue strengthens the defense

## Findings Table

| ID | Finding | Severity | Route | Required action | Blocks approval? | Status |
|---|---|---|---|---|---|---|
| R1 | 5 references lacked in-text citations (Alasmary 2022, Xolmo'minov 2025, Juzek & Ward 2024, Geng & Trotta 2025, Zhao & Lei 2026) | minor | Writing | Citations added in §2.1, §2.2, §2.3 | no | closed |
| R2 | Data availability section contained wrong path prefix (`ai-native-research-workflow/examples/…`) and missing `notes/` on skill file | minor | Writing | Path fixed | no | closed |
| R3 | Similarity metric unnamed in §5.3 | minor | Writing | Added `difflib.SequenceMatcher` description and scores | no | closed |
| R4 | Target venue not specified; formatting compliance cannot be checked | blocker | Author | Author must select venue before submission | yes | open |
| R5 | Independent expert evaluation pending | blocker | Author | Required before publication-grade claims can be made | yes | open |
| R6 | Validation metric alignment: AI-generic marker reduction measured by the same list used to build the skill | accepted limitation | Review | Flagged in §5.4 and §8; author should consider adding a note about held-out evaluation in future work | no | accepted |
| R7 | Zhao & Lei (2026) DOI should be verified as published | minor | Writing | Author should confirm article is published, not just in press | no | open |
| R8 | Results §6 may feel structurally redundant to some reviewers given §5 | suggestion | Writing | Author to decide whether to restructure based on venue conventions | no | open |

## Submission-Readiness Checklist

| Check | Status | Notes |
|---|---|---|
| title and abstract match actual contribution | pass | Abstract accurately summarizes corpus design, validation setup, and results |
| all in-text citations appear in reference list | pass | All parenthetical citations have reference list entries |
| all reference-list items are cited | pass (fixed) | 5 previously uncited entries now have in-text citations |
| no unverifiable or fabricated references remain | concern | Zhao & Lei (2026) should be verified as published before submission |
| figures and tables are cited in order | pass | Figures 1, 2, 3 cited in manuscript order |
| units, abbreviations, and symbols are consistent | pass | "per 1,000 words" used consistently; no mixed unit formats found |
| water-quality thresholds or standards are cited correctly | not applicable | Manuscript does not make claims about specific water-quality thresholds |
| methods include enough detail for reproduction | pass | Scripts named; dataset identified; model/temperature reported |
| data availability statement is included | pass | Present in §"Data and Code Availability" (path now corrected) |
| funding, COI, ethics, CRediT, and AI disclosure are included as required | partial | AI disclosure present; funding, COI, ethics, CRediT fields not filled — author must complete these per venue requirements |

## Revision Plan

| Priority | Finding ID | Stage | Action | Evidence/artifact needed | User decision needed? |
|---|---|---|---|---|---|
| 1 | R4 | Author | Select target venue; apply formatting guidelines | Official author instructions | yes |
| 2 | R5 | Author | Arrange independent expert evaluation | Blinded raters; rating rubric | yes |
| 3 | R7 | Writing | Verify Zhao & Lei (2026) DOI | Journal website | no |
| 4 | R8 | Writing | Decide whether to restructure §5–§6 | Venue conventions | yes |

## Review Gate Decision

- decision: accept limitations and proceed (manuscript-draft.md approved for author to submit once venue and expert review requirements are met)
- blocker issues remaining: R4 (venue not specified), R5 (expert evaluation pending)
- major issues remaining: none
- next stage: author selects venue → apply formatting → arrange expert review → submit

## Handoff

- if revising Writing: apply venue-specific formatting; update declarations (funding, COI, CRediT); verify Zhao & Lei (2026)
- if returning to Model: not required unless reviewer requests a larger or different corpus
- if requesting author input: venue selection; expert reviewer arrangements; CRediT author contribution roles
- if ready for submission: use `deliverables/manuscript-draft.md` as the submission source; ensure `deliverables/manuscript-revised.md` is either populated (if revising an external AI draft) or removed/marked not applicable

