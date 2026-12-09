import csv
import json
from collections import Counter

from config.settings import ROOT
from src.documentation_fixer import propose
from src.evidence_collector import write_json


def cell(value):
    return str(value).replace("|", "\\|").replace("\n", " ").replace("\r", "")


def table(headings, rows):
    result = ["| " + " | ".join(headings) + " |", "| " + " | ".join("---" for _ in headings) + " |"]
    result.extend("| " + " | ".join(map(cell, row)) + " |" for row in rows)
    return "\n".join(result) + "\n"


def inventory(contract, directory):
    directory.mkdir(parents=True, exist_ok=True)
    items = contract.inventory()
    write_json(directory / "documentation.json", {"metadata": contract.metadata, "operations": items})
    lines = ["# Seçilen OpenAPI işlemleri", ""]
    for item in items:
        lines.extend([f"## GET {item['path']}", "", item["operation_id"] or "Tanımlanmamış",
                      "", item["description"] or "Tanımlanmamış", ""])
        params = []
        for param in item["parameters"]:
            schema = param.get("schema", {})
            params.append([param["name"], param["in"], param.get("required", False),
                           *[schema.get(key, "Tanımlanmamış") for key in
                             ("type", "enum", "default", "minimum", "maximum")],
                           param.get("description", "Tanımlanmamış")])
        lines.append(table(["Parametre", "Konum", "Zorunlu", "Tip", "Enum", "Varsayılan",
                            "Minimum", "Maksimum", "Açıklama"], params))
        lines.append(table(["HTTP", "Açıklama", "İçerik türleri", "JSON şeması ve örnekler"],
                           [[code, response.get("description", "Tanımlanmamış"),
                             ", ".join(response.get("content", {})) or "Tanımlanmamış",
                             "documentation.json"] for code, response in item["responses"].items()]))
        lines.extend([f"İstek gövdesi: {'documentation.json' if item['request_body'] else 'Tanımlanmamış'}", ""])
    (directory / "documentation.md").write_text("\n".join(lines), encoding="utf-8")


def statistics(run):
    rows = run["rows"]
    behavior = Counter(row["behavior"] for row in rows)
    docs = Counter(row["documentation"] for row in rows)
    evaluated = len(rows) - docs["NOT_APPLICABLE"] - docs["NOT_EVALUATED"]
    categories = Counter(f["category"] for f in run["findings"])
    return {
        "scenarios": len(rows), "suites": dict(Counter(row["suite"] for row in rows)),
        "http_attempts": run["http_attempts"], "http_responses": sum(len(row["statuses"]) for row in rows),
        "max_http_attempts": run["max_http_attempts"], "client_checks": sum(row["client_only"] for row in rows),
        "behavior": {key: behavior[key] for key in ("PASS", "FAIL", "INCONCLUSIVE", "SKIPPED", "ERROR")},
        "documentation": dict(docs), "compliance_numerator": docs["COMPLIANT"],
        "compliance_denominator": evaluated, "findings": dict(categories),
        "endpoints": dict(Counter(row["endpoint"] for row in rows)),
        "categories": dict(Counter(row["oracle"] for row in rows)),
    }


def report(contract, run, output=ROOT):
    directory = output / "reports" / run["run_id"]
    inventory(contract, directory)
    run["statistics"] = statistics(run)
    run["proposal"] = propose(contract, run, directory)
    write_json(directory / "results.json", run)
    headings = ["Test ID", "Endpoint", "Test girdisi", "Dokümantasyonda beklenen", "API’de gerçekleşen",
                "API davranış sonucu", "Dokümantasyon uyumluluğu", "Kanıt"]
    rows = [[r["id"], r["endpoint"], json.dumps(r["inputs"], ensure_ascii=False),
             f"HTTP {r['documented_statuses']} | {r['source']}: {r['expected']}",
             f"HTTP {r['statuses']} | {r['actual']}", r["behavior"], r["documentation"], ", ".join(r["evidence"])]
            for r in run["rows"]]
    with (directory / "comparison.csv").open("w", newline="", encoding="utf-8-sig") as destination:
        writer = csv.writer(destination)
        writer.writerow(headings)
        writer.writerows(rows)
    write_json(directory / "comparison.json", [dict(zip(headings, row)) for row in rows])
    (directory / "comparison.md").write_text(
        f"# Test karşılaştırması\n\nOrtam: {run['mode']}\n\n" + table(headings, rows)
        + "\nUyumluluk oranı paydası, değerlendirilebilir senaryolardır.\n\n"
        + "```json\n" + json.dumps(run["statistics"], ensure_ascii=False, indent=2) + "\n```\n",
        encoding="utf-8")
    return directory
