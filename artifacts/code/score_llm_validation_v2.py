from __future__ import annotations

import csv
import json
import os
import re
from difflib import SequenceMatcher
from pathlib import Path


ROOT = Path(__file__).resolve().parents[2]
IN_CSV = Path(os.environ.get("VALIDATION_RESULTS_INPUT", ROOT / "artifacts" / "validation" / "validation_results_v2_llm.csv"))
SCORES_CSV = Path(os.environ.get("VALIDATION_SCORES_OUTPUT", IN_CSV.with_name(f"{IN_CSV.stem}_scores.csv")))
SUMMARY_JSON = Path(os.environ.get("VALIDATION_SUMMARY_OUTPUT", IN_CSV.with_name(f"{IN_CSV.stem}_summary.json")))
SUMMARY_MD = Path(os.environ.get("VALIDATION_SUMMARY_MD", ROOT / f"{IN_CSV.stem}-summary.md"))
if not IN_CSV.is_absolute():
    IN_CSV = ROOT / IN_CSV
if not SCORES_CSV.is_absolute():
    SCORES_CSV = ROOT / SCORES_CSV
if not SUMMARY_JSON.is_absolute():
    SUMMARY_JSON = ROOT / SUMMARY_JSON
if not SUMMARY_MD.is_absolute():
    SUMMARY_MD = ROOT / SUMMARY_MD

TOKEN_RE = re.compile(r"[A-Za-z][A-Za-z\-']+")

AI_MARKERS = [
    "novel", "robust", "crucial", "critical", "comprehensive", "complex interplay",
    "significant implications", "key findings", "key findings reveal", "key findings indicate",
    "key findings suggest", "deeper understanding", "methodology employed", "utilizing a combination",
    "utilizing", "reveal", "reveals", "revealed", "demonstrate", "demonstrates", "demonstrated",
    "highlight", "highlights", "highlighted", "underscore", "underscores", "underscored",
    "pivotal role", "plays a crucial role", "significant potential",
]

WATER_STYLE_MARKERS = [
    "results indicate", "results suggest", "results show", "was measured", "were measured",
    "was estimated", "were estimated", "was simulated", "were simulated", "was assessed",
    "were assessed", "was evaluated", "were evaluated", "was associated with",
    "were associated with", "varied with", "may be attributed to", "can be attributed to",
    "may reflect", "is likely related to", "we used", "we applied", "we measured",
    "we monitored", "we estimated", "we quantified", "we simulated", "we evaluated",
    "we assessed", "we compared",
]

WATER_VERBS = {
    "used", "applied", "measured", "monitored", "estimated", "quantified", "simulated",
    "evaluated", "assessed", "compared", "indicate", "indicates", "suggest", "suggests",
    "observed", "varied", "associated", "attributed",
}


def words(text: str) -> list[str]:
    return TOKEN_RE.findall(text.lower())


def count_patterns(text: str, patterns: list[str]) -> int:
    lowered = text.lower()
    total = 0
    for pattern in patterns:
        total += len(re.findall(r"\b" + re.escape(pattern).replace(r"\ ", r"\s+") + r"\b", lowered))
    return total


def score_text(validation_id: str, condition: str, text: str) -> dict:
    token_count = len(words(text))
    water_verbs = sum(1 for token in words(text) if token in WATER_VERBS)
    ai_markers = count_patterns(text, AI_MARKERS)
    water_phrases = count_patterns(text, WATER_STYLE_MARKERS)
    return {
        "validation_id": validation_id,
        "condition": condition,
        "word_count": token_count,
        "ai_marker_count": ai_markers,
        "ai_markers_per_1000": round(ai_markers / max(token_count, 1) * 1000, 3),
        "water_phrase_count": water_phrases,
        "water_phrases_per_1000": round(water_phrases / max(token_count, 1) * 1000, 3),
        "water_verb_count": water_verbs,
        "water_verbs_per_1000": round(water_verbs / max(token_count, 1) * 1000, 3),
    }


def similarity(a: str, b: str) -> float:
    return round(SequenceMatcher(None, a, b).ratio(), 4)


def mean(rows: list[dict], field: str) -> float:
    vals = [float(row[field]) for row in rows]
    return round(sum(vals) / max(len(vals), 1), 3)


def main() -> None:
    with IN_CSV.open("r", encoding="utf-8", newline="") as handle:
        result_rows = list(csv.DictReader(handle))

    score_rows = []
    for row in result_rows:
        original = row["original_ai_passage"]
        generic = row["generic_llm_revision"]
        water = row["water_skill_revision"]
        row["generic_similarity_to_original"] = similarity(original, generic)
        row["water_skill_similarity_to_original"] = similarity(original, water)
        score_rows.extend([
            score_text(row["validation_id"], "original", original),
            score_text(row["validation_id"], "generic_llm_polish", generic),
            score_text(row["validation_id"], "water_skill_revision", water),
        ])

    with SCORES_CSV.open("w", encoding="utf-8", newline="") as handle:
        writer = csv.DictWriter(handle, fieldnames=list(score_rows[0].keys()))
        writer.writeheader()
        writer.writerows(score_rows)

    by_condition: dict[str, list[dict]] = {}
    for row in score_rows:
        by_condition.setdefault(row["condition"], []).append(row)
    summary = {}
    for condition, rows in by_condition.items():
        summary[condition] = {
            "mean_word_count": mean(rows, "word_count"),
            "mean_ai_markers_per_1000": mean(rows, "ai_markers_per_1000"),
            "mean_water_phrases_per_1000": mean(rows, "water_phrases_per_1000"),
            "mean_water_verbs_per_1000": mean(rows, "water_verbs_per_1000"),
        }
    summary["generic_similarity_to_original"] = round(sum(float(r["generic_similarity_to_original"]) for r in result_rows) / len(result_rows), 4)
    summary["water_skill_similarity_to_original"] = round(sum(float(r["water_skill_similarity_to_original"]) for r in result_rows) / len(result_rows), 4)
    summary["n_passages"] = len(result_rows)
    summary["method_note"] = "Formal LLM validation using the same model for generic polish and water-skill prompt revision."
    SUMMARY_JSON.write_text(json.dumps(summary, indent=2), encoding="utf-8")

    md = f"""# Validation Results v2: Formal LLM Prompt Validation

## Dataset

- passages: {summary["n_passages"]}
- source: `{IN_CSV.relative_to(ROOT)}`

## Aggregate Automatic Metrics

| Condition | Mean words | AI markers / 1000 words | Water phrases / 1000 words | Water verbs / 1000 words |
|---|---:|---:|---:|---:|
| original AI | {summary["original"]["mean_word_count"]} | {summary["original"]["mean_ai_markers_per_1000"]} | {summary["original"]["mean_water_phrases_per_1000"]} | {summary["original"]["mean_water_verbs_per_1000"]} |
| generic LLM polish | {summary["generic_llm_polish"]["mean_word_count"]} | {summary["generic_llm_polish"]["mean_ai_markers_per_1000"]} | {summary["generic_llm_polish"]["mean_water_phrases_per_1000"]} | {summary["generic_llm_polish"]["mean_water_verbs_per_1000"]} |
| water-skill LLM revision | {summary["water_skill_revision"]["mean_word_count"]} | {summary["water_skill_revision"]["mean_ai_markers_per_1000"]} | {summary["water_skill_revision"]["mean_water_phrases_per_1000"]} | {summary["water_skill_revision"]["mean_water_verbs_per_1000"]} |

## Similarity to Original

- generic LLM polish: {summary["generic_similarity_to_original"]}
- water-skill LLM revision: {summary["water_skill_similarity_to_original"]}
"""
    SUMMARY_MD.write_text(md, encoding="utf-8")
    print(json.dumps(summary, indent=2))


if __name__ == "__main__":
    main()
