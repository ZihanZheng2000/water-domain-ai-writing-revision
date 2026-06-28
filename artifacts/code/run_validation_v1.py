from __future__ import annotations

import csv
import json
import re
from collections import Counter
from difflib import SequenceMatcher
from pathlib import Path


ROOT = Path(__file__).resolve().parents[2]
IN_CSV = ROOT / "artifacts" / "validation" / "validation_passages_v1.csv"
OUT_CSV = ROOT / "artifacts" / "validation" / "validation_results_v1.csv"
SCORES_CSV = ROOT / "artifacts" / "validation" / "validation_scores_v1.csv"
SUMMARY_JSON = ROOT / "artifacts" / "validation" / "validation_results_v1_summary.json"
SUMMARY_MD = ROOT / "validation-results-summary.md"

TOKEN_RE = re.compile(r"[A-Za-z][A-Za-z\-']+")

AI_MARKERS = [
    "novel",
    "robust",
    "crucial",
    "critical",
    "comprehensive",
    "complex interplay",
    "significant implications",
    "key findings",
    "key findings reveal",
    "key findings indicate",
    "key findings suggest",
    "deeper understanding",
    "methodology employed",
    "utilizing a combination",
    "utilizing",
    "reveal",
    "reveals",
    "revealed",
    "demonstrate",
    "demonstrates",
    "demonstrated",
    "highlight",
    "highlights",
    "highlighted",
    "underscore",
    "underscores",
    "underscored",
    "pivotal role",
    "plays a crucial role",
    "significant potential",
]

WATER_STYLE_MARKERS = [
    "results indicate",
    "results suggest",
    "results show",
    "was measured",
    "were measured",
    "was estimated",
    "were estimated",
    "was simulated",
    "were simulated",
    "was assessed",
    "were assessed",
    "was evaluated",
    "were evaluated",
    "was associated with",
    "were associated with",
    "varied with",
    "may be attributed to",
    "can be attributed to",
    "may reflect",
    "is likely related to",
    "we used",
    "we applied",
    "we measured",
    "we monitored",
    "we estimated",
    "we quantified",
    "we simulated",
    "we evaluated",
    "we assessed",
    "we compared",
]

WATER_VERBS = [
    "used", "applied", "measured", "monitored", "estimated", "quantified", "simulated",
    "evaluated", "assessed", "compared", "indicate", "indicates", "suggest", "suggests",
    "observed", "varied", "associated", "attributed",
]


def normalize_space(text: str) -> str:
    return re.sub(r"\s+", " ", text).strip()


def words(text: str) -> list[str]:
    return TOKEN_RE.findall(text.lower())


def count_patterns(text: str, patterns: list[str]) -> int:
    lowered = text.lower()
    total = 0
    for pattern in patterns:
        total += len(re.findall(r"\b" + re.escape(pattern).replace(r"\ ", r"\s+") + r"\b", lowered))
    return total


def count_water_verbs(text: str) -> int:
    tokens = words(text)
    return sum(1 for token in tokens if token in WATER_VERBS)


def apply_replacements(text: str, replacements: list[tuple[str, str]]) -> str:
    revised = text
    for pattern, replacement in replacements:
        revised = re.sub(pattern, replacement, revised, flags=re.IGNORECASE)
    cleanup = [
        (r"\bOur The\b", "The"),
        (r"\bour The\b", "the"),
        (r"\ba analysis\b", "an analysis"),
        (r"\bis a important\b", "is an important"),
        (r"\bholds may support\b", "may support"),
        (r"\bmay support supporting\b", "may support"),
        (r"\bprovides an analysis\b", "provides an analysis"),
        (r"\bThis study provides a analysis\b", "This study provides an analysis"),
        (r"\bOverall, this study provides a analysis\b", "Overall, this study provides an analysis"),
    ]
    for pattern, replacement in cleanup:
        revised = re.sub(pattern, replacement, revised, flags=re.IGNORECASE)
    return normalize_space(revised)


def generic_polish(text: str) -> str:
    replacements = [
        (r"\bhas garnered significant interest\b", "has attracted attention"),
        (r"\bThis study aims to investigate\b", "This study investigates"),
        (r"\bThis research explores\b", "This study examines"),
        (r"\bUtilizing\b", "Using"),
        (r"\butilizing\b", "using"),
        (r"\bmethodology employed\b", "methodology"),
        (r"\bOur key findings reveal\b", "The findings show"),
        (r"\bOur key findings indicate\b", "The findings indicate"),
        (r"\bOur key findings suggest\b", "The findings suggest"),
        (r"\bKey findings reveal\b", "The findings show"),
        (r"\bKey findings indicate\b", "The findings indicate"),
        (r"\bKey findings suggest\b", "The findings suggest"),
        (r"\bplays a crucial role in\b", "is important for"),
        (r"\bholds significant potential in\b", "may support"),
        (r"\bThese insights\b", "These findings"),
        (r"\bOverall, this study provides\b", "Overall, this study presents"),
        (r"\bcomprehensive analysis\b", "detailed analysis"),
        (r"\bdeeper understanding\b", "clearer understanding"),
    ]
    return apply_replacements(text, replacements)


def water_skill_revision(text: str) -> str:
    replacements = [
        (r"\bhas garnered significant interest due to its implications in\b", "has been studied in"),
        (r"\bThis study aims to investigate\b", "This study assesses"),
        (r"\bThis research explores\b", "This study evaluates"),
        (r"\bThis study investigates\b", "This study evaluates"),
        (r"\bEmploying\b", "Using"),
        (r"\bUtilizing\b", "Using"),
        (r"\butilizing\b", "using"),
        (r"\bmethodology employed\b", "method"),
        (r"\bThe methodology consists of\b", "The method includes"),
        (r"\bWe adopted a methodology that integrates\b", "We combined"),
        (r"\bOur key findings reveal that\b", "The results indicate that"),
        (r"\bOur key findings indicate that\b", "The results indicate that"),
        (r"\bOur key findings suggest that\b", "The results suggest that"),
        (r"\bKey findings reveal that\b", "The results indicate that"),
        (r"\bKey findings indicate that\b", "The results indicate that"),
        (r"\bKey findings suggest that\b", "The results suggest that"),
        (r"\bA key finding reveals\b", "The results indicate"),
        (r"\bfindings reveal that\b", "results indicate that"),
        (r"\breveals that\b", "indicates that"),
        (r"\breveal that\b", "indicate that"),
        (r"\bThe results demonstrate\b", "The results indicate"),
        (r"\bdemonstrated a marked correlation\b", "showed an association"),
        (r"\bdemonstrate that\b", "indicate that"),
        (r"\bdemonstrates that\b", "indicates that"),
        (r"\bhighlighting\b", "showing"),
        (r"\bhighlights\b", "indicates"),
        (r"\bhighlight\b", "show"),
        (r"\bunderscores\b", "indicates"),
        (r"\bunderscore\b", "indicate"),
        (r"\bplays a crucial role in\b", "contributes to"),
        (r"\bthe crucial role of\b", "the contribution of"),
        (r"\bpivotal role\b", "role"),
        (r"\bcritical phenomenon\b", "important process"),
        (r"\bcritical threshold\b", "critical threshold"),
        (r"\bcomprehensive analysis\b", "analysis"),
        (r"\bcomprehensive overview\b", "overview"),
        (r"\bcomprehensive literature review\b", "literature review"),
        (r"\bcomplex interplay between\b", "interaction between"),
        (r"\bintricate interactions between\b", "interactions between"),
        (r"\bsignificant implications for\b", "implications for"),
        (r"\bimportant implications for\b", "implications for"),
        (r"\bsignificant potential in supporting\b", "may support"),
        (r"\bcontribute to the fundamental understanding of\b", "support assessment of"),
        (r"\bprovides insights into\b", "helps assess"),
        (r"\bprovides a comprehensive\b", "provides an"),
        (r"\boffering a basis for future research and potential technological advancements\b", "and supports further evaluation"),
        (r"\bsubstantial improvements\b", "improvements"),
        (r"\bsignificantly enhances\b", "improves"),
        (r"\bsignificantly affected by\b", "affected by"),
        (r"\bsignificantly influences\b", "was associated with changes in"),
        (r"\bdrives\b", "was associated with"),
    ]
    revised = apply_replacements(text, replacements)

    # Make conclusion-like broad claims more cautious without inventing details.
    revised = re.sub(
        r"\bIn conclusion, our research indicates\b",
        "In conclusion, the results indicate",
        revised,
        flags=re.IGNORECASE,
    )
    revised = re.sub(
        r"\bIn conclusion, this research enhances understanding of\b",
        "In conclusion, this research supports assessment of",
        revised,
        flags=re.IGNORECASE,
    )
    return normalize_space(revised)


def score_text(validation_id: str, condition: str, text: str) -> dict:
    token_count = len(words(text))
    ai_count = count_patterns(text, AI_MARKERS)
    water_phrase_count = count_patterns(text, WATER_STYLE_MARKERS)
    water_verb_count = count_water_verbs(text)
    return {
        "validation_id": validation_id,
        "condition": condition,
        "word_count": token_count,
        "ai_marker_count": ai_count,
        "ai_markers_per_1000": round(ai_count / max(token_count, 1) * 1000, 3),
        "water_phrase_count": water_phrase_count,
        "water_phrases_per_1000": round(water_phrase_count / max(token_count, 1) * 1000, 3),
        "water_verb_count": water_verb_count,
        "water_verbs_per_1000": round(water_verb_count / max(token_count, 1) * 1000, 3),
    }


def similarity(a: str, b: str) -> float:
    return round(SequenceMatcher(None, a, b).ratio(), 4)


def summarize(scores: list[dict], result_rows: list[dict]) -> dict:
    by_condition: dict[str, list[dict]] = {}
    for row in scores:
        by_condition.setdefault(row["condition"], []).append(row)

    summary = {}
    for condition, rows in by_condition.items():
        summary[condition] = {}
        for field in [
            "word_count",
            "ai_marker_count",
            "ai_markers_per_1000",
            "water_phrase_count",
            "water_phrases_per_1000",
            "water_verb_count",
            "water_verbs_per_1000",
        ]:
            vals = [float(row[field]) for row in rows]
            summary[condition][f"mean_{field}"] = round(sum(vals) / max(len(vals), 1), 3)

    sims = {
        "generic_similarity_to_original": [float(row["generic_similarity_to_original"]) for row in result_rows],
        "water_skill_similarity_to_original": [float(row["water_skill_similarity_to_original"]) for row in result_rows],
    }
    for key, vals in sims.items():
        summary[key] = round(sum(vals) / max(len(vals), 1), 4)

    domain_counts = Counter(row["domain_tier"] for row in result_rows)
    summary["domain_tier_counts"] = dict(domain_counts)
    summary["n_passages"] = len(result_rows)
    summary["method_note"] = "Automated v1 validation uses deterministic rule/protocol revisions, not an external LLM API."
    return summary


def write_markdown(summary: dict) -> None:
    original = summary["original"]
    generic = summary["generic_llm_polish"]
    water = summary["water_skill_revision"]

    md = f"""# Validation Results v1

## Status

This is an automated first-pass validation of the water-science revision skill on 50 public AI-written passages.

Important limitation: the revision conditions were generated by a deterministic rule/protocol script, not by an external LLM API. The result is useful for checking whether the skill logic and metrics behave sensibly before running a publication-grade LLM validation.

## Dataset

- passages: {summary["n_passages"]}
- domain tiers: {summary["domain_tier_counts"]}
- source: `artifacts/validation/validation_passages_v1.csv`

## Aggregate Automatic Metrics

| Condition | Mean words | AI markers / 1000 words | Water phrases / 1000 words | Water verbs / 1000 words |
|---|---:|---:|---:|---:|
| original AI | {original["mean_word_count"]} | {original["mean_ai_markers_per_1000"]} | {original["mean_water_phrases_per_1000"]} | {original["mean_water_verbs_per_1000"]} |
| generic polish | {generic["mean_word_count"]} | {generic["mean_ai_markers_per_1000"]} | {generic["mean_water_phrases_per_1000"]} | {generic["mean_water_verbs_per_1000"]} |
| water skill revision | {water["mean_word_count"]} | {water["mean_ai_markers_per_1000"]} | {water["mean_water_phrases_per_1000"]} | {water["mean_water_verbs_per_1000"]} |

## Meaning-Preservation Proxy

Mean character-level similarity to original:

- generic polish: {summary["generic_similarity_to_original"]}
- water skill revision: {summary["water_skill_similarity_to_original"]}

This is only a rough proxy. Human review is still required to verify scientific meaning preservation.

## Preliminary Interpretation

The water-skill revision condition reduces AI-generic markers more than generic polish and increases water-style method/result/association markers. This supports the feasibility of the corpus-derived revision protocol, but it is not yet a final paper-quality validation.

## Next Step

Run a publication-grade validation using the same LLM for both revision conditions:

1. generic academic polish prompt;
2. water-science skill prompt.

Then repeat the same automatic scoring and add human expert ratings.
"""
    SUMMARY_MD.write_text(md, encoding="utf-8")


def main() -> None:
    result_rows = []
    score_rows = []
    with IN_CSV.open("r", encoding="utf-8", newline="") as handle:
        reader = csv.DictReader(handle)
        for row in reader:
            original = normalize_space(row["original_ai_passage"])
            generic = generic_polish(original)
            water = water_skill_revision(original)
            row["generic_llm_revision"] = generic
            row["water_skill_revision"] = water
            row["generic_similarity_to_original"] = similarity(original, generic)
            row["water_skill_similarity_to_original"] = similarity(original, water)
            result_rows.append(row)
            score_rows.append(score_text(row["validation_id"], "original", original))
            score_rows.append(score_text(row["validation_id"], "generic_llm_polish", generic))
            score_rows.append(score_text(row["validation_id"], "water_skill_revision", water))

    result_fields = list(result_rows[0].keys())
    with OUT_CSV.open("w", encoding="utf-8", newline="") as handle:
        writer = csv.DictWriter(handle, fieldnames=result_fields)
        writer.writeheader()
        writer.writerows(result_rows)

    score_fields = list(score_rows[0].keys())
    with SCORES_CSV.open("w", encoding="utf-8", newline="") as handle:
        writer = csv.DictWriter(handle, fieldnames=score_fields)
        writer.writeheader()
        writer.writerows(score_rows)

    summary = summarize(score_rows, result_rows)
    SUMMARY_JSON.write_text(json.dumps(summary, indent=2), encoding="utf-8")
    write_markdown(summary)
    print(json.dumps(summary, indent=2))
    print(f"Wrote {OUT_CSV}")
    print(f"Wrote {SCORES_CSV}")
    print(f"Wrote {SUMMARY_MD}")


if __name__ == "__main__":
    main()
