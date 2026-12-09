# API Dokümantasyon Testi

Fırat Üniversitesi Yazılım Mühendisliği, YMÜ 415. Proje GitHub REST API’nin üç GET işlemini seçilen OpenAPI sözleşmesiyle karşılaştırır. Test edilen kaynaklar organizasyon depoları, tek bir depo ve tek bir kullanıcıdır.

## Windows ve VS Code kurulumu

Proje klasörünü VS Code’da açın ve PowerShell terminalinde çalıştırın. Python 3.11–3.13 kullanın. Aktivasyon gerektirmeyen komutlar aşağıdadır.

```powershell
python -m venv .venv
.venv\Scripts\python.exe -m pip install -r requirements.txt
.venv\Scripts\python.exe -m pytest tests/unit -v
.venv\Scripts\python.exe main.py --inventory
.venv\Scripts\python.exe main.py --suite baseline
.venv\Scripts\python.exe -m streamlit run app.py
```

OpenAPI kopyası ve SHA-256 metadata dosyası `specifications/` altında gelir. Kopyayı yenilemek için `python scripts/download_openapi.py` kullanılır. Bu adım çalıştırmanın koşulu değildir. GitHub API sürümü `2022-11-28`; OpenAPI standardı ve belge sürümü metadata dosyasındadır.

Diğer seçimler `python main.py --suite extended`, `--suite all`, `--test T02` ve `--endpoint '/orgs/{org}/repos'`. Baseline 12 senaryo içerir. 11’i HTTP senaryosudur ve iki karşılaştırma nedeniyle toplam 13 HTTP isteği planlanır. Genişletilmiş pakette sayfalama ilişkisi şüpheliyse yalnızca bir ek istek grubu gönderilir.

Varsayılan olarak istekler anonimdir. İsteğe bağlı olarak `.env.example` dosyasını `.env` adıyla kopyalayın ve `GITHUB_TOKEN` değerini girin. Token yalnızca resmî GitHub hedefi için kullanılır. Yerel test hedefi için `API_BASE_URL`, süre sınırı için `API_TIMEOUT` ayarlanabilir. Özel hedef çıktıları `CUSTOM_ENDPOINT` etiketi taşır. GitHub’ın rate limit yanıtında, sonraki HTTP istekleri durur. Canlı pytest entegrasyonu isteğe bağlı olarak `$env:RUN_LIVE_TESTS='1'` ve `python -m pytest tests/integration -v` ile etkinleşir.

## Mimari ve çıktılar

```text
OpenAPI → Contract → Senaryo kayıtları → Requests Session → Test runner
                                               ├→ Davranış oracle
                                               └→ Durum kodu + JSON Schema
                                  → Bulgu ve kanıt → Markdown / CSV / JSON → Streamlit
```

| Bileşen | Görev |
|---|---|
| `config/`, `scripts/download_openapi.py` | Ayarlar, resmî kopya, sürüm ve SHA-256 |
| `src/documentation_analyzer.py` | Üç GET işleminin parametreleri, yanıt kodları, şemaları ve örnekleri |
| `src/scenarios/` | Baseline T01–T12 ve bağımsız extended paket |
| `src/http_client.py`, `src/test_runner.py` | GET, timeout, ham redirect kodu, rate limit, senaryo yürütme |
| `src/validators/` | Required path, status/range/default, şema ve davranış oracle’ları |
| `src/evidence_collector.py`, `src/findings.py` | Güvenli kanıt ve sınıflandırma |
| `src/report_generator.py`, `src/documentation_fixer.py` | Karşılaştırma, istatistikler, kanıta dayalı düzeltme |
| `main.py`, `app.py` | CLI ve Streamlit’in yedi sayfası |
| `tests/` | Çevrimdışı pytest ve isteğe bağlı canlı smoke testi |

Her çalıştırma `reports/<run-id>/` altında envanter, karşılaştırma, bulgular ve düzeltme değerlendirmesi üretir. `evidence/<run-id>/` HTTP denemelerini, güvenli başlıkları ve gövde örneklerini içerir. Büyük depo listeleri sıralı ID’ler ve üç kayıt örneğiyle saklanır. T07 gibi istemci kontrolleri yalnızca sonuç tablosunda yer alır. Düzeltme motoru T02’de kanıtlanmış ve açıkça kapsanmayan 404 için YAML, RFC 6902 patch ve diff üretebilir. Cevap şeması varsa ortak bileşeni kullanır. YAML 1.2’nin JSON sözdizimiyle yazılan tek belge özgün şemaları ve bileşenleri korur.

OpenAPI 3.0 için `OAS30Validator`, 3.1 için `OAS31Validator` kullanılır. Böylece 3.0 `nullable` ve 3.1 tip birleşimleri kendi kurallarıyla doğrulanır. Yerel referanslar JSON Pointer üzerinden çözülür. Şema doğrulaması yanıtın gerçek kodu ve içerik türüyle eşleşir. Şema bulunmuyorsa `NO_SCHEMA` olarak görünür. Örnekler açıklayıcı veridir. HTTP kodu değerlendirmesi, şema sonucu ve davranış oracle’ı ayrı alanlarda gösterilir. Dokümantasyon uyumluluğunun paydası değerlendirilebilir senaryolardır. Bu oran seçilen örneklerle sınırlıdır.

## Üniversite raporu ve yeni uygulama

- **Orijinal kapsam** Üç GET endpoint’i, Tablo 7’nin 12 senaryosu, Swagger yaklaşımı ve s. 7’deki tarihsel 404 ekran görüntüsü.
- **Güçlendirilen kontroller** T07’nin sözleşmeye bağlı istemci kontrolü, T09/T10 sıralı ID karşılaştırması, yanıt şeması ve bağımsız oracle’lar, kota ayrımı ve dosya kanıtları.
- **Genişletilen kapsam** Sınır, eşdeğer sınıf, query tipi, enum, zorunlu alanlar, metamorfik ilişkiler, filtre/sıralama ve depo kombinasyonları.

[Rapor eşlemesi](docs/report_mapping.md) · [Test tasarımı](docs/test_design.md) · [İzlenebilirlik](docs/requirements_traceability.md) · [Swagger kılavuzu](docs/manual_testing_guide.md) · [Sunum akışı](docs/presentation_guide.md)

## 9 Aralık 2026 canlı doğrulaması

- Baseline çalıştırmasında 13 HTTP isteği ve bir istemci doğrulaması kaydedildi. 12 senaryonun davranış kontrolü geçti. T02, seçilen OpenAPI kopyasında belgelenmeyen gerçek bir 404 yanıtı verdi. [Karşılaştırma](reports/20261209T112841Z-06d97ef10c/comparison.md) · [T02 kanıtı](evidence/20261209T112841Z-06d97ef10c/T02.json) · [Düzeltme farkı](reports/20261209T112841Z-06d97ef10c/documentation_diff.md)
- Extended çalıştırmasında 18 senaryo geçti, 18 belirsiz kaldı, 2 atlandı. 17 belirsiz sonuç keşif senaryosuydu. E36’da GitHub kotası doldu ve E37 ile E38 gönderilmedi. [Karşılaştırma](reports/20261209T112944Z-e6751e5abb/comparison.md)
- Yeni çalıştırmalarda yanıt örneği karşılaştırması, ilk kaydın alan adlarını ve alan türlerini bilgi amaçlı gösterir. Şema kararı, örnek veri karşılaştırmasından bağımsızdır.

Resmî kaynaklar [OpenAPI deposu](https://github.com/github/rest-api-description), [depo işlemleri](https://docs.github.com/en/rest/repos/repos) ve [kullanıcı işlemleri](https://docs.github.com/en/rest/users/users).
