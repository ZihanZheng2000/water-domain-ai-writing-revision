# Literature Review: Corpus-Based Lexical Calibration for Water-Domain AI Draft Revision

## Review Question

Has similar work been done in water science, environmental science, or other disciplines on using corpus evidence to calibrate academic word choice, phraseology, lexical bundles, or collocations? If so, which methods can be borrowed for a water-domain AI-draft revision skill?

## Preliminary Finding

The closest established literature is not in water science itself, but in English for Academic Purposes (EAP), corpus linguistics, academic vocabulary lists, lexical bundles, and discipline-specific phraseology. Environmental science has at least one field-specific academic word-list study. Water-adjacent terminology work exists, but a focused corpus study that compares mainstream water-journal wording against general academic writing and AI-generated prose appears to be a gap.

This is good for the project: the method is well supported by other fields, while the specific application to water-domain AI-draft revision looks underexplored.

## Water and Water-Adjacent Work

| Study or area | Relevance | Limitation for this project |
|---|---|---|
| Corpus-based analysis of English hydromelioration terminology | Shows that water-adjacent technical fields can be studied through frequency, collocation, and comparative profiling. It focuses on irrigation, drainage, hydrology, soil science, and environmental engineering terminology. | It is terminology/ESP-oriented and appears narrow to hydromelioration, not mainstream water-journal phraseology or AI-draft revision. |
| Environmental Academic Word List (EAWL) | Demonstrates that a field-specific academic word list can outperform a general Academic Word List for environmental science learners. Useful because water science partly overlaps environmental science. | Environmental science is a near-neighbor, not a water-specific corpus. It may hide the differences between water journals and broader environmental writing. |
| Environmental terminology / EcoLexicon-style work | Useful for domain terminology, multilingual terminology, and concept representation. | Usually focuses on terminology and knowledge representation, not manuscript-level academic phraseology or AI writing. |

**Interpretation:** There is enough water-adjacent precedent to justify the project, but not enough to solve the exact problem. We still need a dedicated water-journal corpus.

## Other-Discipline Methods Worth Borrowing

### 1. Discipline-Specific Academic Vocabulary

EAP research has repeatedly shown that "academic vocabulary" is not fully general. Words may look broadly academic, but their meanings, collocations, and frequency differ across disciplines.

Useful method:

- build discipline subcorpora
- calculate coverage and frequency
- compare across disciplines
- inspect collocations around selected academic words
- avoid treating a general academic word list as universally valid

How to borrow:

- do not only ask whether a word is academic
- ask whether it behaves naturally in water-domain articles
- compare water usage against general academic science and environmental science

### 2. Discipline-Specific Phraseology

Studies on discipline-specific phraseology combine statistical extraction with close contextual interpretation. One useful model examines collocational behavior of common verbs across an eight-million-word research-article corpus in history, management studies, and microbiology.

Useful method:

- select frequent and widely occurring verbs
- analyze collocational behavior
- use corpus pattern analysis or concordance inspection to map meaning and usage

How to borrow:

- focus on verbs that AI often overuses or misuses, such as `address`, `highlight`, `enhance`, `facilitate`, `demonstrate`, `underscore`, `leverage`
- compare what objects these verbs take in water articles
- flag a verb only when the local noun/phrase pattern is not water-like

### 3. Multi-Word Constructions and Lexical Bundles

General academic writing studies identify common multi-word constructions using large corpora such as COCA and BNC. Other studies compare lexical bundles across genres or disciplines, often using length, normalized frequency, and dispersion thresholds.

Useful method:

- extract 2-, 3-, and 4-word bundles
- normalize counts per million words
- require dispersion across multiple articles, not just high frequency in one article
- merge overlapping bundles
- classify bundles by function, such as research-oriented, text-oriented, or participant-oriented

How to borrow:

- keep 2-grams and 3-grams as the main project focus because water-domain collocations may be shorter than classic 4-word lexical bundles
- use dispersion to avoid overfitting to one paper or one author
- classify phrases by section: Abstract, Introduction, Methods, Results, Discussion

### 4. AI-Generated Academic Writing Studies

Recent work shows that AI-generated academic text can differ from human-written text in lexical distribution, informality, variability, and formulaic expression. Other work tracks overrepresented LLM-associated words in academic abstracts and shows that word-frequency analysis remains useful, although human and LLM writing styles co-evolve.

Useful method:

- build a comparable AI-generated corpus
- use fixed prompts and record model, prompt, date, topic, and section
- compare human-written and AI-generated texts statistically
- avoid treating any one word as a universal AI marker

How to borrow:

- compare water corpus against an AI baseline corpus
- include the user's own AI drafts when available
- track `AI-over-water` expressions and `water-over-AI` missing phraseology
- treat AI-likeness as a corpus tendency, not as a detection verdict

## Methodological Lessons for This Project

| Lesson | Consequence for our design |
|---|---|
| Frequency alone is not enough. | Use frequency plus dispersion and context checks. |
| General academic vocabulary can be misleading. | Compare water against general academic science, not only environmental science. |
| Nearby disciplines can hide the target signal. | Keep environmental science as a near-neighbor corpus, but add a more general academic corpus. |
| Collocation is central. | Analyze what verbs, adjectives, and nouns occur near key water terms. |
| AI writing changes over time. | Record model and date for AI baseline passages. |
| Rare does not mean wrong. | Flag only when rarity aligns with awkward collocation, generic wording, or section mismatch. |

## Working Gap Statement

Existing corpus studies support the idea that academic vocabulary and phraseology are discipline-specific, and recent AI-writing studies support comparing AI-generated prose against human academic corpora. However, a focused study that builds a mainstream water-journal corpus, compares it with general academic and AI baseline corpora, and converts the results into a practical AI-draft revision skill appears to be underdeveloped.

## Implications for Our Research Design

1. Keep the project narrow: word frequency, short phrases, and collocation.
2. Use at least three contrasts: water vs non-water environmental, water vs non-environment general academic, and water vs AI baseline.
3. Use dispersion thresholds so frequent phrases must appear across multiple articles.
4. Prefer section-specific analysis because Methods wording differs from Discussion wording.
5. Convert findings into a revision table, not a list of banned words.
6. Treat the output as a lexical calibration tool, not an AI detector.

## Preliminary Source List

- Liu, J., & Han, L. (2015). A corpus-based environmental academic word list building and its validity test. *English for Specific Purposes*, 39, 1-11. https://doi.org/10.1016/j.esp.2015.03.001
- Rees, G. P. (2016). Corpus evidence for a discipline-specific phraseological approach to academic vocabulary. *Research in Corpus Linguistics*, 4, 61-74. https://doi.org/10.32714/ricl.04.07
- Rees, G. P. (2020). Discipline-specific academic phraseology: corpus evidence and potential applications. https://repositori.upf.edu/items/a5f4f565-3688-4635-82f8-4244637798a6
- Liu, D. (2012). The most frequently-used multi-word constructions in academic written English: A multi-corpus study. *English for Specific Purposes*, 31(1), 25-35. https://doi.org/10.1016/j.esp.2011.07.002
- Alasmary, A. A. (2022). Comparing lexical bundles across three advanced mathematical text types: a corpus-based genre-focused investigation. *SAGE Open*, 12(3). https://doi.org/10.1177/21582440221113824
- Geng, M., & Trotta, R. (2025). Human-LLM Coevolution: Evidence from Academic Writing. *Findings of ACL 2025*. https://doi.org/10.18653/v1/2025.findings-acl.657
- Mielke, S. J., & Trott, S. (2024). Why Does ChatGPT "Delve" So Much? Exploring the Sources of Lexical Overrepresentation in Large Language Models. arXiv. https://arxiv.org/abs/2412.11385
- Zhao, N., & Lei, L. (2026). Informality features in AI-generated academic writing: A corpus-based comparison between human and AI. *Journal of English for Academic Purposes*, 79, 101629. https://doi.org/10.1016/j.jeap.2026.101629
- Yuldasheva, N. L. qizi, & Tangriyev, A. I. o'g'li. (2025). Corpus-based analysis of specialized terminology in English hydromelioration texts. https://doi.org/10.5281/zenodo.15667999
