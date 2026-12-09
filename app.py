import json

import pandas as pd
import streamlit as st

from config.settings import ENDPOINTS, ROOT
from src.documentation_analyzer import Contract
from src.http_client import HttpClient
from src.report_generator import report
from src.scenarios.baseline import BASELINE
from src.scenarios.extended import EXTENDED
from src.test_runner import estimate, run, select_cases

st.set_page_config(page_title="API Dokümantasyon Testi", layout="wide")
st.title("API Dokümantasyon Testi")

try:
    contract = Contract.load()
except (OSError, ValueError, KeyError) as exc:
    st.error(str(exc))
    st.stop()

pages = ("Genel Bakış", "API Dokümantasyonu", "Test Çalıştırma", "Test Sonuçları",
         "Dokümantasyon Tutarsızlıkları", "Test Kanıtları", "Dokümantasyon Düzeltme Önerileri")
page = st.sidebar.radio("Sayfa", pages)
files = sorted((ROOT / "reports").glob("*/results.json"), reverse=True)
labels = [file.parent.name for file in files]
selected = st.sidebar.selectbox("Çalıştırma", labels) if labels else None
directory = ROOT / "reports" / selected if selected else None
data = json.loads((directory / "results.json").read_text(encoding="utf-8")) if directory else None

if page == "Genel Bakış":
    for col, label, value in zip(st.columns(3), ("Endpoint", "Baseline", "Extended"),
                                 (len(ENDPOINTS), len(BASELINE), len(EXTENDED))):
        col.metric(label, value)
    st.code("\n".join(f"GET {path}" for path in ENDPOINTS), language="text")
    st.caption(f"Yerel sözleşme · OpenAPI {contract.version} · GitHub API {contract.metadata['api_version']}")
    if data:
        stats = data["statistics"]
        st.write(f"{data['mode']} · {data['run_id']}")
        st.caption(f"Çalıştırma sözleşmesi · OpenAPI {data['metadata'].get('openapi')} · "
                   f"SHA-256 {data['metadata'].get('sha256')}")
        left, right = st.columns(2)
        left.subheader("API davranışı")
        left.bar_chart(pd.Series(stats["behavior"], name="Senaryo"))
        right.subheader("Dokümantasyon uyumluluğu")
        right.bar_chart(pd.Series(stats["documentation"], name="Senaryo"))
        st.write(f"Uyumlu / değerlendirilebilir: {stats['compliance_numerator']} / {stats['compliance_denominator']}")
        st.write("Endpoint dağılımı", stats["endpoints"])
        st.write("Bulgu dağılımı", stats["findings"])
    else:
        st.info("Henüz kaydedilmiş çalıştırma yok.")

elif page == "API Dokümantasyonu":
    for entry in contract.inventory():
        with st.expander(f"GET {entry['path']}"):
            st.write(entry["description"])
            st.caption(entry["operation_id"])
            st.json(entry["parameters"])
            st.write("İstek gövdesi", entry["request_body"] or "Tanımlanmamış")
            for code, response in entry["responses"].items():
                st.markdown(f"**HTTP {code}**")
                st.json(response, expanded=False)
                for media in response.get("content", {}).values():
                    schema = media.get("schema")
                    if schema:
                        st.json(contract.resolve(schema), expanded=False)

elif page == "Test Çalıştırma":
    mode = st.selectbox("Kapsam", ("Baseline", "Extended", "Tümü", "Endpoint", "Tek senaryo"))
    endpoint = st.selectbox("Endpoint", ENDPOINTS) if mode == "Endpoint" else None
    test_id = st.selectbox("Senaryo", [case.id for case in BASELINE + EXTENDED]) if mode == "Tek senaryo" else None
    cases = select_cases({"Baseline": "baseline", "Extended": "extended"}.get(mode, "all"), endpoint, test_id)
    st.write(f"{len(cases)} senaryo, en fazla {estimate(cases)} HTTP isteği.")
    if st.button("Testleri başlat", type="primary"):
        try:
            with st.spinner("Testler çalışıyor"):
                with HttpClient() as client:
                    result = run(cases, contract, client, output=ROOT)
                destination = report(contract, result, output=ROOT)
            st.success(f"{result['http_attempts']} HTTP denemesi kaydedildi · {destination.name}")
        except (OSError, ValueError, KeyError) as exc:
            st.error(str(exc))

elif data is None:
    st.info("Bu sayfa için önce bir test çalıştırması kaydedin.")

elif page == "Test Sonuçları":
    endpoint = st.selectbox("Endpoint filtresi", ("Tümü", *ENDPOINTS))
    behavior = st.multiselect("Davranış sonucu", ["PASS", "FAIL", "INCONCLUSIVE", "SKIPPED", "ERROR"])
    scope = [row for row in data["rows"] if (endpoint == "Tümü" or row["endpoint"] == endpoint)
             and (not behavior or row["behavior"] in behavior)]
    st.dataframe([{
        "ID": row["id"], "Endpoint": row["endpoint"], "Senaryo": row["title"],
        "Beklenen": row["expected"], "Gerçekleşen": row["actual"], "HTTP": str(row["statuses"]),
        "JSON şeması": ", ".join(item.get("schema", "NOT_EVALUATED") for item in row["observations"]) or "—",
        "Davranış": row["behavior"], "Dokümantasyon": row["documentation"],
    } for row in scope], width="stretch", hide_index=True)

elif page == "Dokümantasyon Tutarsızlıkları":
    findings = [item for item in data["findings"] if item["category"] != "COMPLIANT"]
    confirmed = {"UNDOCUMENTED_STATUS", "SCHEMA_MISMATCH", "BEHAVIOR_MISMATCH", "CONSISTENCY_VIOLATION"}
    if not any(finding["category"] in confirmed for finding in findings):
        st.info("Bu çalıştırmada doğrulanmış bir sözleşme ihlali kaydedilmedi.")
    rows = {row["id"]: row for row in data["rows"]}
    for finding in findings:
        row = rows[finding["test_id"]]
        with st.expander(f"{finding['id']} · {finding['category']} · {row['title']}"):
            st.write(finding["endpoint"], finding["suggestion"])
            left, right = st.columns(2)
            left.caption("Sözleşme")
            left.write(f"HTTP {row['documented_statuses']} · {row['expected']}")
            right.caption("Gerçekleşen")
            right.write(f"HTTP {row['statuses']} · {row['actual']}")
            right.json(row["observations"], expanded=False)
            st.write("Kanıt", finding["evidence"])
            st.code("\n".join(finding["curl"]), language="powershell")
            st.write(finding["swagger"])

elif page == "Test Kanıtları":
    for row in data["rows"]:
        with st.expander(f"{row['id']} · {row['title']}"):
            st.write(row["evidence"] or "HTTP kanıtı kaydedilmedi.")
            st.json(row["observations"] or {"sonuç": row["actual"]}, expanded=False)

else:
    proposal = data["proposal"]
    st.write(proposal["reason"])
    left, right = st.columns(2)
    left.caption("OpenAPI yanıt tanımları")
    left.code(proposal["original"], language="yaml")
    right.caption("Önerilen yanıt tanımları")
    right.code(proposal["revised"], language="yaml")
    if proposal["diff"]:
        st.code(proposal["diff"], language="diff")
    for filename in ("corrected_documentation.yaml", "documentation_patch.json",
                     "documentation_diff.md", "comparison.csv", "results.json"):
        artifact = directory / filename
        if artifact.exists():
            st.download_button(filename, artifact.read_bytes(), file_name=filename)
