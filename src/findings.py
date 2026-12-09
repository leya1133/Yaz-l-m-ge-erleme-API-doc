from config.settings import API_VERSION

PRIORITY = {
    "UNDOCUMENTED_STATUS": ("orta", "yüksek", "Gözlemlenen kod için yanıt tanımı ve doğrulanmış şema ekleyin."),
    "SCHEMA_MISMATCH": ("orta", "yüksek", "Kanıttaki JSON yolu için sözleşme ve gerçek veri modelini inceleyin."),
    "BEHAVIOR_MISMATCH": ("orta", "orta", "Açık davranış kuralı ile sunucu uygulamasını karşılaştırın."),
    "DOCUMENTATION_AMBIGUITY": ("düşük", "orta", "Normalleştirme ve sınır dışı değer davranışını belgeleyin."),
    "PARAMETER_BEHAVIOR_OBSERVATION": ("bilgi", "orta", "Kabul ve reddetme kurallarını ek tekrarlarla inceleyin."),
    "CONSISTENCY_VIOLATION": ("orta", "orta", "İlişkili sayfaların boyut ve sıralama kurallarını inceleyin."),
    "ENVIRONMENT_ERROR": ("bilgi", "yüksek", "Ağ veya erişim koşullarını kontrol edip yeniden çalıştırın."),
    "COMPLIANT": ("bilgi", "yüksek", "Değişiklik gerekmiyor."),
}


def classify(row, metadata):
    kinds = set(row["documentation_checks"]) & {
        "UNDOCUMENTED_STATUS", "SCHEMA_MISMATCH", "BEHAVIOR_MISMATCH", "DOCUMENTATION_AMBIGUITY"
    }
    if row["source"] == "EXPLORATORY_OBSERVATION" and row["environment"] is None:
        kinds.add("PARAMETER_BEHAVIOR_OBSERVATION")
    if row["environment"]:
        kinds.add("ENVIRONMENT_ERROR")
    if row.get("consistency_violation"):
        kinds.add("CONSISTENCY_VIOLATION")
    if not kinds and row["documentation"] == "COMPLIANT":
        kinds.add("COMPLIANT")
    for number, kind in enumerate(sorted(kinds), 1):
        severity, confidence, correction = PRIORITY[kind]
        urls = [item["url"] for item in row["observations"] if item.get("url")]
        yield {
            "id": f"F-{row['id']}-{number}", "test_id": row["id"], "endpoint": row["endpoint"],
            "category": kind, "severity": severity, "confidence": confidence,
            "source": metadata.get("source_url"), "expected": row["expected"],
            "actual": row["actual"], "evidence": row["evidence"], "suggestion": correction,
            "curl": [f'curl.exe -i -H "Accept: application/vnd.github+json" -H "X-GitHub-Api-Version: {API_VERSION}" "{url}"'
                     for url in urls],
            "swagger": ["Sabit OpenAPI kopyasını Swagger UI’a yükleyin.",
                        f"GET {row['endpoint']} işlemini açıp Try it out seçin.",
                        f"Girdileri girin: {row['inputs']}. Execute ile durum ve gövdeyi karşılaştırın."],
        }
