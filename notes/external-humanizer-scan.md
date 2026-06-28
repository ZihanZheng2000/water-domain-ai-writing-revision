# External Scan: AI Humanizer / Academic Rewrite Tools

## Purpose

This scan checks whether public "AI humanizer" or academic rewrite tools provide a research-grade method that can be borrowed for water-science manuscript revision.

## Main Finding

Most public tools are not trained domain-specific revision systems. They are usually prompt-based or rule-assisted rewriting pipelines. This supports the need for our project: a transparent, corpus-calibrated, water-domain revision method rather than a generic humanizer prompt.

## Checked Examples

| Project or source | What it appears to do | Training? | Relevance to our study |
|---|---|---:|---|
| `harshaneel/humanize` | LLM-agnostic humanize and AI-check skills, grounded in AI-writing/detection literature; works as installable skills for agents. | no model training apparent; skill/prompt workflow | Useful model for packaging a skill and grounding it in literature, but it is general humanization, not water-domain calibration. |
| `DadaNanjesha/AI-Text-Humanizer-App` | Streamlit/Python app with academic refinement, contraction expansion, academic transitions, passive voice option, synonym replacement, and statistics. | no clear domain training; rule/NLP transformations | Useful contrast: this is formalization/humanization, not corpus-derived field style. |
| `blader/humanizer` | Claude/OpenCode skill that audits AI-like writing patterns and rewrites; supports voice calibration from user samples. | no model training apparent; skill instructions | Useful for multi-pass audit-and-rewrite design, but evidence base is broad AI-writing patterns, not discipline-specific corpus evidence. |
| `StealthHumanizer` | Browser app with LLM rewrite, synonym/collocation replacement, multi-model chaining, and readability cleanup. | no clear training; multi-provider LLM prompting plus post-processing | Shows common humanizer architecture: prompt rewrite plus lexical post-processing. Our method should avoid detector-evasion framing and focus on scholarly field fit. |
| Prompt-rewriter research | Some research trains prompt rewriters with supervised learning and reinforcement learning for personalized generation. | yes, in prompt-rewriting research | Useful as a conceptual upper bound, but too heavy for this project. Our contribution can be corpus-calibrated skill construction without model fine-tuning. |
| Learning2Rewrite detection research | Uses rewriting behavior to improve AI-text detection generalization. | yes, for detection | Relevant to validation metrics and edit-distance thinking, but our goal is revision quality, not AI detection. |

## Lessons for Our Design

1. A generic humanizer is usually a black-box or prompt-only rewrite system.
2. A publishable water-science study needs a transparent construction method: corpus evidence -> marker tables -> rule candidates -> revision skill.
3. The skill should not be framed as "bypass detection." It should be framed as "domain-register calibration for AI-assisted manuscript revision."
4. We do not need to train a model for the first paper. A trained model could be a later extension, but the first version can be a reproducible corpus-derived rule/prompt protocol.
5. Validation is essential: we must show that revised AI passages move closer to water-journal usage without losing meaning.

## Sources

- `harshaneel/humanize`: https://harshaneel.github.io/humanize/
- `DadaNanjesha/AI-Text-Humanizer-App`: https://github.com/DadaNanjesha/AI-Text-Humanizer-App
- `blader/humanizer`: https://github.com/blader/humanizer
- `StealthHumanizer`: https://dev.to/rudra_sarker/i-built-stealthhumanizer-a-free-open-source-ai-text-humanizer-13-providers-no-login-3m3i
- Learning to Rewrite Prompts for Personalized Text Generation: https://arxiv.org/abs/2310.00152
- Learning to Rewrite: Generalized LLM-Generated Text Detection: https://arxiv.org/abs/2408.04237
