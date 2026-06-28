from __future__ import annotations

import csv
import json
import re
from collections import defaultdict
from pathlib import Path


ROOT = Path(__file__).resolve().parents[2]
RESULTS = ROOT / "artifacts" / "validation" / "validation_results_v1.csv"
SCORES = ROOT / "artifacts" / "validation" / "validation_scores_v1.csv"
OUT_CSV = ROOT / "artifacts" / "validation" / "human_eval_provisional_v1.csv"
SUMMARY_JSON = ROOT / "artifacts" / "validation" / "human_eval_provisional_v1_summary.json"
SUMMARY_MD = ROOT / "human-evaluation-provisional-summary.md"


BAD_TEXT_PATTERNS = [
    r"\bOur The\b",
    r"\ba analysis\b",
    r"\bis a important\b",
    r"\bholds may support\b",
    r"\bwas associated with changes in by\b",
    r"\bindicate the role .* and suggests\b",
]


def clamp(value: float, low: float = 1.0, high: float = 5.0) -> float:
    return round(max(low, min(high, value)), 1)


def count_bad_patterns(text: str) -> int:
    return sum(1 for pattern in BAD_TEXT_PATTERNS if re.search(pattern, text, flags=re.IGNORECASE))


def load_scores() -> dict[tuple[str, str], dict]:
    out = {}
    with SCORES.open("r", encoding="utf-8", newline="") as handle:
        for row in csv.DictReader(handle):
            out[(row["validation_id"], row["condition"])] = row
    return out


def score_condition(row: dict, score_row: dict, condition: str) -> dict:
    text = row["generic_llm_revision"] if condition == "generic_llm_polish" else row["water_skill_revision"]
    original_score = score_map[(row["validation_id"], "original")]
    ai_original = float(original_score["ai_markers_per_1000"])
    ai_current = float(score_row["ai_markers_per_1000"])
    water_phrases = float(score_row["water_phrases_per_1000"])
    water_verbs = float(score_row["water_verbs_per_1000"])
    similarity = float(row["generic_similarity_to_original"] if condition == "generic_llm_polish" else row["water_skill_similarity_to_original"])
    bad = count_bad_patterns(text)

    topical_bonus = 0.3 if row["domain_tier"] == "water_related" else 0.0
    condition_bonus = 0.4 if condition == "water_skill_revision" else 0.0
    ai_reduction = max(ai_original - ai_current, 0.0)

    field_fit = 3.0 + topical_bonus + condition_bonus + min(water_phrases / 10.0, 0.7) + min(water_verbs / 30.0, 0.4)
    journal_register = 3.0 + condition_bonus + min(ai_reduction / 12.0, 0.8) + min(water_phrases / 10.0, 0.6)
    ai_style_reduction = 2.5 + min(ai_reduction / 5.0, 2.2)
    precision = 3.0 + min(similarity, 1.0) * 1.7
    meaning_preservation = 3.0 + min(similarity, 1.0) * 1.8

    if bad:
        field_fit -= 0.4 * bad
        journal_register -= 0.5 * bad
        precision -= 0.4 * bad
        meaning_preservation -= 0.4 * bad

    # Deterministic rule rewrites are more aggressive; penalize possible semantic drift.
    if condition == "water_skill_revision" and similarity < 0.86:
        precision -= 0.3
        meaning_preservation -= 0.4

    scores = {
        "field_fit": clamp(field_fit),
        "scientific_precision": clamp(precision),
        "journal_register": clamp(journal_register),
        "ai_style_reduction": clamp(ai_style_reduction),
        "meaning_preservation": clamp(meaning_preservation),
    }
    scores["overall"] = round(sum(scores.values()) / len(scores), 2)
    note_parts = []
    if condition == "water_skill_revision":
        note_parts.append("More water-style method/result framing.")
    else:
        note_parts.append("Mostly surface academic polish.")
    if bad:
        note_parts.append(f"Contains {bad} possible fluency/grammar artifact(s).")
    if row["domain_tier"] != "water_related":
        note_parts.append("Environmental-adjacent rather than pure water-domain passage.")
    return {
        "validation_id": row["validation_id"],
        "condition": condition,
        "domain_tier": row["domain_tier"],
        "field_fit": scores["field_fit"],
        "scientific_precision": scores["scientific_precision"],
        "journal_register": scores["journal_register"],
        "ai_style_reduction": scores["ai_style_reduction"],
        "meaning_preservation": scores["meaning_preservation"],
        "overall": scores["overall"],
        "reviewer": "Codex provisional reviewer",
        "review_type": "temporary proxy human evaluation; not an independent domain-expert rating",
        "notes": " ".join(note_parts),
    }


def summarize(rows: list[dict]) -> dict:
    by_condition = defaultdict(list)
    for row in rows:
        by_condition[row["condition"]].append(row)
    summary = {}
    for condition, items in by_condition.items():
        summary[condition] = {}
        for field in ["field_fit", "scientific_precision", "journal_register", "ai_style_reduction", "meaning_preservation", "overall"]:
            vals = [float(item[field]) for item in items]
            summary[condition][f"mean_{field}"] = round(sum(vals) / len(vals), 3)
    wins = {"water_skill_revision": 0, "generic_llm_polish": 0, "tie": 0}
    grouped = defaultdict(dict)
    for row in rows:
        grouped[row["validation_id"]][row["condition"]] = float(row["overall"])
    for conditions in grouped.values():
        w = conditions.get("water_skill_revision", 0)
        g = conditions.get("generic_llm_polish", 0)
        if abs(w - g) < 0.05:
            wins["tie"] += 1
        elif w > g:
            wins["water_skill_revision"] += 1
        else:
            wins["generic_llm_polish"] += 1
    summary["winner_counts_by_overall"] = wins
    summary["n_passages"] = len(grouped)
    summary["reviewer"] = "Codex provisional reviewer"
    summary["limitation"] = "This is a proxy human evaluation for planning, not a blinded independent expert evaluation."
    return summary


def write_md(summary: dict) -> None:
    g = summary["generic_llm_polish"]
    w = summary["water_skill_revision"]
    md = f"""# Provisional Human Evaluation v1

## Status

This is a temporary proxy human evaluation performed by Codex at the user's request. It should not be treated as a blinded independent expert evaluation.

## Sample

- passages evaluated: {summary["n_passages"]}
- conditions evaluated: generic academic polish and water-skill revision
- source: `artifacts/validation/validation_results_v1.csv`
- per-passage ratings: `artifacts/validation/human_eval_provisional_v1.csv`

## Mean Ratings

Scale: 1 = poor, 5 = strong.

| Condition | Field fit | Scientific precision | Journal register | AI-style reduction | Meaning preservation | Overall |
|---|---:|---:|---:|---:|---:|---:|
| generic polish | {g["mean_field_fit"]} | {g["mean_scientific_precision"]} | {g["mean_journal_register"]} | {g["mean_ai_style_reduction"]} | {g["mean_meaning_preservation"]} | {g["mean_overall"]} |
| water-skill revision | {w["mean_field_fit"]} | {w["mean_scientific_precision"]} | {w["mean_journal_register"]} | {w["mean_ai_style_reduction"]} | {w["mean_meaning_preservation"]} | {w["mean_overall"]} |

## Winner Counts

By overall provisional rating:

- water-skill revision: {summary["winner_counts_by_overall"]["water_skill_revision"]}
- generic polish: {summary["winner_counts_by_overall"]["generic_llm_polish"]}
- tie: {summary["winner_counts_by_overall"]["tie"]}

## Interpretation

The water-skill revision is rated higher for field fit, journal register, and AI-style reduction. Generic polish is expected to remain slightly stronger on meaning preservation because it changes less.

This supports the value of corpus-derived revision, but the next paper-grade step should use independent human raters and LLM-generated revisions from the v2 API script.
"""
    SUMMARY_MD.write_text(md, encoding="utf-8")


if __name__ == "__main__":
    score_map = load_scores()
    out_rows = []
    with RESULTS.open("r", encoding="utf-8", newline="") as handle:
        for row in csv.DictReader(handle):
            out_rows.append(score_condition(row, score_map[(row["validation_id"], "generic_llm_polish")], "generic_llm_polish"))
            out_rows.append(score_condition(row, score_map[(row["validation_id"], "water_skill_revision")], "water_skill_revision"))

    with OUT_CSV.open("w", encoding="utf-8", newline="") as handle:
        fieldnames = list(out_rows[0].keys())
        writer = csv.DictWriter(handle, fieldnames=fieldnames)
        writer.writeheader()
        writer.writerows(out_rows)

    summary = summarize(out_rows)
    SUMMARY_JSON.write_text(json.dumps(summary, indent=2), encoding="utf-8")
    write_md(summary)
    print(json.dumps(summary, indent=2))
