import os

import pytest

from config.settings import ENDPOINTS
from src.documentation_analyzer import Contract
from src.http_client import HttpClient
from src.scenarios.baseline import BASELINE
from src.test_runner import run

pytestmark = pytest.mark.skipif(os.getenv("RUN_LIVE_TESTS") != "1", reason="RUN_LIVE_TESTS=1 ile etkinleştirilir.")


def test_live_public_endpoints(tmp_path):
    cases = [next(case for case in BASELINE if case.endpoint == endpoint) for endpoint in ENDPOINTS]
    with HttpClient() as client:
        result = run(cases, Contract.load(), client, tmp_path)
    if any(row["environment"] == "rate limit" for row in result["rows"]):
        pytest.skip("GitHub istek kotası dolu.")
    assert all(row["behavior"] == "PASS" for row in result["rows"])
