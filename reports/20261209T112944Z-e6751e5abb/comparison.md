# Test karşılaştırması

Ortam: LIVE_GITHUB

| Test ID | Endpoint | Test girdisi | Dokümantasyonda beklenen | API’de gerçekleşen | API davranış sonucu | Dokümantasyon uyumluluğu | Kanıt |
| --- | --- | --- | --- | --- | --- | --- | --- |
| E01 | /orgs/{org}/repos | [{"path": {"org": "github"}, "query": {"per_page": -1}}] | HTTP ['200'] \| EXPLORATORY_OBSERVATION: Sınır dışı değer için yanıtı kaydet | HTTP [200] \| Deneysel girdi: HTTP [200], liste boyutu [30]. Uygulanan normalleştirme kuralı belirsiz. | INCONCLUSIVE | DOCUMENTATION_AMBIGUITY | evidence/20261209T112944Z-e6751e5abb/E01.json |
| E02 | /orgs/{org}/repos | [{"path": {"org": "github"}, "query": {"per_page": 1}}] | HTTP ['200'] \| OFFICIAL_DOCUMENTATION: Sayfada en fazla 1 kayıt | HTTP [200] \| 1 kayıt / sınır 1 | PASS | COMPLIANT | evidence/20261209T112944Z-e6751e5abb/E02.json |
| E03 | /orgs/{org}/repos | [{"path": {"org": "github"}, "query": {"per_page": 2}}] | HTTP ['200'] \| OFFICIAL_DOCUMENTATION: Sayfada en fazla 2 kayıt | HTTP [200] \| 2 kayıt / sınır 2 | PASS | COMPLIANT | evidence/20261209T112944Z-e6751e5abb/E03.json |
| E04 | /orgs/{org}/repos | [{"path": {"org": "github"}, "query": {"per_page": 30}}] | HTTP ['200'] \| OFFICIAL_DOCUMENTATION: Sayfada en fazla 30 kayıt | HTTP [200] \| 30 kayıt / sınır 30 | PASS | COMPLIANT | evidence/20261209T112944Z-e6751e5abb/E04.json |
| E05 | /orgs/{org}/repos | [{"path": {"org": "github"}, "query": {"per_page": 99}}] | HTTP ['200'] \| OFFICIAL_DOCUMENTATION: Sayfada en fazla 99 kayıt | HTTP [200] \| 99 kayıt / sınır 99 | PASS | COMPLIANT | evidence/20261209T112944Z-e6751e5abb/E05.json |
| E06 | /orgs/{org}/repos | [{"path": {"org": "github"}, "query": {"per_page": 100}}] | HTTP ['200'] \| OFFICIAL_DOCUMENTATION: Sayfada en fazla 100 kayıt | HTTP [200] \| 100 kayıt / sınır 100 | PASS | COMPLIANT | evidence/20261209T112944Z-e6751e5abb/E06.json |
| E07 | /orgs/{org}/repos | [{"path": {"org": "github"}, "query": {"per_page": 102}}] | HTTP ['200'] \| EXPLORATORY_OBSERVATION: Sınır dışı değer için yanıtı kaydet | HTTP [200] \| Deneysel girdi: HTTP [200], liste boyutu [100]. Uygulanan normalleştirme kuralı belirsiz. | INCONCLUSIVE | DOCUMENTATION_AMBIGUITY | evidence/20261209T112944Z-e6751e5abb/E07.json |
| E08 | /orgs/{org}/repos | [{"path": {"org": "github"}, "query": {"page": 0}}] | HTTP ['200'] \| EXPLORATORY_OBSERVATION: Sayfa sınır davranışını kaydet | HTTP [200] \| Deneysel girdi: HTTP [200], liste boyutu [30]. Uygulanan normalleştirme kuralı belirsiz. | INCONCLUSIVE | DOCUMENTATION_AMBIGUITY | evidence/20261209T112944Z-e6751e5abb/E08.json |
| E09 | /orgs/{org}/repos | [{"path": {"org": "github"}, "query": {"page": 1}}] | HTTP ['200'] \| OFFICIAL_DOCUMENTATION: 200 ve github depo listesi | HTTP [200] \| github organizasyonu, depo alanları ve benzersiz ID | PASS | COMPLIANT | evidence/20261209T112944Z-e6751e5abb/E09.json |
| E10 | /orgs/{org}/repos | [{"path": {"org": "github"}, "query": {"page": 2}}] | HTTP ['200'] \| OFFICIAL_DOCUMENTATION: 200 ve github depo listesi | HTTP [200] \| github organizasyonu, depo alanları ve benzersiz ID | PASS | COMPLIANT | evidence/20261209T112944Z-e6751e5abb/E10.json |
| E11 | /orgs/{org}/repos | [{"path": {"org": "github"}, "query": {"per_page": "abc"}}] | HTTP ['200'] \| EXPLORATORY_OBSERVATION: Reddetme / kabul davranışını ve gerçek durum kodunu kaydet | HTTP [200] \| Deneysel girdi: HTTP [200], liste boyutu [30]. Uygulanan normalleştirme kuralı belirsiz. | INCONCLUSIVE | DOCUMENTATION_AMBIGUITY | evidence/20261209T112944Z-e6751e5abb/E11.json |
| E12 | /orgs/{org}/repos | [{"path": {"org": "github"}, "query": {"per_page": "2.5"}}] | HTTP ['200'] \| EXPLORATORY_OBSERVATION: Reddetme / kabul davranışını ve gerçek durum kodunu kaydet | HTTP [200] \| Deneysel girdi: HTTP [200], liste boyutu [30]. Uygulanan normalleştirme kuralı belirsiz. | INCONCLUSIVE | DOCUMENTATION_AMBIGUITY | evidence/20261209T112944Z-e6751e5abb/E12.json |
| E13 | /orgs/{org}/repos | [{"path": {"org": "github"}, "query": {"per_page": "true"}}] | HTTP ['200'] \| EXPLORATORY_OBSERVATION: Reddetme / kabul davranışını ve gerçek durum kodunu kaydet | HTTP [200] \| Deneysel girdi: HTTP [200], liste boyutu [30]. Uygulanan normalleştirme kuralı belirsiz. | INCONCLUSIVE | DOCUMENTATION_AMBIGUITY | evidence/20261209T112944Z-e6751e5abb/E13.json |
| E14 | /orgs/{org}/repos | [{"path": {"org": "github"}, "query": {"per_page": ""}}] | HTTP ['200'] \| EXPLORATORY_OBSERVATION: Reddetme / kabul davranışını ve gerçek durum kodunu kaydet | HTTP [200] \| Deneysel girdi: HTTP [200], liste boyutu [30]. Uygulanan normalleştirme kuralı belirsiz. | INCONCLUSIVE | DOCUMENTATION_AMBIGUITY | evidence/20261209T112944Z-e6751e5abb/E14.json |
| E15 | /orgs/{org}/repos | [{"path": {"org": "github"}, "query": {"page": "abc"}}] | HTTP ['200'] \| EXPLORATORY_OBSERVATION: Reddetme / kabul davranışını ve gerçek durum kodunu kaydet | HTTP [200] \| Deneysel girdi: HTTP [200], liste boyutu [30]. Uygulanan normalleştirme kuralı belirsiz. | INCONCLUSIVE | DOCUMENTATION_AMBIGUITY | evidence/20261209T112944Z-e6751e5abb/E15.json |
| E16 | /orgs/{org}/repos | [{"path": {"org": "github"}, "query": {"page": "1.5"}}] | HTTP ['200'] \| EXPLORATORY_OBSERVATION: Reddetme / kabul davranışını ve gerçek durum kodunu kaydet | HTTP [200] \| Deneysel girdi: HTTP [200], liste boyutu [30]. Uygulanan normalleştirme kuralı belirsiz. | INCONCLUSIVE | DOCUMENTATION_AMBIGUITY | evidence/20261209T112944Z-e6751e5abb/E16.json |
| E17 | /orgs/{org}/repos | [{"path": {"org": "github"}, "query": {"type": "invalid"}}] | HTTP ['200'] \| EXPLORATORY_OBSERVATION: Reddetme / kabul davranışını ve gerçek durum kodunu kaydet | HTTP [200] \| Deneysel girdi: HTTP [200], liste boyutu [30]. Uygulanan normalleştirme kuralı belirsiz. | INCONCLUSIVE | DOCUMENTATION_AMBIGUITY | evidence/20261209T112944Z-e6751e5abb/E17.json |
| E18 | /orgs/{org}/repos | [{"path": {"org": "github"}, "query": {"type": "PUBLIC"}}] | HTTP ['200'] \| EXPLORATORY_OBSERVATION: Reddetme / kabul davranışını ve gerçek durum kodunu kaydet | HTTP [200] \| Deneysel girdi: HTTP [200], liste boyutu [30]. Uygulanan normalleştirme kuralı belirsiz. | INCONCLUSIVE | DOCUMENTATION_AMBIGUITY | evidence/20261209T112944Z-e6751e5abb/E18.json |
| E19 | /orgs/{org}/repos | [{"path": {"org": "github"}, "query": {"type": "public,private"}}] | HTTP ['200'] \| EXPLORATORY_OBSERVATION: Reddetme / kabul davranışını ve gerçek durum kodunu kaydet | HTTP [200] \| Deneysel girdi: HTTP [200], liste boyutu [30]. Uygulanan normalleştirme kuralı belirsiz. | INCONCLUSIVE | DOCUMENTATION_AMBIGUITY | evidence/20261209T112944Z-e6751e5abb/E19.json |
| E20 | /orgs/{org}/repos | [{"path": {"org": "github"}, "query": {"type": ""}}] | HTTP ['200'] \| EXPLORATORY_OBSERVATION: Reddetme / kabul davranışını ve gerçek durum kodunu kaydet | HTTP [200] \| Deneysel girdi: HTTP [200], liste boyutu [30]. Uygulanan normalleştirme kuralı belirsiz. | INCONCLUSIVE | DOCUMENTATION_AMBIGUITY | evidence/20261209T112944Z-e6751e5abb/E20.json |
| E21 | /orgs/{org}/repos | [{"path": {"org": "github"}, "query": {"sort": "invalid"}}] | HTTP ['200'] \| EXPLORATORY_OBSERVATION: Reddetme / kabul davranışını ve gerçek durum kodunu kaydet | HTTP [200] \| Deneysel girdi: HTTP [200], liste boyutu [30]. Uygulanan normalleştirme kuralı belirsiz. | INCONCLUSIVE | DOCUMENTATION_AMBIGUITY | evidence/20261209T112944Z-e6751e5abb/E21.json |
| E22 | /orgs/{org}/repos | [{"path": {"org": "github"}, "query": {"sort": ""}}] | HTTP ['200'] \| EXPLORATORY_OBSERVATION: Reddetme / kabul davranışını ve gerçek durum kodunu kaydet | HTTP [200] \| Deneysel girdi: HTTP [200], liste boyutu [30]. Uygulanan normalleştirme kuralı belirsiz. | INCONCLUSIVE | DOCUMENTATION_AMBIGUITY | evidence/20261209T112944Z-e6751e5abb/E22.json |
| E23 | /orgs/{org}/repos | [{"path": {"org": "github"}, "query": {"direction": "random"}}] | HTTP ['200'] \| EXPLORATORY_OBSERVATION: Reddetme / kabul davranışını ve gerçek durum kodunu kaydet | HTTP [200] \| Deneysel girdi: HTTP [200], liste boyutu [30]. Uygulanan normalleştirme kuralı belirsiz. | INCONCLUSIVE | DOCUMENTATION_AMBIGUITY | evidence/20261209T112944Z-e6751e5abb/E23.json |
| E24 | /orgs/{org}/repos | [{"path": {"org": "github"}, "query": {"direction": "ASC"}}] | HTTP ['200'] \| EXPLORATORY_OBSERVATION: Reddetme / kabul davranışını ve gerçek durum kodunu kaydet | HTTP [200] \| Deneysel girdi: HTTP [200], liste boyutu [30]. Uygulanan normalleştirme kuralı belirsiz. | INCONCLUSIVE | DOCUMENTATION_AMBIGUITY | evidence/20261209T112944Z-e6751e5abb/E24.json |
| E25 | /orgs/{org}/repos | [{"path": {"org": ""}, "query": {}}] | HTTP ['200'] \| OPENAPI_CONTRACT: OpenAPI required doğrulaması, sıfır HTTP | HTTP [] \| İstemci doğrulaması. Eksik alanlar ['org']. HTTP gönderilmedi. | PASS | NOT_APPLICABLE |  |
| E26 | /repos/{owner}/{repo} | [{"path": {"repo": "docs"}, "query": {}}] | HTTP ['200', '403', '404', '301'] \| OPENAPI_CONTRACT: OpenAPI required doğrulaması, sıfır HTTP | HTTP [] \| İstemci doğrulaması. Eksik alanlar ['owner']. HTTP gönderilmedi. | PASS | NOT_APPLICABLE |  |
| E27 | /repos/{owner}/{repo} | [{"path": {"owner": "github"}, "query": {}}] | HTTP ['200', '403', '404', '301'] \| OPENAPI_CONTRACT: OpenAPI required doğrulaması, sıfır HTTP | HTTP [] \| İstemci doğrulaması. Eksik alanlar ['repo']. HTTP gönderilmedi. | PASS | NOT_APPLICABLE |  |
| E28 | /orgs/{org}/repos | [{"path": {"org": "github"}, "query": {"per_page": 5, "page": 1, "sort": "full_name", "direction": "asc"}}, {"path": {"org": "github"}, "query": {"per_page": 5, "page": 2, "sort": "full_name", "direction": "asc"}}, {"path": {"org": "github"}, "query": {"per_page": 10, "page": 1, "sort": "full_name", "direction": "asc"}}] | HTTP ['200'] \| LOGICAL_INVARIANT: Ayrık sayfalar, 5+5=10 sıralı birleşimi ve boyut sınırı | HTTP [200, 200, 200] \| Ayrık sayfalar ve sıralı birleşim doğrulandı. | PASS | COMPLIANT | evidence/20261209T112944Z-e6751e5abb/E28.json |
| E29 | /orgs/{org}/repos | [{"path": {"org": "github"}, "query": {}}, {"path": {"org": "github"}, "query": {"per_page": 30}}] | HTTP ['200'] \| OFFICIAL_DOCUMENTATION: Varsayılan ve açık 30 sorgularının sıralı ID eşitliği | HTTP [200, 200] \| Sıralı ID listeleri eşit, 30 kayıt. | PASS | COMPLIANT | evidence/20261209T112944Z-e6751e5abb/E29.json |
| E30 | /orgs/{org}/repos | [{"path": {"org": "github"}, "query": {"per_page": 5, "sort": "full_name", "direction": "asc"}}, {"path": {"org": "GITHUB"}, "query": {"per_page": 5, "sort": "full_name", "direction": "asc"}}, {"path": {"org": "GitHub"}, "query": {"per_page": 5, "sort": "full_name", "direction": "asc"}}] | HTTP ['200'] \| OFFICIAL_DOCUMENTATION: Üç ad varyantı aynı sıralı ID’lere erişir | HTTP [200, 200, 200] \| Sıralı ID listeleri eşit, 5 kayıt. | PASS | COMPLIANT | evidence/20261209T112944Z-e6751e5abb/E30.json |
| E31 | /repos/{owner}/{repo} | [{"path": {"owner": "olmayan-kullanici-12345", "repo": "docs"}, "query": {}}] | HTTP ['200', '403', '404', '301'] \| OFFICIAL_DOCUMENTATION: 404 ve JSON hata mesajı | HTTP [404] \| JSON hata mesajı | PASS | COMPLIANT | evidence/20261209T112944Z-e6751e5abb/E31.json |
| E32 | /repos/{owner}/{repo} | [{"path": {"owner": "olmayan-kullanici-12345", "repo": "olmayan-depo-12345"}, "query": {}}] | HTTP ['200', '403', '404', '301'] \| OFFICIAL_DOCUMENTATION: 404 ve JSON hata mesajı | HTTP [404] \| JSON hata mesajı | PASS | COMPLIANT | evidence/20261209T112944Z-e6751e5abb/E32.json |
| E33 | /orgs/{org}/repos | [{"path": {"org": "github"}, "query": {"type": "forks"}}] | HTTP ['200'] \| OFFICIAL_DOCUMENTATION: fork=True | HTTP [200] \| 30 kayıtta fork=True | PASS | COMPLIANT | evidence/20261209T112944Z-e6751e5abb/E33.json |
| E34 | /orgs/{org}/repos | [{"path": {"org": "github"}, "query": {"type": "sources"}}] | HTTP ['200'] \| OFFICIAL_DOCUMENTATION: fork=False | HTTP [200] \| 30 kayıtta fork=False | PASS | COMPLIANT | evidence/20261209T112944Z-e6751e5abb/E34.json |
| E35 | /orgs/{org}/repos | [{"path": {"org": "github"}, "query": {"sort": "full_name", "direction": "desc"}}] | HTTP ['200'] \| OFFICIAL_DOCUMENTATION: full_name sayfa içinde azalan | HTTP [200] \| full_name alanı sayfa içinde desc yönde | PASS | COMPLIANT | evidence/20261209T112944Z-e6751e5abb/E35.json |
| E36 | /orgs/{org}/repos | [{"path": {"org": "github"}, "query": {"sort": "created", "direction": "desc"}}] | HTTP ['200'] \| OFFICIAL_DOCUMENTATION: created_at sayfa içinde azalan | HTTP [403] \| rate limit | INCONCLUSIVE | NOT_EVALUATED | evidence/20261209T112944Z-e6751e5abb/E36.json |
| E37 | /orgs/{org}/repos | [{"path": {"org": "github"}, "query": {"sort": "updated", "direction": "desc"}}] | HTTP ['200'] \| OFFICIAL_DOCUMENTATION: updated_at sayfa içinde azalan | HTTP [] \| Rate limit sonrası yeni istek durduruldu. | SKIPPED | NOT_EVALUATED |  |
| E38 | /orgs/{org}/repos | [{"path": {"org": "github"}, "query": {"sort": "pushed", "direction": "desc"}}] | HTTP ['200'] \| OFFICIAL_DOCUMENTATION: pushed_at sayfa içinde azalan | HTTP [] \| Rate limit sonrası yeni istek durduruldu. | SKIPPED | NOT_EVALUATED |  |

Uyumluluk oranı paydası, değerlendirilebilir senaryolardır.

```json
{
  "scenarios": 38,
  "suites": {
    "extended": 38
  },
  "http_attempts": 38,
  "http_responses": 38,
  "max_http_attempts": 43,
  "client_checks": 3,
  "behavior": {
    "PASS": 18,
    "FAIL": 0,
    "INCONCLUSIVE": 18,
    "SKIPPED": 2,
    "ERROR": 0
  },
  "documentation": {
    "DOCUMENTATION_AMBIGUITY": 17,
    "COMPLIANT": 15,
    "NOT_APPLICABLE": 3,
    "NOT_EVALUATED": 3
  },
  "compliance_numerator": 15,
  "compliance_denominator": 32,
  "findings": {
    "DOCUMENTATION_AMBIGUITY": 17,
    "PARAMETER_BEHAVIOR_OBSERVATION": 17,
    "COMPLIANT": 15,
    "ENVIRONMENT_ERROR": 3
  },
  "endpoints": {
    "/orgs/{org}/repos": 34,
    "/repos/{owner}/{repo}": 4
  },
  "categories": {
    "observe": 17,
    "capacity": 5,
    "org": 2,
    "client": 3,
    "pagination": 1,
    "equal_pages": 2,
    "missing": 2,
    "filter": 2,
    "sort": 4
  }
}
```
