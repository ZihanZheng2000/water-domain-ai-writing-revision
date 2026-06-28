from __future__ import annotations

import csv
import json
from pathlib import Path


ROOT = Path(__file__).resolve().parents[2]
IN_CSV = ROOT / "artifacts" / "validation" / "validation_passages_v1.csv"
OUT_CSV = ROOT / "artifacts" / "validation" / "validation_passages_curated.csv"
SUMMARY_JSON = ROOT / "artifacts" / "validation" / "validation_passages_curated_summary.json"


# Manual topic screening after automatic keyword retrieval. The retained set is
# intentionally small: each passage must be defensible as water, aquatic,
# hydro-environmental, or adjacent process writing.
KEEP_DECISIONS = {
    "VAL-001": "water-impact/spray formation in water-surface fluid mechanics",
    "VAL-002": "regional environmental monitoring passage with explicit water pollution pressure",
    "VAL-003": "aqueous hydration and water-water hydrogen bonding",
    "VAL-004": "turbid aquatic photometry and water-body optical measurements",
    "VAL-007": "water-drop motion on hydrophobic/hydrophilic surfaces",
    "VAL-008": "osmosis through a semi-permeable membrane",
    "VAL-011": "stratified fluid flow over topography",
    "VAL-016": "particle trapping in vortical flow, retained as adjacent fluid-process writing",
    "VAL-020": "fog detection for environmental and agricultural applications",
    "VAL-023": "extreme weather passage including floods and community/environmental risk",
}


def main() -> None:
    rows = list(csv.DictReader(IN_CSV.open("r", encoding="utf-8", newline="")))
    selected = []
    for row in rows:
        reason = KEEP_DECISIONS.get(row["validation_id"])
        if not reason:
            continue
        row["curation_status"] = "retained"
        row["curation_reason"] = reason
        row["generic_llm_revision"] = ""
        row["water_skill_revision"] = ""
        selected.append(row)

    for idx, row in enumerate(selected, start=1):
        row["curated_validation_id"] = f"CVAL-{idx:03d}"

    fieldnames = ["curated_validation_id"] + [name for name in selected[0].keys() if name != "curated_validation_id"]
    with OUT_CSV.open("w", encoding="utf-8", newline="") as handle:
        writer = csv.DictWriter(handle, fieldnames=fieldnames)
        writer.writeheader()
        writer.writerows(selected)

    summary = {
        "source_file": str(IN_CSV.relative_to(ROOT)),
        "output_file": str(OUT_CSV.relative_to(ROOT)),
        "source_passages": len(rows),
        "retained_passages": len(selected),
        "curation_rule": "Manual topic screening retained only public AI passages defensible as water, aquatic, hydro-environmental, or adjacent process writing.",
        "retained_ids": [row["validation_id"] for row in selected],
    }
    SUMMARY_JSON.write_text(json.dumps(summary, indent=2), encoding="utf-8")
    print(json.dumps(summary, indent=2))


if __name__ == "__main__":
    main()
