from __future__ import annotations

import csv
import math
import re
from collections import Counter, defaultdict
from pathlib import Path


ROOT = Path(__file__).resolve().parents[2]
MANIFEST = ROOT / "artifacts" / "corpus" / "section_manifest.csv"
TABLE_DIR = ROOT / "artifacts" / "tables"
FIG_DIR = ROOT / "artifacts" / "figures"

STOPWORDS = {
    "a","an","the","and","or","but","if","while","of","in","on","for","to","from","by","with","without","as","at","is","are","was","were","be","been","being",
    "this","that","these","those","it","its","their","they","we","our","ours","you","your","he","she","his","her","them","which","who","whom","whose","what",
    "can","could","may","might","must","shall","should","will","would","do","does","did","done","have","has","had","having","not","no","yes","than","then",
    "there","here","such","also","both","between","within","among","into","over","under","through","during","after","before","about","because","therefore",
    "however","although","whereas","respectively","using","used","use","based","study","studies","result","results","method","methods","data","analysis","paper",
    "article","research","figure","table","supplementary","et","al","https","doi","org","copyright","license",
}

ARTIFACT_TOKENS = {
    "mathrm","mathbf","mathit","textit","textbf","frac","left","right","nbsp","ndash","rsquo","lsquo","rdquo","ldquo",
    "sup","sub","inline","display","xref","fig","eqn","equation","appendix","supplement","creativecommons",
    "pwat","biobr","technol","hwise","sodis","hwa","awra-l","ttds","mbr","hydrol","fews","lfo","wef","fier","abss","lbc","emf",
}

AI_TOPIC_TOKENS = {
    "galaxy","galaxies","stellar","star","stars","black","hole","holes","telescope","quantum","quasar","cosmic","cosmological",
    "interstellar","milky","astronomy","astrophysical","planet","planets","exoplanet","supernova","dark","matter",
    "universe","gravitational","neutron","hubble","planetary","magnetic","binary","pulsar","relativity",
}


TOKEN_RE = re.compile(r"[a-z][a-z\-]{2,}")


def tokenize(text: str) -> list[str]:
    tokens = [t.strip("-").lower() for t in TOKEN_RE.findall(text.lower())]
    return [
        t for t in tokens
        if t
        and t not in STOPWORDS
        and t not in ARTIFACT_TOKENS
        and len(t) > 2
        and not re.fullmatch(r"[a-z]{1,2}\d+|\d+[a-z]{1,2}", t)
    ]


def ngrams(tokens: list[str], n: int) -> list[str]:
    return [" ".join(tokens[i : i + n]) for i in range(len(tokens) - n + 1)]


def load_manifest() -> list[dict]:
    with MANIFEST.open("r", encoding="utf-8", newline="") as handle:
        return list(csv.DictReader(handle))


def group_for(row: dict) -> str:
    if row["corpus_subgroup"] == "water":
        return "water"
    if row["corpus_subgroup"] == "environmental_near_neighbor":
        return "environmental"
    if row["corpus_subgroup"] == "general_academic":
        return "general"
    if row["corpus_subgroup"] == "ai_baseline":
        return "ai_machine"
    return row["corpus_subgroup"]


def write_table(path: Path, rows: list[dict], fields: list[str]) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    with path.open("w", encoding="utf-8", newline="") as handle:
        writer = csv.DictWriter(handle, fieldnames=fields)
        writer.writeheader()
        writer.writerows(rows)


def log_ratio(a_count, a_total, b_count, b_total) -> float:
    return math.log((a_count + 0.5) / (a_total + 1) / ((b_count + 0.5) / (b_total + 1)))


def top_keyness(
    target: Counter,
    target_total: int,
    ref: Counter,
    ref_total: int,
    label: str,
    limit: int = 500,
    target_df: Counter | None = None,
    min_df: int = 5,
    exclude_topic_terms: bool = False,
) -> list[dict]:
    rows = []
    vocab = set(target) | set(ref)
    for term in vocab:
        if target[term] < 5:
            continue
        if target_df is not None and target_df[term] < min_df:
            continue
        parts = set(term.split())
        if exclude_topic_terms and parts & AI_TOPIC_TOKENS:
            continue
        score = log_ratio(target[term], target_total, ref[term], ref_total)
        rows.append(
            {
                "term": term,
                "target_count": target[term],
                "reference_count": ref[term],
                "target_per_million": round(target[term] / max(target_total, 1) * 1_000_000, 3),
                "reference_per_million": round(ref[term] / max(ref_total, 1) * 1_000_000, 3),
                "log_ratio": round(score, 5),
                "target_doc_freq": target_df[term] if target_df is not None else "",
                "contrast": label,
            }
        )
    return sorted(rows, key=lambda r: r["log_ratio"], reverse=True)[:limit]


def make_bar_chart(csv_path: Path, out_path: Path, title: str, count_field: str = "count", label_field: str = "term", limit: int = 20) -> None:
    rows = []
    with csv_path.open("r", encoding="utf-8", newline="") as handle:
        for row in csv.DictReader(handle):
            rows.append(row)
    rows = rows[:limit]
    if not rows:
        return
    labels = [r[label_field] for r in rows][::-1]
    values = [float(r[count_field]) for r in rows][::-1]
    try:
        import matplotlib.pyplot as plt
        plt.figure(figsize=(9, 6))
        plt.barh(labels, values)
        plt.title(title)
        plt.tight_layout()
        out_path.parent.mkdir(parents=True, exist_ok=True)
        plt.savefig(out_path, dpi=180)
        plt.close()
        return
    except Exception:
        pass
    svg_path = out_path.with_suffix(".svg")
    svg_path.parent.mkdir(parents=True, exist_ok=True)
    max_value = max(values) if values else 1
    width, row_h, left = 980, 28, 270
    height = 80 + row_h * len(rows)
    lines = [
        f'<svg xmlns="http://www.w3.org/2000/svg" width="{width}" height="{height}" viewBox="0 0 {width} {height}">',
        '<style>text{font-family:Arial,sans-serif;font-size:12px}.title{font-size:18px;font-weight:700}</style>',
        f'<text class="title" x="20" y="30">{escape_xml(title)}</text>',
    ]
    for i, (label, value) in enumerate(zip(labels, values)):
        y = 60 + i * row_h
        bar_w = int((width - left - 70) * (value / max_value))
        lines.append(f'<text x="20" y="{y+14}">{escape_xml(label[:36])}</text>')
        lines.append(f'<rect x="{left}" y="{y}" width="{bar_w}" height="18" fill="#2a7f7f"/>')
        lines.append(f'<text x="{left + bar_w + 6}" y="{y+14}">{value:.2f}</text>')
    lines.append("</svg>")
    svg_path.write_text("\n".join(lines), encoding="utf-8")


def escape_xml(text: str) -> str:
    return text.replace("&", "&amp;").replace("<", "&lt;").replace(">", "&gt;")


def main() -> None:
    rows = load_manifest()
    counters = defaultdict(Counter)
    bigrams = defaultdict(Counter)
    trigrams = defaultdict(Counter)
    dfs = defaultdict(Counter)
    bigram_dfs = defaultdict(Counter)
    trigram_dfs = defaultdict(Counter)
    totals = Counter()
    journal_counts = defaultdict(Counter)
    docs = Counter()
    for row in rows:
        text = (ROOT / row["text_path"]).read_text(encoding="utf-8", errors="ignore")
        group = group_for(row)
        toks = tokenize(text)
        bi = ngrams(toks, 2)
        tri = ngrams(toks, 3)
        counters[group].update(toks)
        bigrams[group].update(bi)
        trigrams[group].update(tri)
        dfs[group].update(set(toks))
        bigram_dfs[group].update(set(bi))
        trigram_dfs[group].update(set(tri))
        totals[group] += len(toks)
        journal_counts[(group, row["journal"])].update(toks)
        docs[group] += 1

    freq_rows = []
    for group, counter in counters.items():
        for term, count in counter.most_common(1000):
            freq_rows.append({"group": group, "term": term, "count": count, "per_million": round(count / max(totals[group], 1) * 1_000_000, 3)})
    write_table(TABLE_DIR / "unigram_frequencies.csv", freq_rows, ["group", "term", "count", "per_million"])

    phrase_rows = []
    for group, counter in bigrams.items():
        for phrase, count in counter.most_common(500):
            phrase_rows.append({"group": group, "ngram": 2, "phrase": phrase, "count": count, "per_million": round(count / max(totals[group], 1) * 1_000_000, 3)})
    for group, counter in trigrams.items():
        for phrase, count in counter.most_common(500):
            phrase_rows.append({"group": group, "ngram": 3, "phrase": phrase, "count": count, "per_million": round(count / max(totals[group], 1) * 1_000_000, 3)})
    write_table(TABLE_DIR / "phrase_frequencies.csv", phrase_rows, ["group", "ngram", "phrase", "count", "per_million"])

    journal_rows = []
    for (group, journal), counter in journal_counts.items():
        total = sum(counter.values())
        for term, count in counter.most_common(200):
            journal_rows.append({"group": group, "journal": journal, "term": term, "count": count, "per_million": round(count / max(total, 1) * 1_000_000, 3)})
    write_table(TABLE_DIR / "per_journal_frequency_profiles.csv", journal_rows, ["group", "journal", "term", "count", "per_million"])

    water = counters["water"]
    water_total = totals["water"]
    env = counters["environmental"]
    general = counters["general"]
    ai = counters["ai_machine"]
    key_fields = ["term","target_count","reference_count","target_per_million","reference_per_million","log_ratio","target_doc_freq","contrast"]
    write_table(TABLE_DIR / "water_keyness_terms.csv", top_keyness(water, water_total, env + general, totals["environmental"] + totals["general"], "water_vs_human_controls", target_df=dfs["water"], min_df=8), key_fields)
    write_table(TABLE_DIR / "environment_over_water_terms.csv", top_keyness(env, totals["environmental"], water, water_total, "environment_over_water", target_df=dfs["environmental"], min_df=8), key_fields)
    write_table(TABLE_DIR / "general_over_water_terms.csv", top_keyness(general, totals["general"], water, water_total, "general_over_water", target_df=dfs["general"], min_df=8, exclude_topic_terms=True), key_fields)
    ai_phrase_df = bigram_dfs["ai_machine"] + trigram_dfs["ai_machine"]
    water_phrase_df = bigram_dfs["water"] + trigram_dfs["water"]
    write_table(TABLE_DIR / "ai_over_water_phrases.csv", top_keyness(bigrams["ai_machine"] + trigrams["ai_machine"], totals["ai_machine"], bigrams["water"] + trigrams["water"], totals["water"], "ai_over_water", target_df=ai_phrase_df, min_df=5, exclude_topic_terms=True), key_fields)
    write_table(TABLE_DIR / "water_over_ai_phrases.csv", top_keyness(bigrams["water"] + trigrams["water"], totals["water"], bigrams["ai_machine"] + trigrams["ai_machine"], totals["ai_machine"], "water_over_ai", target_df=water_phrase_df, min_df=5), key_fields)

    colloc_targets = {"water", "runoff", "catchment", "effluent", "groundwater", "treatment", "removal", "discharge", "concentration", "contaminant"}
    colloc = Counter()
    for row in rows:
        if group_for(row) != "water":
            continue
        text = (ROOT / row["text_path"]).read_text(encoding="utf-8", errors="ignore")
        toks = tokenize(text)
        for i, tok in enumerate(toks):
            if tok in colloc_targets:
                for neighbor in toks[max(0, i - 3) : i] + toks[i + 1 : i + 4]:
                    if neighbor not in colloc_targets:
                        colloc[f"{tok}::{neighbor}"] += 1
    colloc_rows = []
    for pair, count in colloc.most_common(1000):
        node, collocate = pair.split("::", 1)
        colloc_rows.append({"node": node, "collocate": collocate, "count": count})
    write_table(TABLE_DIR / "collocation_patterns.csv", colloc_rows, ["node", "collocate", "count"])

    filter_rows = [{"term": term, "filter": "standard_stopword"} for term in sorted(STOPWORDS)]
    filter_rows += [{"term": term, "filter": "extraction_artifact"} for term in sorted(ARTIFACT_TOKENS)]
    filter_rows += [{"term": term, "filter": "ai_topic_filter_for_style_tables"} for term in sorted(AI_TOPIC_TOKENS)]
    write_table(TABLE_DIR / "vocabulary_filter_report.csv", filter_rows, ["term", "filter"])

    summary_rows = [{"group": group, "sections": docs[group], "tokens": totals[group], "types": len(counters[group])} for group in sorted(counters)]
    write_table(TABLE_DIR / "model_run_summary.csv", summary_rows, ["group", "sections", "tokens", "types"])

    make_bar_chart(TABLE_DIR / "water_keyness_terms.csv", FIG_DIR / "water_keyness_top20.png", "Water keyness terms", "log_ratio")
    make_bar_chart(TABLE_DIR / "ai_over_water_phrases.csv", FIG_DIR / "ai_over_water_phrases_top20.png", "AI-over-water phrases", "log_ratio")
    print(f"Wrote lexical tables to {TABLE_DIR}")
    print(f"Wrote figures to {FIG_DIR}")


if __name__ == "__main__":
    main()
