import json
import re
from pathlib import Path

SECRET_KEYS = re.compile(r"token|authorization|password|secret|cookie|email|private_key", re.I)
IP_PATTERN = re.compile(r"\b(?:[0-9]{1,3}\.){3}[0-9]{1,3}\b")
TOKEN_PATTERN = re.compile(r"\b(?:gh[pousr]_[A-Za-z0-9_]+|github_pat_[A-Za-z0-9_]+)\b")


def safe(value, token=None):
    if isinstance(value, str):
        value = value.replace(token, "[REDACTED]") if token else value
        value = TOKEN_PATTERN.sub("[REDACTED]", value)
        if "rate limit exceeded for " in value.casefold():
            value = IP_PATTERN.sub("[REDACTED]", value)
        return value
    if isinstance(value, dict):
        return {k: "[REDACTED]" if SECRET_KEYS.search(k) else safe(v, token) for k, v in value.items()}
    if isinstance(value, (list, tuple)):
        return [safe(item, token) for item in value]
    return value


def write_json(path, data):
    path = Path(path)
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(json.dumps(data, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")


def body_evidence(reply):
    if not reply.json_ok:
        return {"non_json_excerpt": str(reply.body)[:400]}
    if isinstance(reply.body, list) and len(reply.body) > 10:
        return {"record_count": len(reply.body), "items_preview": reply.body[:3],
                "ordered_ids": [item.get("id") if isinstance(item, dict) else None for item in reply.body]}
    return reply.body
