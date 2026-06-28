from __future__ import annotations

import csv
import urllib.parse
from pathlib import Path

import requests


ROOT = Path(__file__).resolve().parents[2]
OUT = ROOT / "artifacts" / "corpus" / "ai_baseline_candidates.csv"

QUERIES = [
    "ai generated academic writing",
    "chatgpt academic writing",
    "llm generated scientific writing",
    "human ai generated text academic",
    "machine generated academic text",
]


def hf_search(query: str) -> list[dict]:
    url = "https://huggingface.co/api/datasets"
    response = requests.get(url, params={"search": query, "limit": 20, "full": "true"}, timeout=30)
    response.raise_for_status()
    return response.json()


def dataset_viewer_valid(dataset_id: str) -> tuple[bool, str]:
    try:
        response = requests.get(
            "https://datasets-server.huggingface.co/is-valid",
            params={"dataset": dataset_id},
            timeout=15,
        )
        if response.status_code != 200:
            return False, f"viewer_status_{response.status_code}"
        data = response.json()
        return bool(data.get("valid")), data.get("preview", "") if isinstance(data.get("preview"), str) else ""
    except Exception as exc:
        return False, str(exc)


def main() -> None:
    seen = set()
    rows = []
    for query in QUERIES:
        print(f"Searching HF datasets: {query}")
        for item in hf_search(query):
            dataset_id = item.get("id") or item.get("_id") or ""
            if not dataset_id or dataset_id in seen:
                continue
            seen.add(dataset_id)
            valid, note = dataset_viewer_valid(dataset_id)
            tags = item.get("tags") or []
            rows.append(
                {
                    "query": query,
                    "dataset_id": dataset_id,
                    "downloads": item.get("downloads", ""),
                    "likes": item.get("likes", ""),
                    "private": item.get("private", ""),
                    "viewer_valid": valid,
                    "viewer_note": note,
                    "tags": "; ".join(tags[:20]),
                    "url": f"https://huggingface.co/datasets/{urllib.parse.quote(dataset_id)}",
                    "candidate_notes": "",
                }
            )
    OUT.parent.mkdir(parents=True, exist_ok=True)
    with OUT.open("w", encoding="utf-8", newline="") as handle:
        fieldnames = ["query", "dataset_id", "downloads", "likes", "private", "viewer_valid", "viewer_note", "tags", "url", "candidate_notes"]
        writer = csv.DictWriter(handle, fieldnames=fieldnames)
        writer.writeheader()
        writer.writerows(rows)
    print(f"Wrote {len(rows)} candidates to {OUT}")


if __name__ == "__main__":
    main()

