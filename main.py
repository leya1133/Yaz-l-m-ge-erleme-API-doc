import argparse
import sys

from config.settings import ENDPOINTS, ROOT
from src.documentation_analyzer import Contract
from src.http_client import HttpClient
from src.report_generator import inventory, report
from src.test_runner import estimate, run, select_cases


def main():
    parser = argparse.ArgumentParser(description="GitHub OpenAPI sözleşme testi")
    choice = parser.add_mutually_exclusive_group()
    choice.add_argument("--suite", choices=("all", "baseline", "extended"))
    choice.add_argument("--test", type=str.upper)
    choice.add_argument("--inventory", action="store_true")
    parser.add_argument("--endpoint", choices=ENDPOINTS)
    args = parser.parse_args()
    try:
        contract = Contract.load()
        if args.inventory:
            inventory(contract, ROOT / "reports" / "inventory")
            return 0
        if not (args.suite or args.test or args.endpoint):
            parser.print_help()
            return 0
        selected = select_cases(args.suite or "all", args.endpoint, args.test)
        if not selected:
            parser.error("Seçili senaryo bulunamadı.")
        print(f"{len(selected)} senaryo, en fazla {estimate(selected)} HTTP isteği.")
        with HttpClient() as client:
            result = run(selected, contract, client)
        path = report(contract, result)
        for row in result["rows"]:
            print(f"{row['id']} {row['behavior']:12} {row['documentation']:25} {row['actual']}")
        print(f"{result['http_attempts']} HTTP denemesi. Rapor: {path}")
        statuses = result["statistics"]["behavior"]
        return 2 if statuses["ERROR"] else int(bool(statuses["FAIL"]))
    except (OSError, ValueError, KeyError) as exc:
        print(f"Çalıştırma sorunu: {exc}", file=sys.stderr)
        return 2


if __name__ == "__main__":
    sys.exit(main())
