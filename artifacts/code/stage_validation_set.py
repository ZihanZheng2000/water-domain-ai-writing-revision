from __future__ import annotations

import csv
import json
import re
from pathlib import Path


ROOT = Path(__file__).resolve().parents[2]
AI_BASELINE = ROOT / "artifacts" / "corpus" / "ai_baseline" / "cognisal_mdaigt_academic_sample.csv"
OUT_DIR = ROOT / "artifacts" / "validation"
OUT_CSV = OUT_DIR / "validation_passages_v1.csv"
SUMMARY_JSON = OUT_DIR / "validation_passages_v1_summary.json"

TARGET_PASSAGES = 50
MIN_WORDS = 80
MAX_WORDS = 260

WATER_KEYWORDS = {
    "water", "watershed", "catchment", "hydrology", "hydrological", "hydrologic", "river", "stream",
    "streamflow", "runoff", "groundwater", "aquifer", "lake", "reservoir", "precipitation", "rainfall",
    "flood", "drought", "irrigation", "wastewater", "drinking water", "water quality", "water treatment",
    "stormwater", "effluent", "contaminant", "contamination", "nitrate", "phosphate", "nitrogen",
    "phosphorus", "sediment", "turbidity", "salinity", "desalination",
}

ENVIRONMENT_KEYWORDS = {
    "environment", "environmental", "climate", "ecological", "ecosystem", "pollution", "pollutant",
    "soil", "land use", "urbanization", "agricultural", "sustainability", "biodiversity",
    "carbon", "methane", "greenhouse", "remediation", "exposure",
}

AI_GENERIC_MARKERS = {
    "novel", "robust", "crucial", "critical", "comprehensive", "complex interplay", "significant implications",
    "key findings", "reveal", "reveals", "demonstrate", "demonstrates", "highlight", "highlights",
    "underscore", "underscores", "deeper understanding", "methodology employed", "utilizing a combination",
}

OFF_TOPIC_KEYWORDS = {
    "astronomy", "astronomical", "astrophysics", "astrophysical", "stellar", "star", "stars", "exoplanet",
    "exoplanetary", "planet", "planetary", "galaxy", "galaxies", "telescope", "telescopic", "x-ray",
    "cosmic", "cosmological", "quasar", "black hole", "neutron", "supernova", "mauna kea",
    "interstellar", "hii region", "herschel", "space observatory", "chloronium", "isotopomer",
    "photon-dominated", "pdrs", "ism",
    "quantum", "qubit", "qubits", "toric code", "bosonic", "monte carlo", "error correction",
    "image de-raining", "de-raining", "generative adversarial", "cgan", "image restoration",
}


def tokenize_words(text: str) -> list[str]:
    return re.findall(r"[A-Za-z][A-Za-z\-']+", text)


def normalize_space(text: str) -> str:
    return re.sub(r"\s+", " ", text).strip()


def keyword_hits(text: str, keywords: set[str]) -> list[str]:
    lowered = text.lower()
    hits = []
    for keyword in sorted(keywords):
        pattern = r"\b" + re.escape(keyword).replace(r"\ ", r"\s+") + r"\b"
        if re.search(pattern, lowered):
            hits.append(keyword)
    return hits


def split_passages(text: str) -> list[str]:
    text = normalize_space(text)
    paragraphs = [p.strip() for p in re.split(r"\n\s*\n", text) if p.strip()]
    if len(paragraphs) <= 1:
        sentences = re.split(r"(?<=[.!?])\s+(?=[A-Z])", text)
        chunks = []
        current = []
        current_words = 0
        for sentence in sentences:
            words = tokenize_words(sentence)
            if not words:
                continue
            if current_words + len(words) > MAX_WORDS and current:
                chunks.append(normalize_space(" ".join(current)))
                current = []
                current_words = 0
            current.append(sentence)
            current_words += len(words)
        if current:
            chunks.append(normalize_space(" ".join(current)))
        return chunks
    return paragraphs


def label_is_machine(label: str) -> bool:
    normalized = str(label).strip().lower()
    return normalized in {"machine", "ai", "llm", "generated", "1", "gpt", "chatgpt"}


def score_passage(text: str) -> tuple[int, list[str], list[str], list[str]]:
    water_hits = keyword_hits(text, WATER_KEYWORDS)
    env_hits = keyword_hits(text, ENVIRONMENT_KEYWORDS)
    ai_hits = keyword_hits(text, AI_GENERIC_MARKERS)
    score = len(water_hits) * 3 + len(env_hits) + len(ai_hits)
    return score, water_hits, env_hits, ai_hits


def main() -> None:
    OUT_DIR.mkdir(parents=True, exist_ok=True)
    candidates = []
    total_machine_rows = 0
    total_rows = 0

    with AI_BASELINE.open("r", encoding="utf-8", newline="") as handle:
        reader = csv.DictReader(handle)
        for row in reader:
            total_rows += 1
            if not label_is_machine(row.get("label", "")):
                continue
            total_machine_rows += 1
            source_text = row.get("text", "")
            for idx, passage in enumerate(split_passages(source_text)):
                passage = normalize_space(passage)
                word_count = len(tokenize_words(passage))
                if word_count < MIN_WORDS or word_count > MAX_WORDS:
                    continue
                score, water_hits, env_hits, ai_hits = score_passage(passage)
                off_topic_hits = keyword_hits(passage, OFF_TOPIC_KEYWORDS)
                if off_topic_hits:
                    continue
                if not water_hits and not env_hits:
                    continue
                domain_tier = "water_related" if water_hits else "environment_related"
                candidates.append(
                    {
                        "validation_id": "",
                        "source_dataset": row.get("dataset", ""),
                        "source_split": row.get("split", ""),
                        "source_row_idx": row.get("source_row_idx", ""),
                        "source_passage_idx": idx,
                        "label": row.get("label", ""),
                        "domain_tier": domain_tier,
                        "topic_score": score,
                        "word_count": word_count,
                        "water_keyword_hits": ";".join(water_hits),
                        "environment_keyword_hits": ";".join(env_hits),
                        "ai_generic_marker_hits": ";".join(ai_hits),
                        "validation_status": "ready_for_revision",
                        "notes": "Public AI baseline passage selected by keyword scoring; verify topic relevance before final paper use.",
                        "original_ai_passage": passage,
                        "generic_llm_revision": "",
                        "water_skill_revision": "",
                    }
                )

    candidates.sort(
        key=lambda row: (
            1 if row["domain_tier"] == "water_related" else 0,
            int(row["topic_score"]),
            int(row["word_count"]),
        ),
        reverse=True,
    )
    selected = candidates[:TARGET_PASSAGES]
    for idx, row in enumerate(selected, start=1):
        row["validation_id"] = f"VAL-{idx:03d}"

    fieldnames = [
        "validation_id",
        "source_dataset",
        "source_split",
        "source_row_idx",
        "source_passage_idx",
        "label",
        "domain_tier",
        "topic_score",
        "word_count",
        "water_keyword_hits",
        "environment_keyword_hits",
        "ai_generic_marker_hits",
        "validation_status",
        "notes",
        "original_ai_passage",
        "generic_llm_revision",
        "water_skill_revision",
    ]
    with OUT_CSV.open("w", encoding="utf-8", newline="") as handle:
        writer = csv.DictWriter(handle, fieldnames=fieldnames)
        writer.writeheader()
        writer.writerows(selected)

    summary = {
        "source_file": str(AI_BASELINE.relative_to(ROOT)),
        "total_rows": total_rows,
        "total_machine_rows": total_machine_rows,
        "candidate_passages": len(candidates),
        "selected_passages": len(selected),
        "target_passages": TARGET_PASSAGES,
        "shortfall": max(TARGET_PASSAGES - len(selected), 0),
        "min_words": MIN_WORDS,
        "max_words": MAX_WORDS,
        "selection_rule": "machine-labeled public AI passages, 80-260 words, ranked by water/environment/AI-generic keyword score",
    }
    SUMMARY_JSON.write_text(json.dumps(summary, indent=2), encoding="utf-8")
    print(json.dumps(summary, indent=2))
    print(f"Wrote {OUT_CSV}")


if __name__ == "__main__":
    main()
