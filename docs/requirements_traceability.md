# Gereksinim izlenebilirliği

| No | Gereksinim | Modül ve senaryolar | Kanıt |
|---|---|---|---|
| 1 | Belgeli REST API | config, downloader | OpenAPI dosyası ve metadata |
| 2 | HTTP, parametre ve istek/yanıt tabloları | analyzer, --inventory | documentation.md ve documentation.json |
| 3 | İşlem bazında gerçek davranış karşılaştırması | runner, T01–T06 | results.json ve HTTP kanıtı |
| 4 | Swagger ve otomasyon | manual_testing_guide, main.py | Tarihsel Şekil 2–16 ve yeni CLI raporu |
| 5 | Eksik, yanlış tip ve geçersiz değer | T02, T04, T06–T10 ve extended | İstemci kararları ve HTTP kanıtı |
| 6 | Status, örnek ve gerçek JSON | status_validator, schema_validator, envanter | documentation.json, response_key ve schema_errors |
| 7 | Kanıtlı dokümantasyon bulguları | findings, T02 | findings ve çalıştırma evidence yolları |
| 8 | Düzeltilmiş dokümantasyon | documentation_fixer | documentation_diff.md ve kanıt oluştuğunda YAML/JSON Patch |
| 9 | Beklenen, gerçekleşen ve sonuç | report_generator | comparison.md, comparison.csv, comparison.json |
| 10 | Sunumda yan yana karşılaştırma | Sunum kılavuzu, Streamlit, Swagger T01/T02 | Dashboard, rapor s. 7 ve uygun canlı kanıt |
