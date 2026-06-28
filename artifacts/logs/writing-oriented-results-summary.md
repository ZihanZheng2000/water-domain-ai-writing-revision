# Writing-Oriented Lexical Results

## Why the Earlier Result Was Not Enough

The first lexical model was useful as a corpus sanity check, but it was not well aligned with the manuscript-revision goal. Many high-keyness items were topic nouns, acronyms, place names, model names, or extraction artifacts. Those terms may separate one corpus from another, but they do not help a revision skill decide how to rewrite AI-generated prose into water-science journal style.

The revised analysis therefore treats wording as the unit of interest: verbs, descriptive adjectives, hedging/boosting terms, and reusable phrase frames. Topic nouns are intentionally excluded unless they function as part of a writing pattern.

## Corpus Basis

- Water corpus: 500 full-text research articles.
- Environmental near-neighbor corpus: 500 full-text research articles.
- General academic corpus: 557 full-text research articles.
- AI baseline: 500 machine-written academic passages from a public AI-generated text dataset.

The current AI baseline is useful for detecting generic AI academic style, but it is not water-domain-specific. For the final skill, this should be supplemented with user-provided AI drafts from water-science manuscripts.

## Main Writing-Oriented Findings

### Water-leaning verbs

The most useful water-leaning verbs are not topic labels; they are methodological and evidential verbs. High-ranking examples include:

- `assess`, `assesses`, `evaluate`, `evaluates`, `evaluated`
- `monitor`, `monitored`
- `simulate`
- `attribute`, `attributed`
- `vary`, `varied`
- `measure`, `measures`
- `enable`, `enables`, `enabled`

These are directly useful for revision because they push prose toward operations, evidence, variation, and attribution rather than broad claims.

### AI-over-water markers

The AI baseline overuses several generic academic markers relative to the water corpus:

- Verbs: `investigate`, `investigates`, `reveal`, `demonstrate`, `underscore`, `highlight`, `provide`, `offer`
- Adjectives: `novel`, `crucial`, `complex`, `comprehensive`, `robust`, `critical`, `significant`
- Generic frames: `key findings indicate/reveal/include/suggest`, `deeper understanding`, `significant implications`, `methodology employed`, `utilizing a combination`, `robust framework`, `complex interplay`

These should not be banned mechanically, because some appear in water articles too. But they are strong candidates for review when revising AI text, especially when they occur without a specific measured variable, method, process, or result.

### Phrase-frame contrast

The most promising phrase-level signal is that AI passages heavily overuse broad evidential packaging:

- AI: `findings show/indicate/suggest/reveal` at about 2173 per million tokens.
- Water: the same frame at about 83 per million tokens.

Water articles use more concrete method/result frames:

- `we used/applied/evaluated/assessed/estimated/quantified/measured/monitored/simulated/compared`
- `was/were used/applied/estimated/measured/calculated/evaluated/assessed`
- `can be attributed to`

This suggests the skill should not simply replace words. It should often restructure sentences so that generic claims become method-linked or result-linked statements.

## Implications for the Revision Skill

The skill should focus on four operations:

1. Detect generic AI evaluative language, especially `novel`, `crucial`, `robust`, `comprehensive`, `complex`, and broad verbs such as `reveal`, `demonstrate`, `highlight`, and `underscore`.
2. Ask whether the sentence contains a concrete water-science object: measured variable, method, site, time scale, process, model, or uncertainty.
3. Replace broad claim verbs with water-style verbs when the meaning supports it: `assess`, `evaluate`, `estimate`, `quantify`, `measure`, `monitor`, `simulate`, `attribute`, `vary`.
4. Prefer cautious result framing over promotional framing: `results indicate/suggest`, `variation was associated with`, `changes can be attributed to`, `X was estimated/measured/simulated`, while avoiding unsupported `key findings reveal`, `robust framework`, or `significant implications`.

## Remaining Limitations

- The current part-of-speech categories are rule-based lexicons, not a full POS-tagged analysis.
- Some words such as `critical`, `robust`, and `significant` are legitimate in water writing when tied to statistical or methodological context.
- The AI baseline is public and general academic; adding the user's own AI water drafts will make the contrast more targeted.
- The current figures from the earlier noun-heavy model should not be used as paper figures. New figures should be rebuilt from the writing-oriented tables.

## Generated Tables

Generated tables are in `artifacts/tables/writing_oriented/`:

- `writing_verbs_water_vs_controls.csv`
- `descriptive_adjectives_water_vs_controls.csv`
- `hedges_boosters_water_vs_controls.csv`
- `writing_phrase_patterns_by_group.csv`
- `ai_vs_water_writing_markers.csv`
- `revision_rule_candidates.csv`
