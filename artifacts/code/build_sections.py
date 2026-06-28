from __future__ import annotations

import csv
import re
from pathlib import Path


ROOT = Path(__file__).resolve().parents[2]
TEXT_DIR = ROOT / "artifacts" / "corpus" / "text"
AI_CSV = ROOT / "artifacts" / "corpus" / "ai_baseline" / "cognisal_mdaigt_academic_sample.csv"
SECTIONS_DIR = ROOT / "artifacts" / "corpus" / "sections"
MANIFEST = ROOT / "artifacts" / "corpus" / "section_manifest.csv"

SECTION_PATTERNS = {
    "abstract": re.compile(r"(?im)^\s*abstract\s*$"),
    "introduction": re.compile(r"(?im)^\s*(\d+\.?\s*)?introduction\s*$"),
    "methods": re.compile(r"(?im)^\s*(\d+\.?\s*)?(materials and methods|methods|methodology|experimental methods)\s*$"),
    "results": re.compile(r"(?im)^\s*(\d+\.?\s*)?results\s*$"),
    "discussion": re.compile(r"(?im)^\s*(\d+\.?\s*)?discussion\s*$"),
    "conclusion": re.compile(r"(?im)^\s*(\d+\.?\s*)?(conclusions?|summary)\s*$"),
    "references": re.compile(r"(?im)^\s*(references|bibliography)\s*$"),
}


def clean_text(text: str) -> str:
    text = re.sub(r"\r\n?", "\n", text)
    text = re.sub(r"[ \t]+", " ", text)
    text = re.sub(r"\n{3,}", "\n\n", text)
    return text.strip()


def find_headings(text: str) -> list[tuple[int, str]]:
    hits = []
    for section, pattern in SECTION_PATTERNS.items():
        for match in pattern.finditer(text):
            hits.append((match.start(), section))
    return sorted(hits)


def split_sections(text: str) -> dict[str, str]:
    headings = find_headings(text)
    if not headings:
        return {"full_text": text}
    chunks = {}
    for i, (start, section) in enumerate(headings):
        end = headings[i + 1][0] if i + 1 < len(headings) else len(text)
        if section == "references":
            continue
        chunk = text[start:end]
        chunk = re.sub(r"(?im)^\s*(\d+\.?\s*)?(abstract|introduction|materials and methods|methods|methodology|experimental methods|results|discussion|conclusions?|summary)\s*$", "", chunk).strip()
        if len(chunk) > 300:
            chunks.setdefault(section, chunk)
    if not chunks:
        chunks["full_text"] = text
    return chunks


def parse_text_path(path: Path) -> tuple[str, str, str]:
    rel = path.relative_to(TEXT_DIR)
    corpus_subgroup = rel.parts[0]
    journal = rel.parts[1].replace("_", " ")
    doc_id = path.stem
    return corpus_subgroup, journal, doc_id


def write_section(path: Path, text: str) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(text, encoding="utf-8")


def human_sections() -> list[dict]:
    rows = []
    for path in TEXT_DIR.rglob("*.txt"):
        text = clean_text(path.read_text(encoding="utf-8", errors="ignore"))
        if len(text) < 1000:
            continue
        corpus_subgroup, journal, doc_id = parse_text_path(path)
        sections = split_sections(text)
        quality = "high" if any(k in sections for k in ["abstract", "introduction", "methods", "results", "discussion"]) else "low"
        for section, section_text in sections.items():
            out = SECTIONS_DIR / corpus_subgroup / safe_name(journal) / f"{doc_id}__{section}.txt"
            write_section(out, section_text)
            rows.append(
                {
                    "corpus_subgroup": corpus_subgroup,
                    "corpus_group": "water" if corpus_subgroup == "water" else "comparison",
                    "journal": journal,
                    "doc_id": doc_id,
                    "section": section,
                    "text_path": str(out.relative_to(ROOT)),
                    "chars": len(section_text),
                    "section_parse_quality": quality,
                    "source_type": "human_article",
                    "label": "human",
                }
            )
    return rows


def ai_sections() -> list[dict]:
    rows = []
    if not AI_CSV.exists():
        return rows
    with AI_CSV.open("r", encoding="utf-8", newline="") as handle:
        for item in csv.DictReader(handle):
            if item.get("label") != "machine":
                continue
            text = clean_text(item.get("text", ""))
            if len(text) < 500:
                continue
            doc_id = f"cognisal_{item.get('source_row_idx') or item.get('source_id')}"
            out = SECTIONS_DIR / "ai_baseline" / "cognisal_mdaigt" / f"{safe_name(doc_id)}__full_text.txt"
            write_section(out, text)
            rows.append(
                {
                    "corpus_subgroup": "ai_baseline",
                    "corpus_group": "ai_baseline",
                    "journal": "CogniSAL/MDAIGT",
                    "doc_id": doc_id,
                    "section": "full_text",
                    "text_path": str(out.relative_to(ROOT)),
                    "chars": len(text),
                    "section_parse_quality": "passage",
                    "source_type": "public_ai_dataset",
                    "label": "machine",
                }
            )
            if len(rows) >= 500:
                break
    return rows


def safe_name(value: str) -> str:
    keep = [ch.lower() if ch.isalnum() else "_" for ch in value]
    return "_".join("".join(keep).split("_"))[:90] or "item"


def main() -> None:
    if SECTIONS_DIR.exists():
        # Keep raw/text intact but rebuild section files to avoid stale parses.
        for old in SECTIONS_DIR.rglob("*.txt"):
            old.unlink()
    rows = human_sections() + ai_sections()
    MANIFEST.parent.mkdir(parents=True, exist_ok=True)
    with MANIFEST.open("w", encoding="utf-8", newline="") as handle:
        fields = ["corpus_group", "corpus_subgroup", "journal", "doc_id", "section", "text_path", "chars", "section_parse_quality", "source_type", "label"]
        writer = csv.DictWriter(handle, fieldnames=fields)
        writer.writeheader()
        writer.writerows(rows)
    print(f"Wrote {len(rows)} section rows to {MANIFEST}")


if __name__ == "__main__":
    main()

