import difflib
import json
from copy import deepcopy

import yaml

from config.settings import ORG
from src.evidence_collector import write_json
from src.validators.schema_validator import validate_json
from src.validators.status_validator import response_key


def propose(contract, run, directory):
    source = contract.operation(ORG)["responses"]
    original = yaml.safe_dump(source, allow_unicode=True, sort_keys=False)
    reason = "Canlı T02 kanıtında dokümante edilmemiş 404 doğrulanmadı."
    proposal = {}
    if response_key(source, 404):
        reason = "404 seçilen sözleşmede kapsanıyor."
    else:
        candidates = [reply for row in run["rows"] if row["id"] == "T02" and row["behavior"] == "PASS"
                      and "UNDOCUMENTED_STATUS" in row["documentation_checks"]
                      for reply in row["observations"] if reply["status"] == 404]
        if run["mode"] == "LIVE_GITHUB" and candidates:
            candidate = candidates[0]
            refs = contract.document.get("components", {}).get("responses", {})
            if "not_found" in refs:
                ref = "#/components/responses/not_found"
                body = candidate["body"]
                definition = contract.resolve({"$ref": ref})
                schema = definition.get("content", {}).get("application/json", {}).get("schema")
                if schema and not validate_json(contract, schema, body):
                    proposal = {"$ref": ref}
            if not proposal:
                body = candidate["body"]
                properties = {key: {"type": "string"} for key in ("message", "documentation_url", "status")
                              if isinstance(body.get(key), str)}
                proposal = {"description": "Organization not found", "content": {"application/json": {
                    "schema": {"type": "object", "properties": properties}}}}
            reason = "T02 canlı 404 kanıtına dayalı proje önerisi."
    revised = deepcopy(source)
    if proposal:
        revised["404"] = proposal
    revised_yaml = yaml.safe_dump(revised, allow_unicode=True, sort_keys=False)
    diff = "".join(difflib.unified_diff(original.splitlines(True), revised_yaml.splitlines(True),
                                         fromfile="seçilen OpenAPI", tofile="proje önerisi"))
    (directory / "documentation_diff.md").write_text(
        f"# OpenAPI düzeltme değerlendirmesi\n\n{reason}\n\n"
        + (f"```diff\n{diff}```\n" if diff else ""), encoding="utf-8")
    if proposal:
        path = ORG.replace("~", "~0").replace("/", "~1")
        write_json(directory / "documentation_patch.json", [
            {"op": "add", "path": f"/paths/{path}/get/responses/404", "value": proposal}
        ])
        # Full document keeps original response schemas and shared components resolvable.
        document = deepcopy(contract.document)
        document["paths"][ORG]["get"]["responses"]["404"] = proposal
        (directory / "corrected_documentation.yaml").write_text(
            "# Proje önerisi. GitHub’ın resmî dokümantasyonu değildir.\n"
            + json.dumps(document, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    return {"reason": reason, "original": original, "revised": revised_yaml, "diff": diff, "proposed": bool(proposal)}
