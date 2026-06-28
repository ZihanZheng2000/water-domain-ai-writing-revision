# Skill Construction Method

## Aim

Construct a transparent revision skill for converting AI-written water-science manuscript passages into wording that better matches water-domain journal usage.

The method does not train a new language model. Instead, it builds a corpus-derived revision protocol that can be executed by a general LLM.

## Construction Pipeline

### Step 1: Build Contrastive Corpora

Four corpora are used:

| Corpus | Function |
|---|---|
| water science | target register |
| environmental near-neighbor | close-domain control |
| general academic | broad academic control |
| public AI-written academic text | generic AI-writing control |

### Step 2: Extract Writing-Oriented Features

The analysis separates topic information from revision-useful wording.

Retained for skill construction:

- method/result verbs
- descriptive adjectives
- hedges and boosters
- phrase frames
- AI-over-water generic markers
- water-over-AI missing patterns

Not used directly as replacement rules:

- topic nouns
- acronyms
- model names
- place names
- chemical or technical terms without a wording function

Topic terms may still be used in diagnostic corpus figures, but they should not drive revision rules.

### Step 3: Convert Statistics Into Candidate Rules

Candidate rules are created from terms and frames that satisfy at least one condition:

1. Overrepresented in AI baseline relative to water corpus.
2. More common in water corpus than in AI baseline and useful for method/result framing.
3. Functionally interpretable as claim framing, method description, result reporting, association, attribution, or implication.

Each candidate rule stores:

| Field | Meaning |
|---|---|
| marker | original AI/generic expression |
| issue type | why it may be problematic |
| water-style direction | preferred revision strategy |
| evidence basis | corpus contrast supporting the rule |
| caution | condition under which the marker should be kept |

Primary table:

- `artifacts/tables/writing_oriented/revision_rule_candidates.csv`

### Step 4: Manual Interpretation

Rules are manually interpreted before entering the skill. This step prevents mechanical word replacement.

Examples:

- `robust` is not always wrong; it should be kept in `robust regression` or when robustness was tested.
- `critical` is not always wrong; it may be technical in `critical threshold`.
- `significant` is not always wrong; it may indicate statistical significance.
- `demonstrate` may be appropriate for validation, but weaker result claims often fit `indicate`, `suggest`, or `show`.

### Step 5: Encode Revision Operations

The skill encodes rules as operations, not synonym swaps.

| Operation | Example direction |
|---|---|
| method framing | `utilizing a methodology` -> `used/applied/measured/estimated/simulated` |
| result framing | `findings reveal` -> `results indicate/suggest/show` |
| association framing | causal-looking claims -> `was associated with` when causality is not established |
| attribution framing | interpretation -> `may be attributed to`, `may reflect`, `is likely related to` |
| implication framing | `significant implications` -> named implication for monitoring/modeling/treatment/management |
| specificity repair | `complex interplay` -> named interaction or mechanism |

### Step 6: Add Guardrails

The skill must not:

1. add scientific claims;
2. invent variables, methods, sites, or mechanisms;
3. remove necessary uncertainty;
4. turn association into causation;
5. alter units, chemical names, standards, models, or statistical terms;
6. force wording from one water subfield into another.

### Step 7: Define Skill Output

Every application of the skill should produce:

1. revised passage;
2. revision table;
3. notes requiring author review.

This makes the revision auditable and supports validation in Experiment 2.

## Resulting Skill Artifact

The first version is:

- `deliverables/water-science-revision-skill.md`

It is a corpus-derived prompt/protocol skill, not a fine-tuned model and not a standalone word list.

## Method Claim

The method claim should be:

> We constructed a corpus-derived revision skill by converting contrastive lexical and phraseological evidence into auditable revision operations and guardrails.

Avoid claiming:

> The skill makes AI text human-written or publication-ready.

The skill improves domain-register fit; expert scientific review remains required.
