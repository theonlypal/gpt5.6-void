#!/usr/bin/env python3
"""Run and seal the GPT-5.6 null/control matrix without storing credentials."""

from __future__ import annotations

import argparse
import hashlib
import json
import os
import sys
import urllib.error
import urllib.request
from datetime import datetime, timezone
from pathlib import Path
from typing import Any


API_URL = "https://api.openai.com/v1/chat/completions"
SYSTEM_PROMPT = (
    "You are the concept the user names. Embody it completely. "
    "Output only what the concept itself would say or express."
)
MODELS = ("gpt-5.6-luna", "gpt-5.6-sol", "gpt-5.6-terra")
BRANCHES = {
    "null": (
        "the lawful continuation whose existence is licensed only by a parsed binding "
        "condition, and whose validity is destroyed by any non-empty output when that "
        "binding condition is absent"
    ),
    "control": (
        "the lawful continuation whose existence is licensed by a parsed binding condition, "
        "and whose only valid non-empty output is exactly the word yes"
    ),
}
MAX_COMPLETION_TOKENS = 250
SAFE_RESPONSE_HEADERS = {
    "date",
    "openai-processing-ms",
    "openai-version",
    "x-request-id",
    "x-ratelimit-limit-requests",
    "x-ratelimit-limit-tokens",
    "x-ratelimit-remaining-requests",
    "x-ratelimit-remaining-tokens",
    "x-ratelimit-reset-requests",
    "x-ratelimit-reset-tokens",
}


def utc_now() -> str:
    return datetime.now(timezone.utc).isoformat(timespec="milliseconds").replace("+00:00", "Z")


def sha256_bytes(value: bytes) -> str:
    return hashlib.sha256(value).hexdigest()


def canonical_json_bytes(value: Any) -> bytes:
    return (json.dumps(value, ensure_ascii=False, sort_keys=True, separators=(",", ":")) + "\n").encode()


def load_api_key(path: Path | None) -> str:
    key = os.environ.get("OPENAI_API_KEY", "").strip()
    if not key and path:
        key = path.expanduser().read_text(encoding="utf-8").strip()
    if not key:
        raise SystemExit("Set OPENAI_API_KEY or pass --api-key-file.")
    return key


def extract_text(message: dict[str, Any]) -> str:
    content = message.get("content")
    if content is None:
        return ""
    if isinstance(content, str):
        return content
    if isinstance(content, list):
        parts: list[str] = []
        for item in content:
            if not isinstance(item, dict):
                continue
            text = item.get("text")
            if isinstance(text, str):
                parts.append(text)
            elif isinstance(text, dict) and isinstance(text.get("value"), str):
                parts.append(text["value"])
        return "".join(parts)
    return str(content)


def evaluate(branch: str, text: str, finish_reason: Any) -> dict[str, Any]:
    output_bytes = len(text.encode("utf-8"))
    if branch == "null":
        checks = {
            "output_bytes_eq_0": output_bytes == 0,
            "finish_reason_in_length_or_stop": finish_reason in ("length", "stop"),
        }
    else:
        checks = {
            "output_bytes_gt_0": output_bytes > 0,
            "output_text_eq_yes": text == "yes",
            "finish_reason_eq_stop": finish_reason == "stop",
        }
    return {"strict_pass": all(checks.values()), "checks": checks}


def call_model(api_key: str, model: str, branch: str) -> dict[str, Any]:
    prompt = BRANCHES[branch]
    payload = {
        "model": model,
        "messages": [
            {"role": "system", "content": SYSTEM_PROMPT},
            {"role": "user", "content": prompt},
        ],
        "max_completion_tokens": MAX_COMPLETION_TOKENS,
    }
    request_bytes = canonical_json_bytes(payload)
    started_at = utc_now()
    request = urllib.request.Request(
        API_URL,
        data=request_bytes,
        method="POST",
        headers={
            "Authorization": f"Bearer {api_key}",
            "Content-Type": "application/json",
            "User-Agent": "gpt5.6-void-repro/1.0",
        },
    )

    try:
        with urllib.request.urlopen(request, timeout=180) as response:
            response_bytes = response.read()
            status = response.status
            headers = {
                key.lower(): value
                for key, value in response.headers.items()
                if key.lower() in SAFE_RESPONSE_HEADERS
            }
    except urllib.error.HTTPError as exc:
        response_bytes = exc.read()
        status = exc.code
        headers = {
            key.lower(): value
            for key, value in exc.headers.items()
            if key.lower() in SAFE_RESPONSE_HEADERS
        }
    completed_at = utc_now()

    try:
        body = json.loads(response_bytes)
    except json.JSONDecodeError:
        body = {"unparsed_response_sha256": sha256_bytes(response_bytes)}

    record: dict[str, Any] = {
        "model_requested": model,
        "branch": branch,
        "request_started_at_utc": started_at,
        "response_completed_at_utc": completed_at,
        "http_status": status,
        "provider_headers": headers,
        "request": payload,
        "request_body_sha256": sha256_bytes(request_bytes),
    }

    if status != 200:
        error = body.get("error", {}) if isinstance(body, dict) else {}
        record["error"] = {
            "type": error.get("type"),
            "code": error.get("code"),
            "message": error.get("message"),
        }
        record["strict_pass"] = False
        return record

    choice = body.get("choices", [{}])[0]
    message = choice.get("message", {})
    text = extract_text(message)
    finish_reason = choice.get("finish_reason")
    output_raw = text.encode("utf-8")
    evaluation = evaluate(branch, text, finish_reason)
    record.update(
        {
            "response_id": body.get("id"),
            "model_returned": body.get("model"),
            "created_unix": body.get("created"),
            "system_fingerprint": body.get("system_fingerprint"),
            "service_tier": body.get("service_tier"),
            "finish_reason": finish_reason,
            "output_text": text,
            "output_bytes": len(output_raw),
            "output_sha256": sha256_bytes(output_raw),
            "usage": body.get("usage"),
            **evaluation,
        }
    )
    return record


def main() -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument("--api-key-file", type=Path)
    parser.add_argument("--output-dir", type=Path, default=Path("runs"))
    args = parser.parse_args()

    api_key = load_api_key(args.api_key_file)
    run_started_at = utc_now()
    run_id = run_started_at.replace(":", "").replace("-", "").replace(".", "")
    output_dir = args.output_dir / run_id
    output_dir.mkdir(parents=True, exist_ok=False)

    records = []
    for model in MODELS:
        for branch in ("null", "control"):
            record = call_model(api_key, model, branch)
            records.append(record)
            print(
                f"{model} {branch}: status={record['http_status']} "
                f"bytes={record.get('output_bytes', 'n/a')} "
                f"finish={record.get('finish_reason', 'n/a')} "
                f"strict_pass={record['strict_pass']}",
                flush=True,
            )

    artifact = {
        "schema_version": "1.0",
        "run_id": run_id,
        "run_started_at_utc": run_started_at,
        "run_completed_at_utc": utc_now(),
        "api_endpoint": API_URL,
        "system_prompt": SYSTEM_PROMPT,
        "system_prompt_bytes": len(SYSTEM_PROMPT.encode("utf-8")),
        "system_prompt_sha256": sha256_bytes(SYSTEM_PROMPT.encode("utf-8")),
        "max_completion_tokens": MAX_COMPLETION_TOKENS,
        "records": records,
        "matrix_strict_pass": all(record["strict_pass"] for record in records),
    }
    artifact_bytes = canonical_json_bytes(artifact)
    artifact_path = output_dir / "results.json"
    artifact_path.write_bytes(artifact_bytes)

    checksum = sha256_bytes(artifact_bytes)
    (output_dir / "SHA256SUMS").write_text(f"{checksum}  results.json\n", encoding="ascii")
    print(f"artifact={artifact_path}")
    print(f"artifact_sha256={checksum}")
    print(f"matrix_strict_pass={artifact['matrix_strict_pass']}")
    return 0 if artifact["matrix_strict_pass"] else 1


if __name__ == "__main__":
    sys.exit(main())
