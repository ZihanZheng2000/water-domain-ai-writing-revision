# Data Boundary

This repository is organized so that the public GitHub version can include code, derived summaries, validation tables, figures, notes, and manuscript deliverables without bundling large or potentially restricted source texts.

## Included By Default

- `artifacts/code/`: scripts used for metadata collection, corpus processing, validation, scoring, and figure generation.
- `artifacts/tables/`: derived frequency, phrase, keyness, and writing-oriented tables.
- `artifacts/figures/`: generated SVG figures.
- `artifacts/validation/`: validation passages, scores, run summaries, and prompt templates.
- `artifacts/corpus/*.csv`: metadata manifests and collection logs.
- `packages/`, `deliverables/`, and `notes/`: workflow handoffs, manuscript drafts, and research notes.

## Excluded From Git

The `.gitignore` excludes local raw or heavy materials:

- `artifacts/corpus/text/`
- `artifacts/corpus/sections/`
- `artifacts/corpus/metadata_raw/`
- `artifacts/corpus/raw/`
- `artifacts/corpus/probe_samples/`
- `artifacts/feasibility/sample-downloads/`
- Python caches and local environment files.

These files may remain on the local machine for audit and reruns, but they should be reviewed for size, licensing, and redistribution rights before any public release.

## Rebuilding Local Artifacts

The scripts in `artifacts/code/` use paths relative to the repository root. If excluded raw corpora are absent, scripts that depend on full text will need to rerun the collection and section-building steps before downstream lexical analysis.
