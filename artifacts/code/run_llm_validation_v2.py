from __future__ import annotations

import csv
import json
import os
import time
import urllib.error
import urllib.request
from datetime import datetime, timezone
from pathlib import Path


ROOT = Path(__file__).resolve().parents[2]
IN_CSV = Path(os.environ.get("VALIDATION_INPUT", ROOT / "artifacts" / "validation" / "validation_passages_v1.csv"))
OUT_CSV = Path(os.environ.get("VALIDATION_OUTPUT", ROOT / "artifacts" / "validation" / "validation_results_v2_llm.csv"))
if not IN_CSV.is_absolute():
    IN_CSV = ROOT / IN_CSV
if not OUT_CSV.is_absolute():
    OUT_CSV = ROOT / OUT_CSV
RUN_LOG = OUT_CSV.with_name(f"{OUT_CSV.stem}_runlog.json")

API_URL = "https://api.openai.com/v1/responses"
MODEL = os.environ.get("OPENAI_MODEL", "gpt-5-mini")
TEMPERATURE = float(os.environ.get("OPENAI_TEMPERATURE", "0.2"))
LIMIT = int(os.environ.get("VALIDATION_LIMIT", "50"))
SLEEP_SECONDS = float(os.environ.get("OPENAI_REQUEST_SLEEP", "0.2"))


GENERIC_PROMPT = """You are an academic writing editor.

Revise the following passage for clarity, concision, and formal academic style.

Do not add new scientific claims, methods, variables, results, citations, or interpretations.
Preserve the original meaning and technical content.
Return only the revised passage.

Passage:
{passage}
"""

WATER_SKILL_PROMPT = """You are applying the Water Science AI Draft Revision Skill v1.

Task:
Revise the passage so that wording, phraseology, and claim framing better match water-science journal style.

Use these principles:
- Preserve scientific meaning, variables, methods, units, and uncertainty.
- Do not add methods, data, sites, mechanisms, or claims not present in the source.
- Keep approximately the same scope and information density as the source passage.
- Do not summarize the passage; revise sentence-level wording and phraseology.
- Diagnose AI-generic wording internally before revising, but do not output the diagnosis.
- Replace broad AI-style markers only when the replacement preserves meaning.
- Prefer concrete method/result/association/attribution framing when supported.
- Avoid turning association into causation.

Revision moves:
- For methods, prefer verbs such as used, applied, measured, monitored, estimated, quantified, simulated, evaluated, assessed, compared.
- For results, prefer frames such as results indicate, results suggest, X was measured, X was estimated, X varied with, X was associated with.
- For interpretation, prefer cautious frames such as may be attributed to, may reflect, is likely related to.
- Replace vague phrases such as complex interplay, significant implications, robust framework, methodology employed, and key findings reveal when they are unsupported or generic.

Return only the revised passage.

Passage:
{passage}
"""


def load_dotenv() -> None:
    for parent in [ROOT, *ROOT.parents]:
        env_path = parent / ".env"
        if not env_path.exists():
            continue
        for raw_line in env_path.read_text(encoding="utf-8").splitlines():
            line = raw_line.strip()
            if not line or line.startswith("#") or "=" not in line:
                continue
            key, value = line.split("=", 1)
            key = key.strip()
            value = value.strip().strip('"').strip("'")
            os.environ.setdefault(key, value)
        return


def extract_text(response: dict) -> str:
    if "output_text" in response and response["output_text"]:
        return str(response["output_text"]).strip()
    parts = []
    for item in response.get("output", []):
        if item.get("type") == "message":
            for content in item.get("content", []):
                if content.get("type") in {"output_text", "text"}:
                    parts.append(content.get("text", ""))
    return "\n".join(part.strip() for part in parts if part).strip()


def call_openai(prompt: str, api_key: str) -> tuple[str, dict]:
    payload = {
        "model": MODEL,
        "input": prompt,
        "max_output_tokens": 900,
    }
    if not MODEL.startswith("gpt-5"):
        payload["temperature"] = TEMPERATURE
    data = json.dumps(payload).encode("utf-8")
    request = urllib.request.Request(
        API_URL,
        data=data,
        headers={
            "Authorization": f"Bearer {api_key}",
            "Content-Type": "application/json",
        },
        method="POST",
    )
    with urllib.request.urlopen(request, timeout=120) as response:
        parsed = json.loads(response.read().decode("utf-8"))
    return extract_text(parsed), parsed


def main() -> None:
    load_dotenv()
    api_key = os.environ.get("OPENAI_API_KEY")
    run_info = {
        "status": "not_run",
        "reason": "",
        "model": MODEL,
        "temperature": TEMPERATURE,
        "limit": LIMIT,
        "date_utc": datetime.now(timezone.utc).isoformat(),
        "source": str(IN_CSV.relative_to(ROOT)),
        "output": str(OUT_CSV.relative_to(ROOT)),
    }
    if not api_key:
        run_info["reason"] = "OPENAI_API_KEY is not set in the environment."
        RUN_LOG.write_text(json.dumps(run_info, indent=2), encoding="utf-8")
        print(json.dumps(run_info, indent=2))
        return

    with IN_CSV.open("r", encoding="utf-8", newline="") as handle:
        rows = list(csv.DictReader(handle))[:LIMIT]

    out_rows = []
    errors = []
    for idx, row in enumerate(rows, start=1):
        passage = row["original_ai_passage"]
        try:
            generic, _ = call_openai(GENERIC_PROMPT.format(passage=passage), api_key)
            time.sleep(SLEEP_SECONDS)
            water, _ = call_openai(WATER_SKILL_PROMPT.format(passage=passage), api_key)
            time.sleep(SLEEP_SECONDS)
            row["generic_llm_revision"] = generic
            row["water_skill_revision"] = water
            row["llm_model"] = MODEL
            row["llm_temperature"] = TEMPERATURE
            row["llm_prompt_version"] = "validation-prompt-templates:v1"
            row["llm_generation_date_utc"] = run_info["date_utc"]
            out_rows.append(row)
            print(f"{idx}/{len(rows)} {row['validation_id']} complete")
        except urllib.error.HTTPError as exc:
            body = exc.read().decode("utf-8", errors="replace")
            errors.append({"validation_id": row.get("validation_id"), "error": body})
            print(f"{idx}/{len(rows)} {row.get('validation_id')} failed: {body}")
        except Exception as exc:
            errors.append({"validation_id": row.get("validation_id"), "error": str(exc)})
            print(f"{idx}/{len(rows)} {row.get('validation_id')} failed: {exc}")

    if out_rows:
        fieldnames = list(out_rows[0].keys())
        with OUT_CSV.open("w", encoding="utf-8", newline="") as handle:
            writer = csv.DictWriter(handle, fieldnames=fieldnames)
            writer.writeheader()
            writer.writerows(out_rows)

    run_info["status"] = "complete" if not errors and out_rows else "complete_with_errors"
    run_info["rows_written"] = len(out_rows)
    run_info["errors"] = errors
    RUN_LOG.write_text(json.dumps(run_info, indent=2), encoding="utf-8")
    print(json.dumps(run_info, indent=2))


if __name__ == "__main__":
    main()
