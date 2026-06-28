from __future__ import annotations

import csv
import mimetypes
import time
from pathlib import Path
from urllib.parse import urlparse

import requests


ROOT = Path(__file__).resolve().parents[2]
CORPUS_DIR = ROOT / "artifacts" / "corpus"
METADATA_CSV = CORPUS_DIR / "metadata.csv"
PROBE_CSV = CORPUS_DIR / "text_source_probe.csv"
SAMPLE_DIR = CORPUS_DIR / "probe_samples"

USER_AGENT = "Mozilla/5.0 water-lexical-calibration-feasibility/0.1"


def guess_format(url: str, content_type: str, body_start: bytes) -> str:
    lowered_url = url.lower()
    lowered_ct = content_type.lower()
    if "xml" in lowered_ct or lowered_url.endswith(".xml"):
        return "xml"
    if "html" in lowered_ct:
        return "html"
    if "pdf" in lowered_ct or body_start.startswith(b"%PDF") or ".pdf" in lowered_url:
        return "pdf"
    if "text/plain" in lowered_ct:
        return "txt"
    ext = Path(urlparse(url).path).suffix
    return mimetypes.types_map.get(ext, "unknown").split("/")[-1] if ext else "unknown"


def probe_url(url: str) -> dict:
    if not url:
        return {"status_code": "", "content_type": "", "bytes": 0, "format": "", "ok": False, "error": "missing_url"}
    try:
        response = requests.get(url, timeout=25, headers={"User-Agent": USER_AGENT}, allow_redirects=True)
        content_type = response.headers.get("content-type", "")
        sample = response.content[:2048]
        fmt = guess_format(response.url, content_type, sample)
        ok = response.status_code == 200 and len(response.content) > 5000 and fmt in {"html", "xml", "pdf", "txt"}
        return {
            "status_code": response.status_code,
            "content_type": content_type,
            "bytes": len(response.content),
            "format": fmt,
            "ok": ok,
            "final_url": response.url,
            "sample": response.content if ok else b"",
            "error": "",
        }
    except Exception as exc:
        return {"status_code": "", "content_type": "", "bytes": 0, "format": "", "ok": False, "final_url": url, "sample": b"", "error": str(exc)}


def load_metadata() -> list[dict]:
    with METADATA_CSV.open("r", encoding="utf-8", newline="") as handle:
        return list(csv.DictReader(handle))


def write_probe(rows: list[dict]) -> None:
    fieldnames = [
        "corpus_subgroup",
        "journal",
        "title",
        "doi",
        "openalex_id",
        "tested_url_type",
        "tested_url",
        "status_code",
        "content_type",
        "bytes",
        "format",
        "ok",
        "final_url",
        "saved_sample",
        "error",
    ]
    with PROBE_CSV.open("w", encoding="utf-8", newline="") as handle:
        writer = csv.DictWriter(handle, fieldnames=fieldnames)
        writer.writeheader()
        for row in rows:
            writer.writerow(row)


def main() -> None:
    SAMPLE_DIR.mkdir(parents=True, exist_ok=True)
    rows = load_metadata()
    selected: list[dict] = []
    by_journal: dict[str, int] = {}
    for row in rows:
        key = row["journal"]
        count = by_journal.get(key, 0)
        if count >= 2:
            continue
        selected.append(row)
        by_journal[key] = count + 1
    probe_rows: list[dict] = []
    for row in selected:
        for url_type in ["landing_page_url", "pdf_url"]:
            url = row.get(url_type, "")
            result = probe_url(url)
            saved_sample = ""
            if result.get("ok") and result.get("sample"):
                suffix = result["format"] if result["format"] != "html" else "html"
                filename = f"{row['corpus_subgroup']}_{safe_name(row['journal'])}_{safe_name(row['openalex_id'].rsplit('/', 1)[-1])}_{url_type}.{suffix}"
                sample_path = SAMPLE_DIR / filename
                sample_path.write_bytes(result["sample"])
                saved_sample = str(sample_path.relative_to(ROOT))
            probe_rows.append(
                {
                    "corpus_subgroup": row["corpus_subgroup"],
                    "journal": row["journal"],
                    "title": row["title"],
                    "doi": row["doi"],
                    "openalex_id": row["openalex_id"],
                    "tested_url_type": url_type,
                    "tested_url": url,
                    "status_code": result.get("status_code", ""),
                    "content_type": result.get("content_type", ""),
                    "bytes": result.get("bytes", 0),
                    "format": result.get("format", ""),
                    "ok": result.get("ok", False),
                    "final_url": result.get("final_url", ""),
                    "saved_sample": saved_sample,
                    "error": result.get("error", ""),
                }
            )
            time.sleep(0.2)
    write_probe(probe_rows)
    ok_count = sum(1 for row in probe_rows if str(row["ok"]) == "True")
    print(f"Probed {len(probe_rows)} URLs; ok={ok_count}; wrote {PROBE_CSV}")


def safe_name(value: str) -> str:
    keep = [ch.lower() if ch.isalnum() else "_" for ch in value]
    return "_".join("".join(keep).split("_"))[:80]


if __name__ == "__main__":
    main()

