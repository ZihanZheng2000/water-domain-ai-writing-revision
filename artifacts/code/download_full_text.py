from __future__ import annotations

import csv
import argparse
import re
import time
from pathlib import Path
from urllib.parse import urlparse

import requests

from corpus_config import SUCCESS_TARGET_PER_JOURNAL


ROOT = Path(__file__).resolve().parents[2]
CORPUS_DIR = ROOT / "artifacts" / "corpus"
METADATA_CSV = CORPUS_DIR / "metadata.csv"
RAW_DIR = CORPUS_DIR / "raw"
TEXT_DIR = CORPUS_DIR / "text"
DOWNLOAD_LOG = CORPUS_DIR / "download_log.csv"

USER_AGENT = "Mozilla/5.0 water-lexical-calibration/0.1"
MIN_TEXT_CHARS = 5000


def load_metadata() -> list[dict]:
    with METADATA_CSV.open("r", encoding="utf-8", newline="") as handle:
        return list(csv.DictReader(handle))


def safe_name(value: str) -> str:
    keep = [ch.lower() if ch.isalnum() else "_" for ch in value]
    return "_".join("".join(keep).split("_"))[:90] or "item"


def source_key(row: dict) -> str:
    return f"{safe_name(row['corpus_subgroup'])}__{safe_name(row['openalex_id'].rsplit('/', 1)[-1])}"


def guess_format(url: str, content_type: str, body: bytes) -> str:
    low_url = url.lower()
    low_ct = content_type.lower()
    if body.startswith(b"%PDF") or "pdf" in low_ct or low_url.endswith(".pdf") or ".pdf" in low_url:
        return "pdf"
    if "xml" in low_ct or low_url.endswith(".xml"):
        return "xml"
    if "html" in low_ct or b"<html" in body[:1000].lower():
        return "html"
    if "text/plain" in low_ct:
        return "txt"
    return "unknown"


def html_to_text(html: str) -> str:
    html = re.sub(r"(?is)<(script|style|noscript).*?</\1>", " ", html)
    html = re.sub(r"(?is)</(p|div|section|article|h1|h2|h3|li|br)>", "\n", html)
    text = re.sub(r"(?is)<.*?>", " ", html)
    text = re.sub(r"&nbsp;", " ", text)
    text = re.sub(r"&amp;", "&", text)
    text = re.sub(r"&lt;", "<", text)
    text = re.sub(r"&gt;", ">", text)
    text = re.sub(r"\n\s*\n+", "\n\n", text)
    text = re.sub(r"[ \t]+", " ", text)
    return text.strip()


def xml_to_text(xml: str) -> str:
    return html_to_text(xml)


def fetch(url: str) -> tuple[bool, str, str, bytes, str]:
    if not url:
        return False, "", "", b"", "missing_url"
    try:
        response = requests.get(url, headers={"User-Agent": USER_AGENT}, timeout=30, allow_redirects=True)
        content_type = response.headers.get("content-type", "")
        fmt = guess_format(response.url, content_type, response.content[:2048])
        ok = response.status_code == 200 and len(response.content) > 2000 and fmt in {"html", "xml", "txt", "pdf"}
        if not ok:
            return False, fmt, response.url, response.content, f"status={response.status_code};ct={content_type};bytes={len(response.content)}"
        return True, fmt, response.url, response.content, ""
    except Exception as exc:
        return False, "", url, b"", str(exc)


def candidate_urls(row: dict) -> list[tuple[str, str]]:
    urls = []
    landing = row.get("landing_page_url", "")
    pdf = row.get("pdf_url", "")
    if landing:
        urls.append(("landing", landing))
        # Source-specific structured text guesses.
        if "elifesciences.org/articles/" in landing:
            article_id = landing.rstrip("/").rsplit("/", 1)[-1]
            urls.insert(0, ("elife_xml", f"https://elifesciences.org/articles/{article_id}.xml"))
        if "hess.copernicus.org/articles/" in landing and not landing.endswith(".pdf"):
            urls.insert(0, ("copernicus_html", landing))
        if "nature.com/articles/" in landing:
            urls.insert(0, ("nature_html", landing))
    if pdf:
        urls.append(("pdf", pdf))
    return urls


def extract_text(fmt: str, content: bytes) -> tuple[bool, str, str]:
    if fmt in {"html", "xml", "txt"}:
        decoded = content.decode("utf-8", errors="ignore")
        text = xml_to_text(decoded) if fmt == "xml" else html_to_text(decoded) if fmt == "html" else decoded
        if len(text) >= MIN_TEXT_CHARS:
            return True, text, ""
        return False, text, f"text_too_short:{len(text)}"
    if fmt == "pdf":
        return False, "", "pdf_saved_but_text_extraction_not_implemented"
    return False, "", f"unsupported_format:{fmt}"


def existing_successes() -> set[str]:
    if not DOWNLOAD_LOG.exists():
        return set()
    successes = set()
    with DOWNLOAD_LOG.open("r", encoding="utf-8", newline="") as handle:
        for row in csv.DictReader(handle):
            if row.get("download_status") == "success":
                successes.add(row.get("openalex_id", ""))
    return successes


def existing_successes_by_journal() -> dict[str, set[str]]:
    successes: dict[str, set[str]] = {}
    if not DOWNLOAD_LOG.exists():
        return successes
    with DOWNLOAD_LOG.open("r", encoding="utf-8", newline="") as handle:
        for row in csv.DictReader(handle):
            if row.get("download_status") == "success":
                successes.setdefault(row.get("journal", ""), set()).add(row.get("openalex_id", ""))
    return successes


def existing_attempts() -> set[str]:
    if not DOWNLOAD_LOG.exists():
        return set()
    attempts = set()
    with DOWNLOAD_LOG.open("r", encoding="utf-8", newline="") as handle:
        for row in csv.DictReader(handle):
            attempts.add(row.get("openalex_id", ""))
    return attempts


def write_rows(path: Path, rows: list[dict]) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    exists = path.exists()
    fields = [
        "corpus_subgroup",
        "journal",
        "openalex_id",
        "doi",
        "title",
        "attempted_url_type",
        "attempted_url",
        "final_url",
        "source_format",
        "raw_path",
        "text_path",
        "text_chars",
        "download_status",
        "failure_reason",
    ]
    with path.open("a", encoding="utf-8", newline="") as handle:
        writer = csv.DictWriter(handle, fieldnames=fields)
        if not exists:
            writer.writeheader()
        writer.writerows(rows)


def download_row(row: dict) -> dict:
    base = source_key(row)
    for url_type, url in candidate_urls(row):
        ok, fmt, final_url, content, error = fetch(url)
        if not ok:
            last = {
                "attempted_url_type": url_type,
                "attempted_url": url,
                "final_url": final_url,
                "source_format": fmt,
                "raw_path": "",
                "text_path": "",
                "text_chars": 0,
                "download_status": "failed",
                "failure_reason": error,
            }
            continue
        raw_subdir = RAW_DIR / row["corpus_subgroup"] / safe_name(row["journal"])
        text_subdir = TEXT_DIR / row["corpus_subgroup"] / safe_name(row["journal"])
        raw_subdir.mkdir(parents=True, exist_ok=True)
        text_subdir.mkdir(parents=True, exist_ok=True)
        raw_path = raw_subdir / f"{base}.{fmt}"
        raw_path.write_bytes(content)
        text_ok, text, text_error = extract_text(fmt, content)
        if text_ok:
            text_path = text_subdir / f"{base}.txt"
            text_path.write_text(text, encoding="utf-8")
            return log_row(row, url_type, url, final_url, fmt, raw_path, text_path, len(text), "success", "")
        return log_row(row, url_type, url, final_url, fmt, raw_path, "", len(text), "raw_saved_text_failed", text_error)
    return log_row(row, last.get("attempted_url_type", ""), last.get("attempted_url", ""), last.get("final_url", ""), last.get("source_format", ""), "", "", 0, "failed", last.get("failure_reason", "no_candidate_urls"))


def log_row(row: dict, url_type, url, final_url, fmt, raw_path, text_path, chars, status, reason) -> dict:
    return {
        "corpus_subgroup": row["corpus_subgroup"],
        "journal": row["journal"],
        "openalex_id": row["openalex_id"],
        "doi": row.get("doi", ""),
        "title": row.get("title", ""),
        "attempted_url_type": url_type,
        "attempted_url": url,
        "final_url": final_url,
        "source_format": fmt,
        "raw_path": str(Path(raw_path).relative_to(ROOT)) if raw_path else "",
        "text_path": str(Path(text_path).relative_to(ROOT)) if text_path else "",
        "text_chars": chars,
        "download_status": status,
        "failure_reason": reason,
    }


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("--journal", default="", help="Only process one journal name.")
    parser.add_argument("--max-attempts", type=int, default=0, help="Maximum new records to attempt in this run.")
    parser.add_argument("--retry-failures", action="store_true", help="Retry records already present in download_log.csv.")
    args = parser.parse_args()
    rows = load_metadata()
    successes = existing_successes()
    successes_by_journal = existing_successes_by_journal()
    attempts = existing_attempts()
    success_by_journal: dict[str, int] = {}
    for journal, ids in successes_by_journal.items():
        success_by_journal[journal] = len(ids)
    batch_logs = []
    attempted_this_run = 0
    for row in rows:
        journal = row["journal"]
        if args.journal and journal != args.journal:
            continue
        if success_by_journal.get(journal, 0) >= SUCCESS_TARGET_PER_JOURNAL:
            continue
        if row["openalex_id"] in successes:
            continue
        if not args.retry_failures and row["openalex_id"] in attempts:
            continue
        if args.max_attempts and attempted_this_run >= args.max_attempts:
            break
        result = download_row(row)
        attempted_this_run += 1
        batch_logs.append(result)
        if result["download_status"] == "success":
            success_by_journal[journal] = success_by_journal.get(journal, 0) + 1
            print(f"SUCCESS {journal}: {success_by_journal[journal]}/{SUCCESS_TARGET_PER_JOURNAL}")
        else:
            print(f"{result['download_status']} {journal}: {result['failure_reason'][:100]}")
        if len(batch_logs) >= 25:
            write_rows(DOWNLOAD_LOG, batch_logs)
            batch_logs = []
        time.sleep(0.2)
    if batch_logs:
        write_rows(DOWNLOAD_LOG, batch_logs)
    print("Done. Success by journal:")
    for journal, count in sorted(success_by_journal.items()):
        print(f"{journal}: {count}")


if __name__ == "__main__":
    main()
