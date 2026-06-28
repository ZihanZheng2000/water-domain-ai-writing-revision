from __future__ import annotations

import csv
import math
import re
from collections import Counter, defaultdict
from pathlib import Path


ROOT = Path(__file__).resolve().parents[2]
MANIFEST = ROOT / "artifacts" / "corpus" / "section_manifest.csv"
OUT_DIR = ROOT / "artifacts" / "tables" / "writing_oriented"
REPORT = ROOT / "writing-oriented-results-summary.md"

TOKEN_RE = re.compile(r"[a-z][a-z\-]{2,}")

TOPIC_NOUN_BLOCKLIST = {
    "water", "runoff", "catchment", "groundwater", "effluent", "desalination", "toilet", "handwashing",
    "defecation", "river", "lake", "watershed", "basin", "aquifer", "precipitation", "rainfall", "streamflow",
    "discharge", "contaminant", "contaminants", "pollutant", "pollutants", "phosphorus", "nitrogen", "nitrate",
    "orthophosphate", "carbon", "methane", "sediment", "soil", "treatment", "wastewater", "drinking",
    "swat", "wqi", "lisflood", "nwm", "pbias", "titicaca", "piped", "post-wildfire", "solar-powered",
}

AI_TOPIC_BLOCKLIST = {
    "galaxy", "galaxies", "stellar", "star", "stars", "black", "hole", "holes", "telescope", "quantum",
    "quasar", "cosmic", "cosmological", "interstellar", "milky", "astronomy", "astrophysical", "planet",
    "planets", "planetary", "universe", "gravitational", "neutron", "hubble", "magnetic",
}

VERBS = {
    "indicate", "indicates", "indicated", "suggest", "suggests", "suggested", "show", "shows", "shown",
    "demonstrate", "demonstrates", "demonstrated", "reveal", "reveals", "revealed", "highlight", "highlights",
    "highlighted", "underscore", "underscores", "underscored", "provide", "provides", "provided",
    "offer", "offers", "offered", "improve", "improves", "improved", "enhance", "enhances", "enhanced",
    "facilitate", "facilitates", "facilitated", "enable", "enables", "enabled", "support", "supports",
    "supported", "assess", "assesses", "assessed", "evaluate", "evaluates", "evaluated", "estimate",
    "estimates", "estimated", "quantify", "quantifies", "quantified", "characterize", "characterizes",
    "characterized", "identify", "identifies", "identified", "examine", "examines", "examined",
    "investigate", "investigates", "investigated", "compare", "compares", "compared", "monitor", "monitors",
    "monitored", "measure", "measures", "measured", "simulate", "simulates", "simulated", "predict",
    "predicts", "predicted", "attribute", "attributes", "attributed", "associate", "associates",
    "associated", "correlate", "correlates", "correlated", "vary", "varies", "varied", "increase",
    "increases", "increased", "decrease", "decreases", "decreased", "reduce", "reduces", "reduced",
}

DESCRIPTIVE_ADJECTIVES = {
    "significant", "substantial", "marked", "pronounced", "elevated", "reduced", "increased", "higher",
    "lower", "greater", "smaller", "variable", "seasonal", "spatial", "temporal", "long-term", "short-term",
    "annual", "monthly", "regional", "local", "observed", "simulated", "measured", "estimated", "dissolved",
    "treated", "untreated", "urban", "rural", "agricultural", "hydrological", "hydrologic", "robust",
    "comprehensive", "novel", "critical", "crucial", "complex", "effective", "efficient", "sustainable",
    "important", "notable", "potential", "likely", "uncertain", "consistent", "limited",
}

HEDGES_BOOSTERS = {
    "may", "might", "could", "likely", "possibly", "potentially", "appears", "appear", "suggests",
    "indicates", "approximately", "generally", "relatively", "substantially", "significantly", "clearly",
    "strongly", "robustly", "notably", "importantly",
}

PHRASE_PATTERNS = {
    "evidence_frames": [
        r"\bresults (?:show|showed|indicate|indicated|suggest|suggested|demonstrate|demonstrated)\b",
        r"\bfindings (?:show|showed|indicate|indicated|suggest|suggested|reveal|revealed)\b",
        r"\bour results (?:show|showed|indicate|indicated|suggest|suggested)\b",
        r"\bthis study (?:shows|showed|demonstrates|demonstrated|suggests|suggested|indicates|indicated)\b",
    ],
    "method_frames": [
        r"\bwe (?:used|applied|evaluated|assessed|estimated|quantified|measured|monitored|simulated|compared)\b",
        r"\bwas (?:used|applied|estimated|measured|calculated|evaluated|assessed)\b",
        r"\bwere (?:used|applied|estimated|measured|calculated|evaluated|assessed)\b",
    ],
    "association_frames": [
        r"\bwas associated with\b",
        r"\bwere associated with\b",
        r"\bwas correlated with\b",
        r"\bwere correlated with\b",
        r"\bcan be attributed to\b",
        r"\bmay be attributed to\b",
    ],
    "ai_generic_frames": [
        r"\bkey findings (?:indicate|reveal|include|suggest)\b",
        r"\bconclusion (?:highlights|provides|emphasizes)\b",
        r"\bdeeper understanding\b",
        r"\bsignificant implications\b",
        r"\bmethodology employed\b",
        r"\butilizing (?:a )?combination\b",
        r"\bplays a crucial role\b",
        r"\bcritical role\b",
        r"\brobust framework\b",
        r"\bcomplex interplay\b",
    ],
}


def tokenize(text: str) -> list[str]:
    return [t.strip("-").lower() for t in TOKEN_RE.findall(text.lower())]


def group_for(row: dict) -> str:
    sub = row["corpus_subgroup"]
    if sub == "water":
        return "water"
    if sub == "environmental_near_neighbor":
        return "environmental"
    if sub == "general_academic":
        return "general"
    if sub == "ai_baseline":
        return "ai_machine"
    return sub


def load_rows() -> list[dict]:
    with MANIFEST.open("r", encoding="utf-8", newline="") as handle:
        return list(csv.DictReader(handle))


def norm_count(count: int, total: int) -> float:
    return round(count / max(total, 1) * 1_000_000, 3)


def log_ratio(a: int, a_total: int, b: int, b_total: int) -> float:
    return round(math.log((a + 0.5) / (a_total + 1) / ((b + 0.5) / (b_total + 1))), 5)


def write_csv(path: Path, rows: list[dict], fields: list[str]) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    with path.open("w", encoding="utf-8", newline="") as handle:
        writer = csv.DictWriter(handle, fieldnames=fields)
        writer.writeheader()
        writer.writerows(rows)


def count_phrase_patterns(text: str) -> Counter:
    lowered = text.lower()
    counts = Counter()
    for category, patterns in PHRASE_PATTERNS.items():
        for pattern in patterns:
            counts[(category, pattern)] += len(re.findall(pattern, lowered))
    return counts


def main() -> None:
    rows = load_rows()
    token_totals = Counter()
    verb_counts = defaultdict(Counter)
    adjective_counts = defaultdict(Counter)
    hedge_counts = defaultdict(Counter)
    phrase_counts = defaultdict(Counter)
    doc_freq = defaultdict(lambda: defaultdict(Counter))

    for row in rows:
        path = ROOT / row["text_path"]
        text = path.read_text(encoding="utf-8", errors="ignore")
        group = group_for(row)
        tokens = tokenize(text)
        token_totals[group] += len(tokens)
        token_set = set(tokens)
        for token in tokens:
            if token in TOPIC_NOUN_BLOCKLIST or token in AI_TOPIC_BLOCKLIST:
                continue
            if token in VERBS:
                verb_counts[group][token] += 1
            if token in DESCRIPTIVE_ADJECTIVES:
                adjective_counts[group][token] += 1
            if token in HEDGES_BOOSTERS:
                hedge_counts[group][token] += 1
        for token in token_set:
            if token in VERBS:
                doc_freq["verbs"][group][token] += 1
            if token in DESCRIPTIVE_ADJECTIVES:
                doc_freq["adjectives"][group][token] += 1
            if token in HEDGES_BOOSTERS:
                doc_freq["hedges"][group][token] += 1
        phrase_counts[group].update(count_phrase_patterns(text))

    def contrast_rows(counter_by_group, category: str, ref_groups: list[str]) -> list[dict]:
        water = counter_by_group["water"]
        ref = Counter()
        ref_total = 0
        for group in ref_groups:
            ref.update(counter_by_group[group])
            ref_total += token_totals[group]
        out = []
        for term in set(water) | set(ref):
            if water[term] + ref[term] < 5:
                continue
            out.append({
                "category": category,
                "term": term,
                "water_count": water[term],
                "reference_count": ref[term],
                "water_per_million": norm_count(water[term], token_totals["water"]),
                "reference_per_million": norm_count(ref[term], ref_total),
                "log_ratio_water_over_ref": log_ratio(water[term], token_totals["water"], ref[term], ref_total),
                "water_doc_freq": doc_freq[category]["water"][term],
            })
        return sorted(out, key=lambda r: r["log_ratio_water_over_ref"], reverse=True)

    write_csv(OUT_DIR / "writing_verbs_water_vs_controls.csv", contrast_rows(verb_counts, "verbs", ["environmental", "general"]), ["category","term","water_count","reference_count","water_per_million","reference_per_million","log_ratio_water_over_ref","water_doc_freq"])
    write_csv(OUT_DIR / "descriptive_adjectives_water_vs_controls.csv", contrast_rows(adjective_counts, "adjectives", ["environmental", "general"]), ["category","term","water_count","reference_count","water_per_million","reference_per_million","log_ratio_water_over_ref","water_doc_freq"])
    write_csv(OUT_DIR / "hedges_boosters_water_vs_controls.csv", contrast_rows(hedge_counts, "hedges", ["environmental", "general"]), ["category","term","water_count","reference_count","water_per_million","reference_per_million","log_ratio_water_over_ref","water_doc_freq"])

    phrase_rows = []
    for group, counts in phrase_counts.items():
        for (category, pattern), count in counts.items():
            phrase_rows.append({
                "group": group,
                "category": category,
                "pattern": pattern,
                "count": count,
                "per_million": norm_count(count, token_totals[group]),
            })
    write_csv(OUT_DIR / "writing_phrase_patterns_by_group.csv", phrase_rows, ["group","category","pattern","count","per_million"])

    ai_rows = []
    for category in ["verbs", "adjectives", "hedges"]:
        counter = {"verbs": verb_counts, "adjectives": adjective_counts, "hedges": hedge_counts}[category]
        ai = counter["ai_machine"]
        water = counter["water"]
        for term in set(ai) | set(water):
            if ai[term] + water[term] < 5:
                continue
            ai_rows.append({
                "category": category,
                "term": term,
                "ai_count": ai[term],
                "water_count": water[term],
                "ai_per_million": norm_count(ai[term], token_totals["ai_machine"]),
                "water_per_million": norm_count(water[term], token_totals["water"]),
                "log_ratio_ai_over_water": log_ratio(ai[term], token_totals["ai_machine"], water[term], token_totals["water"]),
            })
    write_csv(OUT_DIR / "ai_vs_water_writing_markers.csv", sorted(ai_rows, key=lambda r: r["log_ratio_ai_over_water"], reverse=True), ["category","term","ai_count","water_count","ai_per_million","water_per_million","log_ratio_ai_over_water"])

    REPORT.write_text(
        "# Writing-Oriented Lexical Results\n\n"
        "This revised analysis intentionally excludes most topic nouns and focuses on writing-useful verbs, descriptive adjectives, hedges/boosters, and reusable phrase frames.\n\n"
        "Generated tables are in `artifacts/tables/writing_oriented/`.\n\n"
        "Key point: these tables are more suitable for skill construction than the earlier raw keyness noun lists.\n",
        encoding="utf-8",
    )
    print(f"Wrote writing-oriented tables to {OUT_DIR}")


if __name__ == "__main__":
    main()

