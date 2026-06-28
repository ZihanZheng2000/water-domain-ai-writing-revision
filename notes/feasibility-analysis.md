# Feasibility Analysis

## Purpose

This document checks whether the proposed corpus design is practically feasible:

- 1,000 water-domain research articles
- 1,000 non-water environmental research articles
- 1,000 non-environment general academic research articles
- about 1,000 AI baseline passages

It also defines a smaller demo design if full-scale collection proves too slow or unstable.

## Short Answer

The full-scale design is feasible in article-count terms, but automated full-text acquisition will require source-specific retrieval logic. The preferred source format is structured full text, not PDF. Some open-access publishers provide stable HTML, XML, or JATS-like full text, while others expose enough open-access metadata but complicate direct automated retrieval.

Recommended path:

1. First run an approved demo with 5 journals per human corpus group and 100 articles per journal, for 500 articles per group.
2. Generate 300-500 AI baseline passages across fixed prompts and multiple models.
3. Verify structured full-text retrieval, text extraction, section splitting, vocabulary filtering, and frequency analysis.
4. Scale to 1,000 articles per group only after the demo pipeline is stable.

## Feasibility Check Method

I used OpenAlex source and works metadata to check approximate open-access article counts from 2006-2026, filtered to research-article-like records where possible. I also attempted direct PDF downloads from representative publishers.

Counts below should be treated as feasibility estimates, not final corpus counts. The final corpus still needs article-level screening for article type, water-topic exclusion in control groups, section availability, and duplicate removal.

## Water-Domain Corpus

Target: 10 journals x 100 research articles = 1,000 articles.

| Journal | Estimated OA articles, 2006-2026 | Download feasibility | Notes |
|---|---:|---|---|
| Water Research | 3,659 | medium | Many OA records exist; direct OpenAlex sample returned a non-PDF asset, so needs ScienceDirect-specific handling. |
| Journal of Hydrology | 3,803 | medium | Many OA records exist; direct DOI links often resolve to HTML, not immediate PDF. |
| Water Resources Research | 8,608 | high | Wiley PDF-direct sample URL available. |
| Advances in Water Resources | 1,107 | medium | Enough OA records; likely needs ScienceDirect handling. |
| Environmental Science: Water Research & Technology | 653 | high | RSC sample PDF downloaded successfully. |
| Hydrology and Earth System Sciences | 5,409 | high | Copernicus PDF downloaded successfully. |
| Journal of Water Process Engineering | 1,523 | medium | Enough OA records; likely needs ScienceDirect handling. |
| Water | 30,790 | medium | Many OA records; direct MDPI PDF request returned 403 in script, so needs browser-like or alternate retrieval handling. |
| Frontiers in Water | 1,089 | high | Frontiers PDF downloaded successfully. |
| npj Clean Water | 566 | high | Nature PDF downloaded successfully. |

Conclusion: The 1,000-article water corpus is feasible. The strongest download-friendly sources are HESS, Frontiers in Water, npj Clean Water, Water Resources Research, and RSC ESWRT. Elsevier and MDPI sources are usable but need more careful acquisition logic.

## Environmental Near-Neighbor Corpus

Target: 10 non-water environmental journals x 100 research articles = 1,000 articles.

Important exclusion: this group should not include water-specialized journals.

| Journal | Estimated OA articles, 2006-2026 | Download feasibility | Notes |
|---|---:|---|---|
| Frontiers in Environmental Science | 7,640 | high | PDF downloaded successfully. |
| Environmental Health Perspectives | 5,732 | medium-high | OA count is strong; sample DOI route needs extra handling. |
| Earth System Science Data | 2,217 | high | Copernicus-style OA source; likely stable. |
| Atmospheric Chemistry and Physics | 15,011 | high | Copernicus PDF downloaded successfully. |
| Biogeosciences | 6,336 | high | Copernicus PDF downloaded successfully. |
| Environmental Sciences Europe | 1,464 | high | SpringerOpen PDF downloaded successfully. |
| Sustainability | 102,388 | medium | Large OA source; MDPI direct PDF may need alternate handling. |
| Global Ecology and Conservation | 4,154 | medium | Elsevier source; metadata is strong but direct PDF may need handling. |
| Environmental Technology & Innovation | 2,674 | medium | Elsevier source; DOI links did not directly expose PDFs in the quick test. |
| Environment International | 6,124 | medium | Elsevier source; direct automated PDF retrieval failed in quick test despite strong OA counts. |

Conclusion: The 1,000-article environmental near-neighbor corpus is feasible if we prioritize OA-friendly journals and avoid water-specialized venues. For a first demo, use Frontiers, Copernicus, and SpringerOpen sources before adding Elsevier-heavy journals.

## General Academic Corpus

Target: 10 broad non-water, non-environment journals x 100 research articles = 1,000 articles.

Important exclusion: filter out articles whose primary topic is water, hydrology, wastewater, environmental pollution, ecology, or environmental science.

| Journal | Estimated OA articles, 2006-2026 | Download feasibility | Notes |
|---|---:|---|---|
| Scientific Reports | 285,760 | high | Nature PDF downloaded successfully. |
| PLOS ONE | 318,177 | high | PLOS PDF downloaded successfully. |
| Heliyon | 40,698 | medium | Large OA source; Elsevier handling may be needed. |
| PeerJ | 20,353 | high | OA-friendly source. |
| Royal Society Open Science | 6,943 | high | OA-friendly source. |
| Nature Communications | 83,637 | high | OA-friendly source. |
| IEEE Access | 106,133 | medium-high | OA source; PDF retrieval usually possible but needs IEEE handling. |
| Applied Sciences | 86,731 | medium | Large OA source; MDPI direct PDF may need alternate handling. |
| RSC Advances | 42,813 | high | RSC sample style is likely usable. |
| Engineering Reports | 1,784 | high | OA source with enough articles for 100-sample target. |

Conclusion: The general academic corpus is highly feasible in count terms. The main challenge is not quantity, but exclusion filtering so it does not accidentally include water/environment articles.

## AI Baseline Corpus

Target: about 1,000 passages.

Feasibility: high.

Recommended composition:

| Source | Target size | Notes |
|---|---:|---|
| public AI-written academic/scientific datasets | 300-500 for demo; up to 1,000 for full scale | Main baseline to avoid token-expensive generation. |
| user-provided complete AI manuscripts | as available | Most realistic for the intended revision task; can be analyzed as full manuscripts and split into section-level passages. |
| fixed-prompt AI passages | optional small supplement | Generate only if public baseline is too general or if water-topic calibration is needed. |

If a generated supplement is needed, use this structure:

- 5 manuscript sections: Abstract, Introduction, Methods, Results, Discussion
- 10-20 water-related prompt topics
- multiple models
- 3-5 generations per prompt/model/section cell, depending on budget

Every passage must record:

- model
- date
- prompt
- target section
- topic
- generation settings if available

## Text Acquisition Test Results

Sample PDF downloads were attempted into `artifacts/feasibility/sample-downloads/` only as a feasibility probe. The modeling stage should still prefer HTML, XML, JATS, or clean text where available.

| Source | Sample result |
|---|---|
| Hydrology and Earth System Sciences | success |
| Frontiers in Water | success |
| npj Clean Water | success |
| Environmental Science: Water Research & Technology | success |
| Water / MDPI | direct script request returned 403 |
| Water Supply / IWA | direct script request returned 403 |
| Frontiers in Environmental Science | success |
| Atmospheric Chemistry and Physics | success |
| Biogeosciences | success |
| Environmental Sciences Europe | success |
| Scientific Reports | success |
| PLOS ONE | success |
| Elsevier environmental samples | metadata available, but quick direct PDF retrieval failed or returned HTML/asset links |

Interpretation: Full-scale collection should use multiple retrieval routes:

- structured HTML/XML/JATS where available
- direct PDF URLs only as fallback
- publisher landing-page parsing where allowed
- Crossref/OpenAlex/Unpaywall metadata
- HTML full text where PDF is blocked but full text is accessible
- browser-assisted retrieval only for small validation samples, not mass scraping

## Approved Demo Corpus Recommendation

Before full scale, run this demo:

| Corpus group | Demo size | Suggested journals |
|---|---:|---|
| water | 500 articles | Water Resources Research, Journal of Hydrology, Advances in Water Resources, Water Research, Hydrology and Earth System Sciences |
| environmental near-neighbor | 500 articles | Environmental Science & Technology, Environment International, Environmental Research, Environmental Pollution, Journal of Environmental Management |
| general academic | 500 articles | Nature Communications, Science Advances, Proceedings of the National Academy of Sciences, eLife, Scientific Reports |
| AI baseline | 300-500 passages | fixed prompts across multiple models plus any user-provided AI drafts |

This demo is large enough to show whether the lexical signal exists, especially for:

- high-frequency words
- 2-grams and 3-grams
- obvious AI-over-water expressions
- water-over-AI missing phraseology
- section-specific differences

It may already be large enough for a strong internal lexical-calibration skill. For a publishable corpus study, the full-scale 1,000-article-per-group design remains preferable.

## Demo Download Feasibility by Selected Journal

| Corpus | Journal | Target articles | Estimated OA availability | Feasibility |
|---|---|---:|---:|---|
| water | Water Resources Research | 100 | 8,608 | high |
| water | Journal of Hydrology | 100 | 3,803 | medium |
| water | Advances in Water Resources | 100 | 1,107 | medium |
| water | Water Research | 100 | 3,659 | medium |
| water | Hydrology and Earth System Sciences | 100 | 5,409 | high |
| environmental | Environmental Science & Technology | 100 | 7,538 | medium |
| environmental | Environment International | 100 | 6,124 | medium |
| environmental | Environmental Research | 100 | 4,448 | medium |
| environmental | Environmental Pollution | 100 | 4,389 | medium |
| environmental | Journal of Environmental Management | 100 | 5,755 | medium |
| general | Nature Communications | 100 | 83,637 | high |
| general | Science Advances | 100 | 18,317 | high |
| general | Proceedings of the National Academy of Sciences | 100 | 71,939 | medium-high |
| general | eLife | 100 | 22,286 | high |
| general | Scientific Reports | 100 | 285,760 | high |

## Full-Scale Recommendation

The 1,000-article-per-human-group design should remain the target. However, it should be approved only after the demo passes these checks:

| Check | Pass condition |
|---|---|
| Download success | at least 80% of selected demo records yield usable full text or PDF |
| Text extraction | extracted text is readable and not mostly references, captions, or boilerplate |
| Section parsing | Abstract, Introduction, Methods, Results, and Discussion can be detected for most articles |
| Corpus separation | environmental and general groups do not contain water-specialized journals or water-topic articles |
| Feature extraction | unigram, bigram, trigram, keyness, and collocation scripts run successfully |
| Interpretability | top results contain plausible water-domain and AI-baseline contrasts |

## Feasibility Gate Decision

- decision: approve 500-article-per-human-group demo corpus first
- full-scale status: feasible but not yet approved for immediate execution
- recommended next step: build the selected 5-journal demo corpus and 300-500-passage AI baseline
- main risk: publisher-specific download restrictions and section parsing variability
- mitigation: start with OA-friendly publishers and use source-specific retrieval adapters
