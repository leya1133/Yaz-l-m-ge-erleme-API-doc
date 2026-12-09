from datetime import datetime, timezone
from time import perf_counter

import requests

from config.settings import API_VERSION, GITHUB, settings
from src.models import Reply
from src.validators.parameter_validator import render_path

SAFE_HEADERS = {
    "content-type", "x-ratelimit-limit", "x-ratelimit-remaining", "x-ratelimit-reset",
    "x-ratelimit-resource", "retry-after", "x-github-request-id",
    "x-github-api-version-selected", "date", "link",
}


def rate_limited(reply):
    if reply.status == 429:
        return True
    if reply.status != 403:
        return False
    message = str(reply.body.get("message", "")) if isinstance(reply.body, dict) else ""
    return bool(reply.headers.get("x-ratelimit-remaining") == "0"
                or reply.headers.get("retry-after") or "rate limit" in message.casefold())


class HttpClient:
    def __init__(self):
        self.base, self.timeout, self.token = settings()
        self.mode = "LIVE_GITHUB" if self.base == GITHUB else "CUSTOM_ENDPOINT"
        self.session = requests.Session()
        self.session.trust_env = False
        self.session.headers.update({
            "Accept": "application/vnd.github+json",
            "User-Agent": "api-documentation-testing-ymu415",
            "X-GitHub-Api-Version": API_VERSION,
        })
        if self.token:
            self.session.headers["Authorization"] = f"Bearer {self.token}"

    def __enter__(self):
        return self

    def __exit__(self, *_):
        self.session.close()

    def send(self, endpoint, request):
        url = self.base + render_path(endpoint, request.path)
        timestamp = datetime.now(timezone.utc).isoformat()
        start = perf_counter()
        response = self.session.get(url, params=request.query, timeout=self.timeout, allow_redirects=False)
        elapsed = round((perf_counter() - start) * 1000, 2)
        try:
            body = response.json()
            json_ok = True
        except ValueError:
            body = response.text
            json_ok = False
        headers = {k.lower(): v for k, v in response.headers.items() if k.lower() in SAFE_HEADERS}
        return Reply(response.url, response.status_code, headers, body, json_ok, elapsed, timestamp)
