from dataclasses import asdict
from datetime import datetime, timezone
from uuid import uuid4

import requests

from config.settings import API_VERSION, ORG, ROOT
from src.evidence_collector import body_evidence, safe, write_json
from src.findings import classify
from src.http_client import rate_limited
from src.scenarios.baseline import BASELINE
from src.scenarios.extended import EXTENDED
from src.validators.behavior_validator import evaluate
from src.validators.parameter_validator import required_errors
from src.validators.schema_validator import compare_examples, evaluate_response
from src.validators.status_validator import response_key

ORDER = ("UNDOCUMENTED_STATUS", "SCHEMA_MISMATCH", "BEHAVIOR_MISMATCH",
         "DOCUMENTATION_AMBIGUITY", "NOT_EVALUATED", "COMPLIANT")


def select_cases(suite="all", endpoint=None, test_id=None):
    if test_id:
        return [case for case in BASELINE + EXTENDED if case.id == test_id]
    cases = {"all": BASELINE + EXTENDED, "baseline": BASELINE, "extended": EXTENDED}[suite]
    return [case for case in cases if endpoint is None or case.endpoint == endpoint]


def estimate(cases):
    return sum(len(case.inputs) + (len(case.inputs) if case.oracle == "pagination" else 0)
               for case in cases if case.oracle != "client")


def run(cases, contract, client, output=ROOT):
    run_id = datetime.now(timezone.utc).strftime("%Y%m%dT%H%M%SZ") + "-" + uuid4().hex[:10]
    rows = []
    stopped = False
    count = 0
    for case in cases:
        responses = contract.operation(case.endpoint)["responses"]
        inputs = [asdict(item) for item in case.inputs]
        observations, replies = [], []
        environment = None
        compliance = []
        consistency_violation = False
        if case.oracle == "client":
            missing = required_errors(contract, case.endpoint, case.inputs[0].path)
            behavior = "PASS" if case.argument in missing else "FAIL"
            actual = f"İstemci doğrulaması. Eksik alanlar {missing}. HTTP gönderilmedi."
            compliance = ["NOT_APPLICABLE"]
        elif stopped:
            behavior, actual, environment = "SKIPPED", "Rate limit sonrası yeni istek durduruldu.", "rate limit"
        else:
            attempts = 0
            while True:
                for request in case.inputs:
                    if required_errors(contract, case.endpoint, request.path):
                        environment = "İstek, zorunlu path parametresi nedeniyle oluşturulamadı"
                        break
                    count += 1
                    try:
                        reply = client.send(case.endpoint, request)
                    except requests.RequestException as exc:
                        environment = type(exc).__name__
                        observations.append({"input": asdict(request), "transport_error": environment})
                        break
                    replies.append(reply)
                    key = response_key(responses, reply.status)
                    schema, errors, examples = "NOT_EVALUATED", [], []
                    if rate_limited(reply):
                        stopped, environment = True, "rate limit"
                    elif reply.status in {401, 403, 407} or reply.status >= 500:
                        environment = f"HTTP {reply.status} erişim veya altyapı yanıtı"
                    elif 200 <= reply.status < 300 and not reply.headers.get("content-type", "").lower().startswith(
                        ("application/json", "application/vnd.github")
                    ) and client.mode == "LIVE_GITHUB" and not reply.headers.get("x-github-request-id"):
                        environment = "GitHub kaynaklı olduğu doğrulanamayan başarı yanıtı"
                    if environment is None:
                        if key is None:
                            compliance.append("UNDOCUMENTED_STATUS")
                        else:
                            response = contract.resolve(responses[key])
                            schema, errors = evaluate_response(contract, response, reply)
                            if reply.json_ok:
                                media = reply.headers.get("content-type", "").partition(";")[0].strip().lower()
                                examples = compare_examples(contract, response, media, reply.body)
                            compliance.append(schema if schema == "SCHEMA_MISMATCH" else
                                              "NOT_EVALUATED" if schema == "VALIDATOR_ERROR" else "COMPLIANT")
                    observations.append({
                        "input": asdict(request), "url": reply.url, "status": reply.status,
                        "headers": reply.headers, "body": body_evidence(reply), "elapsed_ms": reply.elapsed_ms,
                        "timestamp": reply.timestamp, "response_key": key, "schema": schema, "schema_errors": errors,
                        "example_comparison": examples,
                    })
                    if environment:
                        break
                if environment:
                    behavior = "INCONCLUSIVE" if stopped else "ERROR"
                    actual = environment
                    break
                behavior, actual = evaluate(case, replies[-len(case.inputs):], contract)
                if case.oracle == "pagination" and behavior == "FAIL":
                    consistency_violation = True
                if case.oracle != "pagination" or behavior != "INCONCLUSIVE" or attempts:
                    break
                attempts += 1
            if case.oracle == "pagination" and behavior == "INCONCLUSIVE" and attempts:
                actual += " Bir kez tekrarlandı. Canlı veri değişimi dışlanamadı."
            if behavior == "FAIL" and case.source == "OFFICIAL_DOCUMENTATION" and case.oracle in {"filter", "sort", "capacity"} and all(
                item["status"] == case.status for item in observations
            ):
                compliance.append("BEHAVIOR_MISMATCH")
            if case.oracle == "observe" or case.id in {"T08", "T09", "T10"}:
                compliance.append("DOCUMENTATION_AMBIGUITY")
        if environment:
            compliance.append("NOT_EVALUATED")
        documentation = next((key for key in ORDER if key in compliance), "NOT_APPLICABLE")
        row = {
            "id": case.id, "suite": "baseline" if case.id.startswith("T") else "extended",
            "endpoint": case.endpoint, "method": "GET", "title": case.title, "oracle": case.oracle,
            "inputs": inputs, "expected": case.expected, "expected_status": case.status,
            "source": case.source, "documented_statuses": list(responses),
            "statuses": [reply.status for reply in replies], "behavior": behavior, "actual": actual,
            "documentation": documentation, "documentation_checks": list(dict.fromkeys(compliance)),
            "observations": observations, "environment": environment, "consistency_violation": consistency_violation,
            "evidence": [], "api_version": contract.metadata.get("api_version", API_VERSION),
            "openapi_version": contract.version, "spec_sha256": contract.metadata.get("sha256"),
            "mode": client.mode, "client_only": case.oracle == "client",
        }
        if observations:
            relative = f"evidence/{run_id}/{case.id}.json"
            row["evidence"].append(relative)
        row = safe(row, getattr(client, "token", None))
        if observations:
            write_json(output / relative, row)
        rows.append(row)
    findings = [finding for row in rows for finding in classify(row, contract.metadata)]
    return {"run_id": run_id, "mode": client.mode, "metadata": contract.metadata,
            "http_attempts": count, "max_http_attempts": estimate(cases), "rows": rows, "findings": findings}
