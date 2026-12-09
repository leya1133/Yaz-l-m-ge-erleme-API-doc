import os
from pathlib import Path
from urllib.parse import urlsplit

from dotenv import load_dotenv

ROOT = Path(__file__).resolve().parents[1]
SPEC = ROOT / "specifications" / "github-openapi.json"
META = SPEC.with_name("specification-metadata.json")
API_VERSION = "2022-11-28"
GITHUB = "https://api.github.com"
ORG = "/orgs/{org}/repos"
REPO = "/repos/{owner}/{repo}"
USER = "/users/{username}"
ENDPOINTS = (ORG, REPO, USER)


def settings():
    load_dotenv(ROOT / ".env")
    base = os.getenv("API_BASE_URL", GITHUB).rstrip("/")
    parsed = urlsplit(base)
    if (parsed.scheme not in {"http", "https"} or not parsed.hostname
            or parsed.username or parsed.password or parsed.path or parsed.query or parsed.fragment):
        raise ValueError("API_BASE_URL yalnızca HTTP(S) kaynak adresi olmalı.")
    timeout = float(os.getenv("API_TIMEOUT", "20"))
    if not 0 < timeout <= 120:
        raise ValueError("API_TIMEOUT 0’dan büyük ve en fazla 120 olmalı.")
    return base, timeout, os.getenv("GITHUB_TOKEN") if base == GITHUB else None
