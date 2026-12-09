import hashlib
import json
import re
import sys
from datetime import datetime, timezone
from pathlib import Path

import requests

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from config.settings import API_VERSION, ENDPOINTS, META, SPEC

RAW = "https://raw.githubusercontent.com/github/rest-api-description"
FILE = f"descriptions/api.github.com/api.github.com.{API_VERSION}.json"


def download():
    commit = None
    try:
        head = requests.get("https://api.github.com/repos/github/rest-api-description/commits/main", timeout=10)
        if head.ok:
            commit = head.json()["sha"]
    except (requests.RequestException, ValueError, KeyError):
        pass
    if not commit:
        try:
            feed = requests.get("https://github.com/github/rest-api-description/commits/main.atom", timeout=10)
            if feed.ok:
                match = re.search(r"<id>tag:github.com,[^<]+:Commit/([0-9a-f]{40})</id>", feed.text)
                if match:
                    commit = match[1]
        except requests.RequestException:
            pass
    url = f"{RAW}/{commit or 'main'}/{FILE}"
    response = requests.get(url, timeout=45)
    response.raise_for_status()
    data = response.json()
    for path in ENDPOINTS:
        data["paths"][path]["get"]
    metadata = {
        "source_url": url, "commit": commit,
        "downloaded_at": datetime.now(timezone.utc).isoformat(),
        "openapi": data["openapi"], "spec_version": data["info"]["version"],
        "sha256": hashlib.sha256(response.content).hexdigest(), "api_version": API_VERSION,
    }
    SPEC.parent.mkdir(parents=True, exist_ok=True)
    temp = SPEC.with_suffix(".tmp")
    temp.write_bytes(response.content)
    temp.replace(SPEC)
    META.write_text(json.dumps(metadata, indent=2) + "\n", encoding="utf-8")
    print(json.dumps(metadata, indent=2))


if __name__ == "__main__":
    try:
        download()
    except (requests.RequestException, ValueError, KeyError, OSError) as exc:
        sys.exit(f"OpenAPI indirilemedi ({type(exc).__name__}). Ağ erişimini ve resmî kaynak adresini kontrol edin.")
