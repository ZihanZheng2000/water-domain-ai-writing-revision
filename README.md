# Corpus-Calibrated Revision of AI-Written Water-Science Manuscripts

This repository contains a demo-scale research workflow for revising AI-written water-science manuscripts through corpus-calibrated lexical and phraseological evidence.

The central use case is:

> Given an AI-written water science manuscript, identify expressions that sound generally academic or AI-like but do not match common water-domain journal usage, then revise them using corpus-derived lexical evidence.

The project is not a general AI detector and not a full-paper writing system. It is a transparent revision workflow for aligning wording with water-science journal conventions while preserving scientific meaning.

## Auto-Research Application

This project was developed using the [Human–AI Collaborative Science Framework](https://github.com/ZihanZheng2000/human-ai-collaborative-science-framework). The retained research packages illustrate a staged, human-gated workflow from question formulation to computational analysis, reporting and review.

- **Planning:** define the corpus-calibration question, comparison groups and feasibility constraints ([planning package](packages/planning-package.md)).
- **Execution and iteration:** collect and process corpus texts, compute lexical statistics, and redirect the analysis from noun-heavy keyness toward writing-oriented verbs, modifiers and phrase patterns ([modeling package](packages/modeling-package.md)).
- **Reporting and review:** construct a reusable revision skill, run preliminary passage-level validation, produce a manuscript and figures, and document citation corrections and evaluation limitations ([reporting](packages/reporting-package.md), [reviewing](packages/reviewing-package.md)).

The packages record stage decisions and concrete revisions. They are evidence of a research workflow, not a complete original tool-call transcript. Independent expert validation remains pending.

## Repository Structure

```text
.
├── README.md
├── DATA.md
├── requirements.txt
├── packages/          # approved workflow handoffs
├── deliverables/      # manuscript drafts, reusable skill, final reader-facing outputs
├── notes/             # planning notes, literature review, corpus protocol, method notes
├── artifacts/
│   ├── code/          # reproducible scripts
│   ├── corpus/        # metadata and local corpus outputs
│   ├── figures/       # generated figures
│   ├── input/         # user draft, venue guidelines, author notes
│   ├── logs/          # run and result summaries
│   ├── tables/        # frequency, keyness, phrase, and validation tables
│   └── validation/    # validation sets, scores, summaries, prompts
└── archive/           # reserved for superseded materials
```

Large raw full-text corpora, section dumps, downloaded PDFs, Python caches, and local environment files are excluded from Git by `.gitignore`. The local files can remain in place for reproducibility, but the public repository should stay readable and lightweight.

## Key Outputs

- [Manuscript draft](deliverables/manuscript-draft.md)
- [Revised manuscript placeholder](deliverables/manuscript-revised.md)
- [Water-science revision skill](deliverables/water-science-revision-skill.md)
- [Lexical calibration skill card](deliverables/lexical-calibration-skill-card.md)
- [Publication figures](artifacts/figures/publication/)
- [Main lexical tables](artifacts/tables/)
- [Validation summaries and scores](artifacts/validation/)

## Workflow Packages

The `packages/` folder contains the major handoffs from the exploratory workflow:

- [Planning package](packages/planning-package.md)
- [Modeling package](packages/modeling-package.md)
- [Reporting package](packages/reporting-package.md)
- [Reviewing package](packages/reviewing-package.md)

Supporting research notes are in `notes/`, including the corpus protocol, literature review, feasibility analysis, final experiment plan, and skill-construction method.

## Reproducing Analyses

Python scripts live in `artifacts/code/` and assume they are run from the repository root or from their current location. Most scripts use only the Python standard library; metadata and download scripts also require `requests`.

Install the small dependency set:

```bash
python -m pip install -r requirements.txt
```

Common entry points:

```bash
python artifacts/code/run_lexical_model.py
python artifacts/code/run_writing_oriented_model.py
python artifacts/code/run_validation_v1.py
python artifacts/code/make_publication_figures.py
```

Some collection scripts contact external services or journal pages. Check `artifacts/code/corpus_config.py` before running large collection jobs.

## Data And Publication Notes

This project contains derived tables and figures that are suitable for sharing. Raw downloaded article text and sample PDFs should not be committed unless their licenses and redistribution rights have been checked. See [DATA.md](DATA.md) for the public-data boundary used by this cleanup.

Before making the repository public, add a license file that matches how you want others to reuse the code, tables, manuscript text, and figures.
