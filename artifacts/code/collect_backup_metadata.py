from __future__ import annotations

import csv
from pathlib import Path

from collect_metadata import collect_for_journal, write_csv
from corpus_config import BACKUP_JOURNALS


ROOT = Path(__file__).resolve().parents[2]
OUT_DIR = ROOT / "artifacts" / "corpus"
METADATA_CSV = OUT_DIR / "metadata.csv"
SOURCES_CSV = OUT_DIR / "sources.csv"
FAILURES_CSV = OUT_DIR / "metadata_failures.csv"


def read_existing(path: Path) -> list[dict]:
    if not path.exists():
        return []
    with path.open("r", encoding="utf-8", newline="") as handle:
        return list(csv.DictReader(handle))


def main() -> None:
    existing_rows = read_existing(METADATA_CSV)
    existing_ids = {row.get("openalex_id") for row in existing_rows}
    existing_sources = read_existing(SOURCES_CSV)
    existing_failures = read_existing(FAILURES_CSV)
    new_rows = []
    new_sources = []
    new_failures = []
    for spec in BACKUP_JOURNALS:
        print(f"Collecting backup {spec.corpus_subgroup}: {spec.journal}")
        rows, failures = collect_for_journal(spec)
        deduped = [row for row in rows if row.get("openalex_id") not in existing_ids]
        existing_ids.update(row.get("openalex_id") for row in deduped)
        print(f"  kept={len(deduped)} skipped={len(failures)} duplicates={len(rows)-len(deduped)}")
        new_rows.extend(deduped)
        new_failures.extend(failures)
        new_sources.append(
            {
                "corpus_group": spec.corpus_group,
                "corpus_subgroup": spec.corpus_subgroup,
                "journal": spec.journal,
                "openalex_source_id": spec.openalex_source_id,
                "issn_l": spec.issn_l,
                "target_articles": 100,
                "candidate_target": 400,
                "retrieval_note": spec.retrieval_note,
                "collected_articles": len(deduped),
            }
        )
    all_rows = existing_rows + new_rows
    all_sources = existing_sources + new_sources
    all_failures = existing_failures + new_failures
    write_csv(METADATA_CSV, all_rows, list(existing_rows[0].keys()) if existing_rows else None)
    write_csv(SOURCES_CSV, all_sources)
    write_csv(FAILURES_CSV, all_failures)
    print(f"Appended {len(new_rows)} backup metadata rows; metadata now has {len(all_rows)} rows")


if __name__ == "__main__":
    main()

