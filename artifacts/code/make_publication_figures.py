from __future__ import annotations

import csv
import json
from html import escape
from pathlib import Path


ROOT = Path(__file__).resolve().parents[2]
OUT_DIR = ROOT / "artifacts" / "figures" / "publication"
TABLE_DIR = ROOT / "artifacts" / "tables" / "writing_oriented"
VALIDATION_JSON = ROOT / "artifacts" / "validation" / "validation_results_v2_llm_curated_summary.json"

COLORS = {
    "water": "#1b9e77",
    "environmental": "#7570b3",
    "general": "#4d4d4d",
    "ai": "#d95f02",
    "generic": "#8c8c8c",
    "skill": "#0072b2",
    "soft": "#f2f5f4",
    "grid": "#d8dedc",
    "text": "#222222",
}


def svg_text(x, y, text, size=13, weight="400", anchor="start", fill=None, rotate=None):
    fill = fill or COLORS["text"]
    transform = f' transform="rotate({rotate} {x} {y})"' if rotate else ""
    return (
        f'<text x="{x}" y="{y}" font-family="Arial, Helvetica, sans-serif" '
        f'font-size="{size}" font-weight="{weight}" text-anchor="{anchor}" fill="{fill}"{transform}>'
        f"{escape(str(text))}</text>"
    )


def save_svg(name: str, body: str, width=1200, height=760):
    OUT_DIR.mkdir(parents=True, exist_ok=True)
    svg = (
        f'<svg xmlns="http://www.w3.org/2000/svg" width="{width}" height="{height}" '
        f'viewBox="0 0 {width} {height}">\n'
        f'<rect width="{width}" height="{height}" fill="white"/>\n'
        f"{body}\n</svg>\n"
    )
    (OUT_DIR / name).write_text(svg, encoding="utf-8")


def rect(x, y, w, h, fill, stroke="none", opacity=1.0, rx=0):
    return f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="{rx}" fill="{fill}" stroke="{stroke}" opacity="{opacity}"/>'


def line(x1, y1, x2, y2, stroke=None, width=1, dash=None):
    stroke = stroke or COLORS["grid"]
    dash_attr = f' stroke-dasharray="{dash}"' if dash else ""
    return f'<line x1="{x1}" y1="{y1}" x2="{x2}" y2="{y2}" stroke="{stroke}" stroke-width="{width}"{dash_attr}/>'


def figure_1_corpus():
    records = [
        ("Water", 500, 1.756, COLORS["water"]),
        ("Environmental", 500, 2.364, COLORS["environmental"]),
        ("General", 557, 1.100, COLORS["general"]),
        ("AI baseline", 500, 0.064, COLORS["ai"]),
    ]
    body = []
    body.append(svg_text(70, 60, "Figure 1. Corpus composition for lexical calibration", 24, "700"))
    body.append(svg_text(70, 88, "Usable texts and token volumes after success-driven acquisition", 14, fill="#555555"))

    # Left panel: usable texts.
    x0, y0, w, h = 95, 160, 430, 430
    body.append(svg_text(x0, 130, "A. Usable texts", 16, "700"))
    for tick in range(0, 601, 100):
        y = y0 + h - tick / 600 * h
        body.append(line(x0, y, x0 + w, y))
        body.append(svg_text(x0 - 12, y + 5, tick, 11, anchor="end", fill="#555555"))
    bw = 62
    gap = 42
    for i, (label, count, _, color) in enumerate(records):
        x = x0 + 30 + i * (bw + gap)
        bh = count / 600 * h
        y = y0 + h - bh
        body.append(rect(x, y, bw, bh, color, rx=2))
        body.append(svg_text(x + bw / 2, y - 10, count, 12, "700", anchor="middle"))
        body.append(svg_text(x + bw / 2, y0 + h + 35, label, 12, anchor="middle", rotate=-25))
    body.append(line(x0, y0, x0, y0 + h, "#666666", 1.3))
    body.append(line(x0, y0 + h, x0 + w, y0 + h, "#666666", 1.3))

    # Right panel: token volume.
    x1 = 680
    body.append(svg_text(x1, 130, "B. Tokens in modeling corpus", 16, "700"))
    max_tok = 2.5
    for tick in [0, 0.5, 1.0, 1.5, 2.0, 2.5]:
        y = y0 + h - tick / max_tok * h
        body.append(line(x1, y, x1 + w, y))
        body.append(svg_text(x1 - 12, y + 5, tick, 11, anchor="end", fill="#555555"))
    for i, (label, _, tokens_m, color) in enumerate(records):
        x = x1 + 30 + i * (bw + gap)
        bh = tokens_m / max_tok * h
        y = y0 + h - bh
        body.append(rect(x, y, bw, bh, color, rx=2))
        body.append(svg_text(x + bw / 2, y - 10, f"{tokens_m:.3f}M", 12, "700", anchor="middle"))
        body.append(svg_text(x + bw / 2, y0 + h + 35, label, 12, anchor="middle", rotate=-25))
    body.append(line(x1, y0, x1, y0 + h, "#666666", 1.3))
    body.append(line(x1, y0 + h, x1 + w, y0 + h, "#666666", 1.3))
    body.append(svg_text(70, 715, "Note: AI passages are shorter than full research articles; token volumes are shown to make this imbalance explicit.", 12, fill="#555555"))
    save_svg("figure1_corpus_composition.svg", "\n".join(body))


def figure_2_markers():
    rows = []
    with (TABLE_DIR / "ai_vs_water_writing_markers.csv").open("r", encoding="utf-8", newline="") as handle:
        for row in csv.DictReader(handle):
            if row["category"] in {"verbs", "adjectives"}:
                rows.append(row)
    rows = [
        row for row in rows
        if int(row["ai_count"]) >= 20 and int(row["water_count"]) >= 20
    ][:12]
    max_val = max(float(r["log_ratio_ai_over_water"]) for r in rows)
    body = []
    body.append(svg_text(70, 60, "Figure 2. AI-over-water writing markers", 24, "700"))
    body.append(svg_text(70, 88, "Top lexical markers overrepresented in public AI academic passages relative to the water corpus", 14, fill="#555555"))
    x0, y0, w, row_h = 300, 130, 720, 42
    for i, row in enumerate(rows):
        y = y0 + i * row_h
        val = float(row["log_ratio_ai_over_water"])
        bar_w = val / max_val * w
        color = COLORS["ai"] if row["category"] == "verbs" else "#cc79a7"
        body.append(svg_text(280, y + 25, row["term"], 13, "700", anchor="end"))
        body.append(rect(x0, y + 8, bar_w, 24, color, rx=2))
        body.append(svg_text(x0 + bar_w + 10, y + 26, f"{val:.2f}", 12, fill="#555555"))
        body.append(svg_text(80, y + 25, row["category"], 11, fill=color))
    for tick in [0, 1, 2, 3, 4]:
        x = x0 + tick / 4 * w
        body.append(line(x, y0 - 5, x, y0 + row_h * len(rows), "#eeeeee"))
        body.append(svg_text(x, y0 + row_h * len(rows) + 25, tick, 11, anchor="middle", fill="#555555"))
    body.append(svg_text(x0 + w / 2, y0 + row_h * len(rows) + 55, "Log ratio: AI baseline over water corpus", 13, "700", anchor="middle"))
    body.append(svg_text(70, 715, "Interpretation: these items are review targets, not banned words; context and technical meaning determine whether revision is appropriate.", 12, fill="#555555"))
    save_svg("figure2_ai_over_water_markers.svg", "\n".join(body))


def figure_3_validation():
    validation = json.loads(VALIDATION_JSON.read_text(encoding="utf-8"))
    conditions = [
        ("Original AI", "original", "#999999"),
        ("Generic polish", "generic_llm_polish", COLORS["generic"]),
        ("Water skill", "water_skill_revision", COLORS["skill"]),
    ]
    metrics = [
        ("AI markers", "mean_ai_markers_per_1000", 28),
        ("Water phrases", "mean_water_phrases_per_1000", 18),
        ("Water verbs", "mean_water_verbs_per_1000", 22),
    ]
    body = []
    n = validation.get("n_passages", 0)
    body.append(svg_text(70, 60, "Figure 3. Curated LLM validation outcomes", 24, "700"))
    body.append(svg_text(70, 88, f"Formal prompt comparison on {n} manually screened public AI passages", 14, fill="#555555"))

    # Panel A.
    x0, y0, w, h = 95, 155, 640, 360
    body.append(svg_text(x0, 130, "A. Automatic lexical metrics", 16, "700"))
    group_w = 170
    bar_w = 34
    axis_max = 28
    for tick in [0, 7, 14, 21, 28]:
        y = y0 + h - tick / axis_max * h
        body.append(line(x0, y, x0 + w, y))
        body.append(svg_text(x0 - 10, y + 4, tick, 11, anchor="end", fill="#555555"))
    for gi, (metric_label, metric_key, _) in enumerate(metrics):
        gx = x0 + 55 + gi * group_w
        for ci, (cond_label, cond_key, color) in enumerate(conditions):
            val = validation[cond_key][metric_key]
            bh = val / axis_max * h
            x = gx + ci * (bar_w + 8)
            y = y0 + h - bh
            body.append(rect(x, y, bar_w, bh, color, rx=2))
            body.append(svg_text(x + bar_w / 2, y - 8, f"{val:.1f}", 10, anchor="middle"))
        body.append(svg_text(gx + 55, y0 + h + 34, metric_label, 12, "700", anchor="middle"))
    body.append(svg_text(x0 + w / 2, y0 + h + 65, "Counts per 1,000 words", 12, anchor="middle", fill="#555555"))
    for i, (label, _, color) in enumerate(conditions):
        body.append(rect(x0 + 420 + i * 120, 118, 14, 14, color))
        body.append(svg_text(x0 + 440 + i * 120, 130, label, 11))

    # Panel B.
    x1, y1, w1, h1 = 845, 155, 230, 360
    body.append(svg_text(x1, 130, "B. Mean passage length", 16, "700"))
    lengths = [
        ("Original", validation["original"]["mean_word_count"], "#999999"),
        ("Generic", validation["generic_llm_polish"]["mean_word_count"], COLORS["generic"]),
        ("Water", validation["water_skill_revision"]["mean_word_count"], COLORS["skill"]),
    ]
    length_max = 260
    for tick in [0, 65, 130, 195, 260]:
        y = y1 + h1 - tick / length_max * h1
        body.append(line(x1, y, x1 + w1, y))
        body.append(svg_text(x1 - 10, y + 4, tick, 11, anchor="end", fill="#555555"))
    for i, (label, val, color) in enumerate(lengths):
        bw = 44
        x = x1 + 24 + i * 68
        bh = val / length_max * h1
        y = y1 + h1 - bh
        body.append(rect(x, y, bw, bh, color, rx=2))
        body.append(svg_text(x + bw / 2, y - 10, f"{val:.0f}", 12, "700", anchor="middle"))
        body.append(svg_text(x + bw / 2, y1 + h1 + 30, label, 12, anchor="middle"))
    body.append(svg_text(x1 + w1 / 2, y1 + h1 + 65, "Mean words per passage", 12, anchor="middle", fill="#555555"))
    body.append(svg_text(70, 715, "Note: validation uses a manually screened proof-of-concept set; independent expert ratings are still required before submission.", 12, fill="#555555"))
    save_svg("figure3_validation_outcomes.svg", "\n".join(body))


def main():
    figure_1_corpus()
    figure_2_markers()
    figure_3_validation()
    print(f"Wrote figures to {OUT_DIR}")


if __name__ == "__main__":
    main()
