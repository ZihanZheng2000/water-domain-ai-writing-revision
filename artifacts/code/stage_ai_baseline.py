from __future__ import annotations

import csv
import json
import time
from pathlib import Path

import requests


ROOT = Path(__file__).resolve().parents[2]
OUT_DIR = ROOT / "artifacts" / "corpus" / "ai_baseline"
OUT_CSV = OUT_DIR / "cognisal_mdaigt_academic_sample.csv"

DATASET = "CogniSAL/MDAIGT"
CONFIG = "default"
SPLIT = "train_academic_articles"
TARGET_ROWS = 1100


def fetch_rows(offset: int, length: int = 100, retries: int = 4) -> dict:
    last_error = None
    for attempt in range(1, retries + 1):
        try:
            response = requests.get(
                "https://datasets-server.huggingface.co/rows",
                params={
                    "dataset": DATASET,
                    "config": CONFIG,
                    "split": SPLIT,
                    "offset": offset,
                    "length": length,
                },
                timeout=30,
            )
            response.raise_for_status()
            return response.json()
        except Exception as exc:
            last_error = exc
            time.sleep(2 * attempt)
    raise RuntimeError(f"Could not fetch rows at offset {offset}: {last_error}")


def main() -> None:
    OUT_DIR.mkdir(parents=True, exist_ok=True)
    staged = []
    offset = 0
    while len(staged) < TARGET_ROWS:
        data = fetch_rows(offset)
        rows = data.get("rows") or []
        if not rows:
            break
        for item in rows:
            row = item.get("row") or {}
            text = (row.get("text") or "").strip()
            if not text:
                continue
            staged.append(
                {
                    "dataset": DATASET,
                    "config": CONFIG,
                    "split": SPLIT,
                    "source_row_idx": item.get("row_idx", ""),
                    "source_id": row.get("id", ""),
                    "label": row.get("label", ""),
                    "text": text,
                    "ai_source_type": "public_dataset",
                    "ai_text_unit": "passage",
                    "notes": "Label semantics require dataset-card verification before final AI-only filtering.",
                }
            )
            if len(staged) >= TARGET_ROWS:
                break
        offset += len(rows)
        time.sleep(0.2)
    with OUT_CSV.open("w", encoding="utf-8", newline="") as handle:
        fieldnames = ["dataset", "config", "split", "source_row_idx", "source_id", "label", "ai_source_type", "ai_text_unit", "notes", "text"]
        writer = csv.DictWriter(handle, fieldnames=fieldnames)
        writer.writeheader()
        writer.writerows(staged)
    label_counts = {}
    for row in staged:
        label_counts[row["label"]] = label_counts.get(row["label"], 0) + 1
    (OUT_DIR / "cognisal_mdaigt_academic_sample_summary.json").write_text(
        json.dumps({"rows": len(staged), "label_counts": label_counts}, indent=2),
        encoding="utf-8",
    )
    print(f"Staged {len(staged)} rows to {OUT_CSV}")
    print(f"Label counts: {label_counts}")


if __name__ == "__main__":
    main()
