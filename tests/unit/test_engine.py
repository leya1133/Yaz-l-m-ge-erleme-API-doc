from pathlib import Path
import json

import pytest
import requests

from config.settings import ORG, USER
from src.documentation_analyzer import Contract
from src.http_client import rate_limited
from src.models import Reply
from src.report_generator import statistics
from src.scenarios.baseline import BASELINE
from src.test_runner import estimate, run, select_cases
from src.validators.behavior_validator import pagination_problem, sorting
from src.validators.schema_validator import validate_json
from src.validators.status_validator import response_key


@pytest.fixture
def contract():
    fixture = Path(__file__).parents[1] / "fixtures" / "mini_openapi.json"
    return Contract(json.loads(fixture.read_text(encoding="utf-8")))


class MockClient:
    mode = "MOCK"

    def __init__(self, *replies):
        self.replies = iter(replies)

    def send(self, *_):
        reply = next(self.replies)
        if isinstance(reply, Exception):
            raise reply
        return reply


def reply(status, body, headers=None, json_ok=True):
    return Reply("https://api.github.com/example", status,
                 {"content-type": "application/json", **(headers or {})},
                 body, json_ok, 1, "MOCK")


@pytest.mark.parametrize("prepared,expected", [
    (reply(200, [{"id": 1, "full_name": "github/docs", "owner": {"login": "github"}}]), "COMPLIANT"),
    (reply(200, {"id": 1}), "SCHEMA_MISMATCH"),
    (reply(200, [{}]), "SCHEMA_MISMATCH"),
    (reply(200, "<broken JSON>", json_ok=False), "SCHEMA_MISMATCH"),
])
def test_json_contract(contract, tmp_path, prepared, expected):
    outcome = run([BASELINE[0]], contract, MockClient(prepared), tmp_path)
    assert outcome["rows"][0]["documentation"] == expected
    assert outcome["mode"] == "MOCK"


@pytest.mark.parametrize("documented", [False, True])
def test_behavior_pass_for_404(contract, tmp_path, documented):
    if documented:
        contract.operation(ORG)["responses"]["404"] = {"$ref": "#/components/responses/NotFound"}
    row = run([BASELINE[1]], contract, MockClient(reply(404, {"message": "Not Found"})), tmp_path)["rows"][0]
    assert row["behavior"] == "PASS"
    assert row["documentation"] == ("COMPLIANT" if documented else "UNDOCUMENTED_STATUS")


@pytest.mark.parametrize("status,headers,message,expected", [
    (403, {}, "Forbidden", False),
    (403, {"x-ratelimit-remaining": "0", "x-ratelimit-reset": "123"}, "Forbidden", True),
    (403, {"retry-after": "60"}, "Forbidden", True),
    (403, {}, "Secondary rate limit", True),
    (429, {}, "", True),
    (200, {"x-ratelimit-remaining": "0"}, "", False),
])
def test_rate_limit(status, headers, message, expected):
    assert rate_limited(reply(status, {"message": message}, headers)) is expected


def test_stops_after_rate_limit_but_runs_local_validation(contract, tmp_path):
    result = run([BASELINE[0], BASELINE[1], BASELINE[6]], contract,
                 MockClient(reply(429, {})), tmp_path)
    assert result["http_attempts"] == 1
    assert [row["behavior"] for row in result["rows"]] == ["INCONCLUSIVE", "SKIPPED", "PASS"]
    assert statistics(result)["compliance_denominator"] == 0


def test_timeout_is_infrastructure_error(contract, tmp_path):
    row = run([BASELINE[0]], contract, MockClient(requests.Timeout("secret detail")), tmp_path)["rows"][0]
    assert (row["behavior"], row["documentation"]) == ("ERROR", "NOT_EVALUATED")
    assert "secret detail" not in str(row)


def test_timestamp_order_failure():
    assert sorting([{"created_at": "2024-02-05T00:00:00Z"},
                    {"created_at": "2024-01-05T00:00:00Z"}], ("created_at", "asc"))[0] == "FAIL"


def test_repeated_ids():
    assert "yinelenen" in pagination_problem([[1, 2], [2, 3], [1, 2, 3]])
    assert pagination_problem([[1, 2], [3, 4], [1, 2, 3, 4]]) is None


def test_required_path_uses_contract(contract, tmp_path):
    case = BASELINE[6]
    result = run([case], contract, MockClient(), tmp_path)
    assert result["http_attempts"] == 0
    assert result["rows"][0]["documentation"] == "NOT_APPLICABLE"
    assert result["rows"][0]["evidence"] == []
    contract.operation(USER)["parameters"][0]["required"] = False
    assert run([case], contract, MockClient(), tmp_path)["rows"][0]["behavior"] == "FAIL"


def test_ref_nullable_and_nested_arrays(contract):
    schema = {"type": "array", "items": {"$ref": "#/components/schemas/Repo"}}
    assert validate_json(contract, schema, [{"id": 2, "name": None}]) == []
    assert validate_json(contract, schema, [{"id": "2"}])[0]["path"] == "$[0].id"


def test_openapi31():
    contract = Contract({"openapi": "3.1.0"})
    assert validate_json(contract, {"type": ["string", "null"]}, None) == []


def test_exact_range_default():
    responses = {"404": {}, "4XX": {}, "default": {}}
    assert [response_key(responses, status) for status in (404, 422, 301)] == ["404", "4XX", "default"]
    assert response_key({}, 404) is None


def test_default_response_is_documented(contract, tmp_path):
    contract.operation(ORG)["responses"]["default"] = {"$ref": "#/components/responses/NotFound"}
    row = run([BASELINE[1]], contract, MockClient(reply(404, {"message": "Not Found"})), tmp_path)["rows"][0]
    assert row["observations"][0]["response_key"] == "default"
    assert row["documentation"] == "COMPLIANT"


def test_registry_counts():
    assert len(select_cases("baseline")) == 12
    assert sum(case.oracle != "client" for case in BASELINE) == 11
    assert estimate(BASELINE) == 13
    assert len({case.id for case in select_cases()}) == len(select_cases())


def test_documentation_examples_are_informational(contract, tmp_path):
    media = contract.operation(ORG)["responses"]["200"]["content"]["application/json"]
    media["examples"] = {"illustrative": {"value": [{"id": 99, "name": "example"}]}}
    body = [{"id": 1, "full_name": "github/docs", "owner": {"login": "github"}}]
    row = run([BASELINE[0]], contract, MockClient(reply(200, body)), tmp_path)["rows"][0]
    assert row["documentation"] == "COMPLIANT"
    assert row["observations"][0]["example_comparison"][0]["example_only_keys"] == ["name"]
