# Corpus-Calibrated Revision of AI-Written Water-Science Manuscripts: A Lexical and Phraseological Alignment Study

**Working manuscript draft.**  
Prepared from the current corpus, modeling, skill-construction, curated LLM-validation, and figure artifacts. Independent expert evaluation remains pending.

## Abstract

AI-assisted drafting can produce fluent academic prose that remains poorly aligned with the lexical and phraseological conventions of a target field. In water science, this mismatch often appears through broad evidential verbs, promotional modifiers, generic implication phrases, and method descriptions that are formally academic but weakly matched to water-journal usage. This study treats AI manuscript revision as a corpus-calibration problem. We constructed a demo-scale contrastive corpus comprising 500 water-science research articles, 500 environmental near-neighbor articles, 557 general academic articles, and 500 machine-written academic passages from a public AI-text dataset. Broad frequency and keyness modeling was first used as a corpus diagnostic. The analysis was then narrowed to writing-oriented features: method/result verbs, descriptive adjectives, hedges and boosters, phrase frames, and AI-over-water writing markers. These features were converted into a transparent revision skill that diagnoses generic AI wording, identifies sentence function, applies water-style method/result/association/attribution moves, and checks scientific guardrails. In a curated LLM validation on 10 manually screened public AI-written water or hydro-environmental passages, the water-skill prompt reduced AI-generic markers from 24.547 to 6.295 per 1,000 words, compared with 14.111 after generic academic polishing. It also increased water-style phrase frames from 0.386 to 7.262 per 1,000 words and water-style verbs from 4.170 to 16.439 per 1,000 words. The results support corpus-calibrated revision as a transparent alternative to generic AI "humanization," while underscoring the need for larger water-specific AI validation data and independent expert review.

**Keywords:** AI-assisted writing; water science; corpus linguistics; academic phraseology; manuscript revision; lexical calibration; large language models

## 1. Introduction

Large language models can generate plausible academic prose across a wide range of disciplines. For researchers, this creates practical opportunities for drafting, revision, summarization, and language polishing. Yet fluency alone does not guarantee field-appropriate writing. A passage may be grammatically correct and conventionally academic while still using verbs, modifiers, and phrase frames that are unusual, overly generic, or rhetorically miscalibrated for a target field.

This problem is particularly relevant to manuscript revision. A water-science author may not require an AI system to write a complete paper; instead, the task may be to revise an AI-generated or AI-polished draft so that its wording better fits hydrology, water quality, water treatment, groundwater, or water-resources journals. The challenge is subtle. It is not enough to ask whether a term is technical, nor is it sufficient to replace general words with water-domain nouns. Topic nouns, chemical names, acronyms, model names, and site names can classify a corpus, but they rarely provide direct guidance for revising a sentence. Revision depends more on functional wording: how studies report methods, state results, express association, attribute mechanisms, hedge uncertainty, and discuss implications.

Generic AI academic prose often relies on broad claim verbs and evaluative phrasing such as "reveal," "demonstrate," "highlight," "novel," "robust," "crucial," "complex interplay," and "significant implications." These expressions are not inherently wrong, and some occur in human-written water papers. However, when they appear repeatedly without specific measured variables, methods, sites, processes, or uncertainty, they can make a manuscript read as broadly academic rather than water-domain specific. Conversely, water-science articles often make heavy use of concrete method and result verbs such as "assess," "evaluate," "measure," "monitor," "estimate," "simulate," "quantify," "vary," and "attribute," as well as phrase frames such as "the results indicate," "was measured," "was estimated," "was associated with," and "may be attributed to."

This study approaches AI-written manuscript revision as a corpus-calibrated lexical and phraseological alignment problem. Rather than relying on generic style-transfer prompts for humanization or academic polishing, the proposed workflow asks whether a draft's wording can be diagnosed against a target-domain corpus and revised using transparent evidence-derived rules. The output is neither a full-paper writing system nor an AI detector. It is a revision protocol intended to align AI-written passages with water-science journal phraseology while preserving scientific meaning.

The study makes four contributions. First, it describes a demo-scale corpus design for water-domain lexical calibration, including water, environmental near-neighbor, general academic, and AI-written comparison corpora. Second, it demonstrates why raw keyness and frequency outputs are insufficient for revision when dominated by topic nouns and artifacts, and it proposes a writing-oriented feature layer focused on verbs, modifiers, hedges, boosters, and phrase frames. Third, it converts corpus evidence into a transparent revision skill with diagnostic categories, revision operations, and scientific guardrails. Fourth, it provides a preliminary validation comparing original AI passages, generic academic polishing, and water-skill revision.

## 2. Related Work

### 2.1 Discipline-Specific Academic Vocabulary and Phraseology

Research in English for Academic Purposes and corpus linguistics has long shown that academic vocabulary is not fully general. A word may appear broadly academic while behaving differently across fields in frequency, collocation, phraseology, and rhetorical function. Discipline-specific vocabulary studies therefore build subcorpora, compare frequency and coverage, and inspect collocational behavior rather than treating a single academic word list as universally valid.

Environmental science provides a useful near-neighbor example. Liu and Han (2015) developed an Environmental Academic Word List and showed that domain-specific academic vocabulary can provide better coverage and relevance than a general academic list for environmental science learners. For the present study, this supports the idea that water science should not be calibrated only against general academic English. However, environmental science is also close enough to water science that it may hide water-specific signals. For this reason, the present design includes both a near-neighbor environmental comparison corpus and a broader general academic comparison corpus.

Work on discipline-specific phraseology is also relevant. Rees (2016, 2020) argues for a phraseological approach to academic vocabulary, emphasizing that common academic words should be studied through the patterns and meanings they take on in specific disciplines. Similarly, research on multi-word constructions and lexical bundles (Liu, 2012; Alasmary, 2022) demonstrates that recurring phrases can be identified using normalized frequency, dispersion, and functional classification. These methods suggest that the present project should not stop at unigram frequency. Revision requires attention to phrase frames and local wording patterns.

### 2.2 Water-Adjacent Corpus Work

Direct work on water-science manuscript phraseology appears limited. Water-adjacent terminology studies, such as corpus-based analyses of hydromelioration terminology (Xolmo'minov et al., 2025), show that irrigation, drainage, hydrology, soil science, and environmental engineering texts can be studied through frequency and collocation. However, such studies are usually terminology-oriented. They do not directly address AI-written manuscript revision or the phraseological differences between water-journal writing and general AI academic prose.

This gap motivates the present study. The project does not attempt to produce a comprehensive water terminology resource. Instead, it targets wording that matters for revision: method verbs, result frames, attribution language, hedging, and broad AI-style expressions that may require replacement, qualification, or contextualization.

### 2.3 AI-Generated Academic Writing and Humanizer Tools

Recent studies of AI-generated academic writing show that LLM text can differ from human academic text in lexical distribution, formulaic expression, and stylistic variability. Work on overrepresented LLM-associated words, including studies of terms such as "delve," shows that frequency analysis remains informative even as human and AI writing styles co-evolve (Juzek & Ward, 2024; Geng & Trotta, 2025). Other research compares informality and other linguistic features in AI-generated and human-written academic texts (Zhao & Lei, 2026).

At the same time, public "AI humanizer" tools are often prompt-based or rule-assisted rewriting systems. They may use synonym replacement, readability cleanup, multi-pass rewriting, or broad AI-style pattern checks. Some are packaged as reusable skills or apps, but most do not provide a discipline-specific corpus-derived method. This distinction is important. The present study is not designed to bypass detection or to make writing generically "human." It aims to make revision more transparent by connecting each major wording intervention to contrastive corpus evidence and a guardrail about scientific meaning.

## 3. Research Design

### 3.1 Research Question

The central research question is:

> Can a corpus-derived lexical and phraseological profile be converted into a transparent revision skill that improves the water-domain fit of AI-written academic passages?

This question is divided into two experiments.

Experiment 1 is a method-construction experiment. It builds contrastive corpora, extracts writing-oriented lexical and phraseological features, interprets AI-over-water and water-over-AI signals, and converts them into a revision skill.

Experiment 2 is a validation experiment. It tests whether the skill moves AI-written water/environment-adjacent passages toward water-domain journal wording more effectively than generic academic polishing while preserving meaning.

### 3.2 Corpus Design

The study uses four corpus groups. The water corpus represents the target domain register. The environmental near-neighbor corpus provides a close disciplinary control. The general academic corpus provides a broad academic control. The AI baseline provides generic AI-written academic prose for detecting formulaic or overgeneralized expressions.

The demo-scale target was 500 usable full texts per human-written group and 500 usable AI-written passages. A success-driven acquisition rule was used: candidate links did not count as corpus articles. A text counted only when a locally saved source could be extracted into usable plain text. Structured HTML, XML, or clean text was preferred where possible, with PDF-derived text used only when necessary.

The final usable corpus consisted of 500 water-science articles, 500 environmental near-neighbor articles, 557 general academic articles, and 500 machine-written academic passages used in the section manifest (Figure 1). The water corpus included Hydrology and Earth System Sciences, Frontiers in Water, npj Clean Water, Environmental Science: Water Research & Technology, and PLOS Water, with 100 usable texts from each. The environmental corpus included Atmospheric Chemistry and Physics, Biogeosciences, Earth System Science Data, Environmental Sciences Europe, and Frontiers in Environmental Science. The general corpus included Nature Communications, Scientific Reports, PLOS ONE, Royal Society Open Science, RSC Advances, and eLife.

![Figure 1. Corpus composition for lexical calibration. Panel A reports the number of usable texts in each corpus group. Panel B reports token volumes used in modeling, making explicit the shorter length of the AI baseline passages relative to full research articles.](../artifacts/figures/publication/figure1_corpus_composition.svg)

Some originally preferred top journals, including Water Resources Research, Journal of Hydrology, Advances in Water Resources, and Water Research, remained in the metadata candidate pool but were not included in the final successful-text corpus because direct retrieval was blocked or unreliable in the current environment. This is a limitation of the present demo-scale corpus.

The AI baseline was drawn from the public CogniSAL/MDAIGT dataset, using the `train_academic_articles` split. From 1,100 staged rows, 535 were labeled machine and 565 human. The model used the first 500 machine passages as the AI baseline.

### 3.3 Text Processing and Section Manifest

Human article texts were extracted into plain text and then split into section-level files where headings could be detected. The section manifest contained 5,838 rows. The final modeling inputs included 1,764 water sections, 2,072 environmental sections, 1,502 general academic sections, and 500 AI-machine passages. Token counts were approximately 1.76 million for water, 2.36 million for environmental, 1.10 million for general academic, and 64,119 for the AI-machine baseline.

Section parsing was heuristic. The analysis therefore treats section-level signals as useful but provisional. Claims about specific sections should be checked against the section quality markers before being used in a final submission.

## 4. Modeling and Skill Construction

### 4.1 Broad Lexical Modeling

The first modeling layer calculated unigram frequencies, bigram and trigram frequencies, keyness contrasts, per-journal frequency profiles, AI-over-water phrases, water-over-AI phrases, and collocation patterns. This layer was useful for corpus sanity checking. It confirmed that the water corpus contained domain-specific terms and that the AI baseline contained formulaic academic phrases such as "key findings indicate," "key findings reveal," "conclusion highlights," "significant implications," "contribute deeper understanding," "methodology employed," and "utilizing combination."

However, the broad lexical model also revealed a problem. Many high-keyness water items were topic nouns, acronyms, place names, model names, or extraction artifacts. Examples included terms such as "piped," "desalination," "post-wildfire," "wqi," "handwashing," "water-quality," and "swat." These terms may help distinguish corpus topics, but they are not directly useful for revising AI-written prose. A revision skill should not simply insert water-domain nouns into a sentence. It must help decide how claims, methods, results, uncertainty, and implications should be phrased.

### 4.2 Writing-Oriented Feature Layer

The second modeling layer therefore focused on writing-oriented features:

- method and result verbs;
- descriptive adjectives;
- hedges and boosters;
- reusable phrase frames;
- AI-over-water writing markers;
- water-over-AI missing phraseology.

Topic nouns, acronyms, model names, place names, and technical terms without a writing function were excluded from the core revision-rule layer. They may still be useful for diagnostic corpus figures, but they should not become automatic replacement rules.

Water-leaning verbs included `assess`, `evaluate`, `monitor`, `simulate`, `attribute`, `vary`, `measure`, and `enable`. These are useful for revision because they encourage operational and evidential phrasing rather than broad promotional claims. The AI baseline overrepresented generic academic markers including `investigate`, `reveal`, `demonstrate`, `underscore`, `highlight`, `provide`, `offer`, `novel`, `crucial`, `complex`, `comprehensive`, `robust`, `critical`, and `significant`. It also overused generic frames such as `key findings indicate/reveal/include/suggest`, `deeper understanding`, `significant implications`, `methodology employed`, `utilizing a combination`, `robust framework`, and `complex interplay`.

Phrase-frame contrast was especially informative. In the AI baseline, broad evidential packaging such as "findings show/indicate/suggest/reveal" occurred at about 2,173 per million tokens, compared with about 83 per million tokens in the water corpus. Water articles showed stronger use of concrete method and result frames such as "we used/applied/evaluated/assessed/estimated/quantified/measured/monitored/simulated/compared," "was/were used/applied/estimated/measured/calculated/evaluated/assessed," and attribution frames such as "can be attributed to." The highest-ranking AI-over-water markers were dominated by broad evidential verbs and promotional modifiers rather than water-domain technical nouns (Figure 2).

![Figure 2. AI-over-water writing markers. Bars show the top lexical markers overrepresented in public AI academic passages relative to the water corpus. These markers are treated as review targets rather than banned words; context determines whether revision is appropriate.](../artifacts/figures/publication/figure2_ai_over_water_markers.svg)

### 4.3 From Corpus Evidence to Revision Rules

Candidate rules were created when a term or phrase satisfied at least one of three conditions: it was overrepresented in the AI baseline relative to the water corpus; it was more common in water than in the AI baseline and useful for method or result framing; or it was functionally interpretable as claim framing, method description, result reporting, association, attribution, or implication.

Each rule stored the marker, issue type, water-style direction, evidence basis, and caution. For example, `reveal/reveals/revealed` was treated as a broad claim verb. The revision direction was to prefer `indicate`, `suggest`, `show`, or a direct measured result when evidence is directly stated, while keeping `reveal` if it is semantically precise and supported by a clear result. Similarly, `robust` was not banned. It was flagged as potentially promotional unless robustness had actually been evaluated or the phrase was technical, such as "robust regression." `Critical` was treated cautiously because it can be vague in "critical role" but technically appropriate in "critical threshold."

This manual interpretation step is central. The skill is not a word list and not a synonym table. It encodes operations. A method sentence may be rewritten using `used`, `applied`, `measured`, `monitored`, `estimated`, `quantified`, `simulated`, `evaluated`, `assessed`, or `compared`. A result sentence may be rewritten using `the results indicate`, `the results suggest`, `X was higher/lower`, `X varied with`, `X was estimated`, or `X was measured`. An association sentence may use `was associated with`, `were associated with`, `was correlated with`, or `varied with`. An attribution sentence may use `may be attributed to`, `can be attributed to`, `may reflect`, or `is likely related to`, depending on evidential strength.

### 4.4 The Revision Skill

The resulting artifact is `deliverables/water-science-revision-skill.md`. It implements a four-step workflow. First, it identifies the scientific function of each sentence or clause: study aim, method, result, association, mechanism, or implication. Second, it detects AI-generic markers such as broad claim verbs, promotional adjectives, vague complexity phrases, generic implication phrases, inflated method wording, and AI summary frames. Third, it chooses a water-style revision move that matches the sentence function. Fourth, it applies a guardrail check.

The guardrails prohibit adding scientific claims, inventing variables, methods, sites, mechanisms, or citations, removing needed uncertainty, turning association into causation, altering units or technical names, or forcing wording from one water subfield into another. The skill output is designed to include a revised passage, a revision table, and notes requiring author review. This makes the revision process auditable.

## 5. Validation

### 5.1 Validation Set

For preliminary validation, public AI-written academic passages were filtered for water or environmental relevance. The selection script scanned 535 machine-labeled rows from the AI baseline, split long texts into paragraph-like passages, retained passages between 80 and 260 words, excluded obvious off-topic material, and ranked candidates by water/environment keyword hits and AI-generic marker hits.

The automatic retrieval step produced 44 candidates. Manual topic screening then retained 10 passages that were defensible as water, aquatic, hydro-environmental, or adjacent fluid/environmental-process writing. Retained passages included topics such as water-surface spray formation, regional environmental monitoring with water-pollution pressure, aqueous hydration, turbid aquatic photometry, water-drop motion, osmosis, stratified fluid flow, fog detection, and flood-related extreme weather. This curated set should be treated as a proof-of-concept validation set rather than a final representative water-science benchmark.

### 5.2 Conditions

The LLM validation compared three conditions:

1. Original AI passage.
2. Generic LLM academic polish.
3. Water-skill LLM revision using the corpus-derived revision protocol.

Both revised conditions were generated through the OpenAI Responses API using the same model (`gpt-4.1-mini`) and temperature setting (0.2). The generic condition asked for clarity, concision, and formal academic style while preserving scientific content. The water-skill condition used the same preservation guardrails but added the corpus-derived instruction set: diagnose AI-generic wording internally, preserve information density, avoid unsupported claim strengthening, prefer concrete method/result/association/attribution frames, and avoid adding scientific claims.

### 5.3 Automatic Metrics

Three automatic lexical metrics were calculated:

- AI-generic markers per 1,000 words;
- water-style phrase frames per 1,000 words;
- water-style verbs per 1,000 words.

The water-skill revision reduced AI-generic markers from 24.547 to 6.295 per 1,000 words. Generic LLM polish also reduced AI-generic markers, but less strongly, from 24.547 to 14.111 per 1,000 words. Water-style phrase frames increased from 0.386 to 7.262 per 1,000 words after water-skill revision, compared with 2.110 per 1,000 words after generic polish. Water-style verbs increased from 4.170 to 16.439 per 1,000 words after water-skill revision, compared with 3.698 after generic polish (Figure 3).

![Figure 3. Curated LLM validation outcomes. Panel A compares automatic lexical metrics across original AI passages, generic LLM polishing, and water-skill LLM revision. Panel B reports mean passage length to check whether revision effects are caused by aggressive summarization.](../artifacts/figures/publication/figure3_validation_outcomes.svg)

Mean passage length was 218.8 words for original AI passages, 188.3 words after generic polish, and 194.8 words after water-skill revision. Thus, the observed lexical movement was not produced by empty outputs or extreme compression. Character-level sequence similarity to the original (Python `difflib.SequenceMatcher` ratio) was 0.171 for generic polish and 0.129 for water-skill revision, confirming that both conditions made substantial lexical changes rather than minor surface edits. Meaning preservation was controlled procedurally through prompt guardrails, but it was not independently verified by expert reviewers in this version.

### 5.4 Interpretation of the Validation

The validation tests the direction of revision rather than final manuscript quality. It shows that a corpus-derived prompt can move public AI-written passages away from overrepresented AI-generic wording and toward water-style method/result phraseology more strongly than generic academic polishing. It does not prove that the revised passages are ready for submission. A publication-grade evaluation should add blinded ratings by water-domain researchers for field fit, scientific precision, meaning preservation, and journal suitability.

## 6. Results

### 6.1 Broad Keyness Is Useful for Corpus Checking but Not Sufficient for Revision

The first modeling layer demonstrated that corpus contrasts can distinguish water-domain material from other academic writing. However, many high-ranking items were topic-specific nouns, acronyms, or artifacts. This finding is important because it prevents a false methodological shortcut. If the goal is manuscript revision, high keyness alone is not enough. A word may strongly identify a water corpus and still be useless as a revision rule.

The practical implication is that frequency figures should be retained but reframed. Topic-heavy keyness figures can serve as corpus-domain validation. Revision-oriented figures should instead focus on method/result verbs, AI-over-water generic markers, and phrase-frame contrasts.

### 6.2 AI-Written Academic Passages Overuse Generic Evidential Packaging

The AI baseline showed strong use of broad evidential and promotional frames. Phrases such as `key findings reveal`, `key findings indicate`, `significant implications`, `deeper understanding`, `methodology employed`, and `utilizing a combination` were common AI-over-water candidates. These phrases are not universally wrong, but they often package claims without specifying the measured variable, method, uncertainty, or mechanism.

This result supports a central design choice of the skill: the revision target should not be "make the sentence more formal." It should be "make the sentence more specific, measured, and functionally aligned with water-science reporting."

### 6.3 Water-Style Revision Requires Operations Rather Than Synonym Replacement

The writing-oriented analysis showed that useful water-style markers are functional. They include verbs and phrase frames that report what the study did and what the results support: `assess`, `evaluate`, `monitor`, `measure`, `simulate`, `estimate`, `quantify`, `vary`, `attribute`, `results indicate`, `was measured`, `was associated with`, and `may be attributed to`.

These markers cannot be applied mechanically. For example, replacing every instance of "demonstrate" with "indicate" may weaken a legitimate validation claim. Replacing every "critical" may corrupt technical phrases such as "critical threshold." The skill therefore combines corpus evidence with context-sensitive operations and cautions.

### 6.4 Preliminary Validation Supports the Skill Direction

The curated LLM validation suggests that the water-skill revision changes the target features in the intended direction. Compared with generic LLM polishing, it more strongly reduced AI-generic markers and increased water-style phrase frames and verbs. The passage-length check suggests that these changes were not caused by empty outputs or extreme summarization.

At the same time, the validation also highlights risks. Water-skill revision makes larger lexical and phraseological changes than generic polishing and therefore has a higher risk of semantic drift. A final system should therefore preserve the audit table and author-review flags rather than applying all changes automatically.

## 7. Discussion

### 7.1 Why Corpus-Calibrated Revision Is Different from Generic Humanization

Public AI humanizer tools generally aim to make text sound less AI-like or more human. They often use broad stylistic heuristics, synonym substitution, readability adjustment, or generic prompt-based rewriting. The present study takes a different approach. It does not attempt to hide AI use or bypass detection. Instead, it treats the revision problem as field-register calibration.

This distinction matters. A water-science manuscript does not merely need to sound human. It needs to report methods, results, uncertainty, mechanisms, and implications in ways that are recognizable to the field. A generic humanizer may reduce some formulaic AI wording, but it has no reason to prefer water-style method/result/association frames unless those preferences are encoded. The validation results reflect this difference: generic polish reduced AI markers but produced much smaller gains in water-style phrase frames and did not increase water-style verbs.

### 7.2 The Role of Human Interpretation

The study also shows that corpus statistics require interpretation. Early frequency and keyness outputs produced many terms that were distinctive but not revision-useful. The shift from raw lexical contrast to writing-oriented features was therefore not a cosmetic adjustment. It was necessary for aligning the analysis with the practical goal.

Human interpretation also prevents overcorrection. Words such as "robust," "critical," "significant," and "demonstrate" can be appropriate in specific technical contexts. A good revision skill should flag them for review, not ban them. The skill should preserve technical precision and uncertainty while reducing unsupported generic emphasis.

### 7.3 Implications for AI-Assisted Manuscript Workflows

The proposed workflow has broader implications for AI-assisted research writing. Rather than relying on one-shot style-transfer prompts, researchers can build small, auditable, domain-calibrated skills. These skills can be constructed from corpus evidence and revised as the corpus improves. They can also be attached to author review logs, making AI-assisted revision more transparent.

In this sense, the contribution is methodological. The specific water-science skill is a first version. The larger idea is a pipeline: build a target-domain corpus, compare it with near-neighbor, general academic, and AI-written corpora, extract writing-oriented features, interpret them into revision operations, and validate the result against both automatic metrics and human judgments.

## 8. Limitations

This study has several limitations.

First, the corpus is demo-scale and open-access constrained. Some originally targeted top journals could not be reliably retrieved in the current environment and were replaced by more accessible sources. The corpus still contains 1,557 usable human-written full texts, but the journal mix should be improved before a final publication.

Second, section parsing was heuristic. Section-specific claims should be treated cautiously until section labels are manually audited or improved with more robust parsers.

Third, the AI baseline is public and general academic, not specifically water-domain AI writing. The curated validation set contains only 10 water or hydro-environmental passages, so the validation is proof-of-concept rather than statistically definitive. Future work should add user-provided AI water manuscripts or a curated public water-specific AI draft set.

Fourth, automatic marker metrics are partly aligned with the rules used to construct the skill. They are useful for checking whether the revision moved in the intended lexical direction, but they are not independent proof of writing quality.

Fifth, independent human evaluation remains pending. A publication-grade study should use multiple water-domain researchers and report inter-rater agreement for field fit, scientific precision, meaning preservation, and journal suitability.

Finally, the skill focuses on lexical and phraseological revision. It does not assess novelty, literature coverage, data quality, statistical validity, or full manuscript argumentation.

## 9. Conclusion

This study presents a corpus-calibrated approach to revising AI-written water-science manuscript passages. The key finding is that useful revision guidance cannot be derived from raw keyness alone. Topic nouns and acronyms may distinguish a corpus, but they do not necessarily help revise AI prose. A more useful approach focuses on writing-oriented features: method/result verbs, descriptive modifiers, hedges and boosters, phrase frames, and AI-over-water generic markers.

The resulting revision skill is transparent. It diagnoses AI-generic wording, identifies sentence function, applies water-style method/result/association/attribution moves, and checks scientific guardrails. Preliminary validation suggests that the skill reduces AI-generic markers and increases water-style phraseology more effectively than generic academic polishing, although it also requires careful author review to protect meaning preservation.

The main contribution is therefore not a prompt alone. It is a reproducible method for converting contrastive corpus evidence into an auditable domain-revision protocol. With stronger water-specific AI validation data and independent expert evaluation, this approach could support more reliable AI-assisted manuscript revision in water science and other specialized research fields.

## Data and Code Availability

Aggregate tables, scripts, and summaries are in the repository root:

- `artifacts/code/run_writing_oriented_model.py`
- `artifacts/code/stage_validation_set.py`
- `artifacts/code/run_validation_v1.py`
- `artifacts/code/curate_validation_set.py`
- `artifacts/code/run_llm_validation_v2.py`
- `artifacts/code/score_llm_validation_v2.py`
- `artifacts/code/make_publication_figures.py`
- `artifacts/tables/writing_oriented/`
- `artifacts/validation/`
- `artifacts/figures/publication/`
- `deliverables/water-science-revision-skill.md`
- `notes/skill-construction-method.md`

Full article texts should not be redistributed unless licensing permits. The paper should report aggregate statistics and provide metadata, scripts, and derived non-copyrighted outputs where possible.

## AI Use Disclosure

This working draft and the associated revision-skill artifacts were developed with AI assistance. AI was used to help design the workflow, draft text, write scripts, summarize intermediate results, run prompt-based validation, and prepare figures. The corpus-derived statistics, generated files, and validation outputs remain subject to human review. No independent expert evaluation has yet been completed.

## References

Alasmary, A. A. (2022). Comparing lexical bundles across three advanced mathematical text types: A corpus-based genre-focused investigation. *SAGE Open*, 12(3). https://doi.org/10.1177/21582440221113824

Geng, M., & Trotta, R. (2025). Human-LLM coevolution: Evidence from academic writing. *Findings of ACL 2025*. https://doi.org/10.18653/v1/2025.findings-acl.657

Liu, D. (2012). The most frequently-used multi-word constructions in academic written English: A multi-corpus study. *English for Specific Purposes*, 31(1), 25-35. https://doi.org/10.1016/j.esp.2011.07.002

Liu, J., & Han, L. (2015). A corpus-based environmental academic word list building and its validity test. *English for Specific Purposes*, 39, 1-11. https://doi.org/10.1016/j.esp.2015.03.001

Juzek, T. S., & Ward, Z. B. (2024). Why does ChatGPT "delve" so much? Exploring the sources of lexical overrepresentation in large language models. arXiv. https://arxiv.org/abs/2412.11385

Rees, G. P. (2016). Corpus evidence for a discipline-specific phraseological approach to academic vocabulary. *Research in Corpus Linguistics*, 4, 61-74. https://doi.org/10.32714/ricl.04.07

Rees, G. P. (2020). Discipline-specific academic phraseology: Corpus evidence and potential applications. https://repositori.upf.edu/items/a5f4f565-3688-4635-82f8-4244637798a6

Xolmo'minov, O. S. o'g'li, Sayfullayev, A. I. o'g'li, & Sattorova, D. B. qizi. (2025). A corpus-based analysis of specialized terminology in English hydromelioration texts. Zenodo. https://doi.org/10.5281/zenodo.15668012

Zhao, N., & Lei, L. (2026). Informality features in AI-generated academic writing: A corpus-based comparison between human and AI. *Journal of English for Academic Purposes*, 79, 101629. https://doi.org/10.1016/j.jeap.2026.101629

