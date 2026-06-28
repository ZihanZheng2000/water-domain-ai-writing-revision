from __future__ import annotations

import csv
import json
import time
import urllib.parse
from pathlib import Path

import requests

from corpus_config import (
    ARTICLES_PER_JOURNAL,
    CANDIDATES_PER_JOURNAL,
    GENERAL_EXCLUSION_TERMS,
    JOURNALS,
    OPENALEX_MAILTO,
    SELECT_FIELDS,
    YEAR_FROM,
    YEAR_TO,
)


ROOT = Path(__file__).resolve().parents[2]
OUT_DIR = ROOT / "artifacts" / "corpus"
RAW_META_DIR = OUT_DIR / "metadata_raw"
METADATA_CSV = OUT_DIR / "metadata.csv"
SOURCES_CSV = OUT_DIR / "sources.csv"
FAILURES_CSV = OUT_DIR / "metadata_failures.csv"


def openalex_get(endpoint: str, params: dict, retries: int = 3) -> dict:
    params = dict(params)
    if OPENALEX_MAILTO:
        params["mailto"] = OPENALEX_MAILTO
    url = f"https://api.openalex.org/{endpoint}"
    last_error = None
    for attempt in range(1, retries + 1):
        try:
            response = requests.get(url, params=params, timeout=30)
            response.raise_for_status()
            return response.json()
        except Exception as exc:
            last_error = exc
            time.sleep(2 * attempt)
    raise RuntimeError(f"OpenAlex request failed after {retries} retries: {last_error}")


def reconstruct_abstract(inverted_index: dict | None) -> str:
    if not inverted_index:
        return ""
    positions: list[tuple[int, str]] = []
    for word, indexes in inverted_index.items():
        for index in indexes:
            positions.append((index, word))
    return " ".join(word for _, word in sorted(positions))


def first_author_country(work: dict) -> str:
    authorships = work.get("authorships") or []
    if not authorships:
        return ""
    countries = authorships[0].get("countries") or []
    return countries[0] if countries else ""


def location_urls(work: dict) -> tuple[str, str, str]:
    primary = work.get("primary_location") or {}
    landing = primary.get("landing_page_url") or ""
    pdf = primary.get("pdf_url") or ""
    source_url = landing or pdf
    if not pdf:
        for loc in work.get("locations") or []:
            pdf = loc.get("pdf_url") or ""
            if pdf:
                break
    return landing, pdf, source_url


def title_has_excluded_topic(title: str) -> bool:
    lowered = title.lower()
    return any(term in lowered for term in GENERAL_EXCLUSION_TERMS)


def concept_names(work: dict, limit: int = 10) -> str:
    concepts = work.get("concepts") or []
    names = [c.get("display_name", "") for c in concepts[:limit] if c.get("display_name")]
    return "; ".join(names)


def should_keep(work: dict, corpus_subgroup: str) -> tuple[bool, str]:
    title = work.get("title") or ""
    if corpus_subgroup == "general_academic" and title_has_excluded_topic(title):
        return False, "excluded_general_title_keyword"
    return True, ""


def collect_for_journal(spec) -> tuple[list[dict], list[dict]]:
    rows: list[dict] = []
    failures: list[dict] = []
    cursor = "*"
    per_page = 200
    seen = set()
    while len(rows) < CANDIDATES_PER_JOURNAL:
        filters = [
            f"primary_location.source.id:{spec.openalex_source_id}",
            f"from_publication_date:{YEAR_FROM}-01-01",
            f"to_publication_date:{YEAR_TO}-12-31",
            "type:article",
            "is_oa:true",
        ]
        params = {
            "filter": ",".join(filters),
            "per-page": per_page,
            "cursor": cursor,
            "select": SELECT_FIELDS,
            "sort": "publication_date:desc",
        }
        data = openalex_get("works", params)
        RAW_META_DIR.mkdir(parents=True, exist_ok=True)
        raw_path = RAW_META_DIR / f"{spec.corpus_subgroup}_{safe_name(spec.journal)}_{len(rows)}.json"
        raw_path.write_text(json.dumps(data, ensure_ascii=False, indent=2), encoding="utf-8")
        results = data.get("results") or []
        if not results:
            break
        for work in results:
            work_id = work.get("id") or ""
            if work_id in seen:
                continue
            seen.add(work_id)
            keep, reason = should_keep(work, spec.corpus_subgroup)
            if not keep:
                failures.append(
                    {
                        "corpus_subgroup": spec.corpus_subgroup,
                        "journal": spec.journal,
                        "openalex_id": work_id,
                        "title": work.get("title") or "",
                        "reason": reason,
                    }
                )
                continue
            landing, pdf, source_url = location_urls(work)
            abstract = reconstruct_abstract(work.get("abstract_inverted_index"))
            oa = work.get("open_access") or {}
            rows.append(
                {
                    "corpus_group": spec.corpus_group,
                    "corpus_subgroup": spec.corpus_subgroup,
                    "journal": spec.journal,
                    "openalex_source_id": spec.openalex_source_id,
                    "issn_l": spec.issn_l,
                    "openalex_id": work_id,
                    "doi": work.get("doi") or "",
                    "title": work.get("title") or "",
                    "year": work.get("publication_year") or "",
                    "publication_date": work.get("publication_date") or "",
                    "article_type": work.get("type") or "",
                    "is_oa": oa.get("is_oa", ""),
                    "oa_status": oa.get("oa_status", ""),
                    "landing_page_url": landing,
                    "pdf_url": pdf,
                    "url": source_url,
                    "text_scope": "pending",
                    "text_source_format": "pending",
                    "section_parse_quality": "pending",
                    "first_author_country": first_author_country(work),
                    "concepts": concept_names(work),
                    "abstract": abstract,
                    "retrieval_note": spec.retrieval_note,
                    "notes": "",
                }
            )
            if len(rows) >= CANDIDATES_PER_JOURNAL:
                break
        cursor = (data.get("meta") or {}).get("next_cursor")
        if not cursor:
            break
        time.sleep(0.15)
    return rows, failures


def safe_name(value: str) -> str:
    keep = [ch.lower() if ch.isalnum() else "_" for ch in value]
    return "_".join("".join(keep).split("_"))


def write_csv(path: Path, rows: list[dict], fieldnames: list[str] | None = None) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    if not fieldnames:
        fieldnames = sorted({key for row in rows for key in row})
    with path.open("w", encoding="utf-8", newline="") as handle:
        writer = csv.DictWriter(handle, fieldnames=fieldnames)
        writer.writeheader()
        for row in rows:
            writer.writerow(row)


def main() -> None:
    OUT_DIR.mkdir(parents=True, exist_ok=True)
    all_rows: list[dict] = []
    all_failures: list[dict] = []
    source_rows = []
    for spec in JOURNALS:
        print(f"Collecting {spec.corpus_subgroup}: {spec.journal}")
        rows, failures = collect_for_journal(spec)
        print(f"  kept={len(rows)} skipped={len(failures)}")
        all_rows.extend(rows)
        all_failures.extend(failures)
        source_rows.append(
            {
                "corpus_group": spec.corpus_group,
                "corpus_subgroup": spec.corpus_subgroup,
                "journal": spec.journal,
                "openalex_source_id": spec.openalex_source_id,
                "issn_l": spec.issn_l,
                "target_articles": ARTICLES_PER_JOURNAL,
                "candidate_target": CANDIDATES_PER_JOURNAL,
                "retrieval_note": spec.retrieval_note,
                "collected_articles": len(rows),
            }
        )
    metadata_fields = [
        "corpus_group",
        "corpus_subgroup",
        "journal",
        "openalex_source_id",
        "issn_l",
        "openalex_id",
        "doi",
        "title",
        "year",
        "publication_date",
        "article_type",
        "is_oa",
        "oa_status",
        "landing_page_url",
        "pdf_url",
        "url",
        "text_scope",
        "text_source_format",
        "section_parse_quality",
        "first_author_country",
        "concepts",
        "abstract",
        "retrieval_note",
        "notes",
    ]
    write_csv(METADATA_CSV, all_rows, metadata_fields)
    write_csv(SOURCES_CSV, source_rows)
    write_csv(FAILURES_CSV, all_failures)
    print(f"Wrote {len(all_rows)} records to {METADATA_CSV}")
    print(f"Wrote {len(all_failures)} skipped records to {FAILURES_CSV}")


if __name__ == "__main__":
    main()
