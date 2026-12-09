# Test karşılaştırması

Ortam: LIVE_GITHUB

| Test ID | Endpoint | Test girdisi | Dokümantasyonda beklenen | API’de gerçekleşen | API davranış sonucu | Dokümantasyon uyumluluğu | Kanıt |
| --- | --- | --- | --- | --- | --- | --- | --- |
| T01 | /orgs/{org}/repos | [{"path": {"org": "github"}, "query": {}}] | HTTP ['200'] \| REPORT_BASELINE: 200 ve benzersiz github depoları | HTTP [200] \| github organizasyonu, depo alanları ve benzersiz ID | PASS | COMPLIANT | evidence/20261209T112841Z-06d97ef10c/T01.json |
| T02 | /orgs/{org}/repos | [{"path": {"org": "olmayan-organizasyon-12345"}, "query": {}}] | HTTP ['200'] \| REPORT_BASELINE: 404 ve JSON hata mesajı | HTTP [404] \| JSON hata mesajı | PASS | UNDOCUMENTED_STATUS | evidence/20261209T112841Z-06d97ef10c/T02.json |
| T03 | /repos/{owner}/{repo} | [{"path": {"owner": "github", "repo": "docs"}, "query": {}}] | HTTP ['200', '403', '404', '301'] \| REPORT_BASELINE: 200, github/docs ve public depo | HTTP [200] \| github/docs depo kimliği, sahibi ve gizlilik | PASS | COMPLIANT | evidence/20261209T112841Z-06d97ef10c/T03.json |
| T04 | /repos/{owner}/{repo} | [{"path": {"owner": "github", "repo": "olmayan-depo-12345"}, "query": {}}] | HTTP ['200', '403', '404', '301'] \| REPORT_BASELINE: 404 ve JSON hata mesajı | HTTP [404] \| JSON hata mesajı | PASS | COMPLIANT | evidence/20261209T112841Z-06d97ef10c/T04.json |
| T05 | /users/{username} | [{"path": {"username": "octocat"}, "query": {}}] | HTTP ['200', '404'] \| REPORT_BASELINE: 200, octocat, ID 583231 ve User | HTTP [200] \| octocat kimliği, sabit test ID’si ve hesap türü | PASS | COMPLIANT | evidence/20261209T112841Z-06d97ef10c/T05.json |
| T06 | /users/{username} | [{"path": {"username": "olmayan-kullanici-12345"}, "query": {}}] | HTTP ['200', '404'] \| REPORT_BASELINE: 404 ve JSON hata mesajı | HTTP [404] \| JSON hata mesajı | PASS | COMPLIANT | evidence/20261209T112841Z-06d97ef10c/T06.json |
| T07 | /users/{username} | [{"path": {"username": ""}, "query": {}}] | HTTP ['200', '404'] \| OPENAPI_CONTRACT: OpenAPI required kontrolü, sıfır HTTP | HTTP [] \| İstemci doğrulaması. Eksik alanlar ['username']. HTTP gönderilmedi. | PASS | NOT_APPLICABLE |  |
| T08 | /orgs/{org}/repos | [{"path": {"org": "github"}, "query": {"per_page": 101}}] | HTTP ['200'] \| REPORT_BASELINE: Raporda 200 ve 100 kayıt | HTTP [200] \| 100 kayıt. 101 değerinin sınırlandırılması deneysel gözlem. | PASS | DOCUMENTATION_AMBIGUITY | evidence/20261209T112841Z-06d97ef10c/T08.json |
| T09 | /orgs/{org}/repos | [{"path": {"org": "github"}, "query": {"per_page": 0}}, {"path": {"org": "github"}, "query": {}}] | HTTP ['200'] \| REPORT_BASELINE: Raporda 200 ve 30 kayıt, varsayılanla sıra karşılaştırması | HTTP [200, 200] \| Sıralı ID listeleri eşit, 30 kayıt. | PASS | DOCUMENTATION_AMBIGUITY | evidence/20261209T112841Z-06d97ef10c/T09.json |
| T10 | /orgs/{org}/repos | [{"path": {"org": "github"}, "query": {"page": -1}}, {"path": {"org": "github"}, "query": {"page": 1}}] | HTTP ['200'] \| REPORT_BASELINE: Raporda 200 ve liste, ilk sayfayla ID ve sıra karşılaştırması | HTTP [200, 200] \| Sıralı ID listeleri eşit, 30 kayıt. | PASS | DOCUMENTATION_AMBIGUITY | evidence/20261209T112841Z-06d97ef10c/T10.json |
| T11 | /orgs/{org}/repos | [{"path": {"org": "github"}, "query": {"type": "public"}}] | HTTP ['200'] \| OFFICIAL_DOCUMENTATION: 200 ve private=false | HTTP [200] \| 30 kayıtta private=False | PASS | COMPLIANT | evidence/20261209T112841Z-06d97ef10c/T11.json |
| T12 | /orgs/{org}/repos | [{"path": {"org": "github"}, "query": {"sort": "full_name", "direction": "asc", "per_page": 100}}] | HTTP ['200'] \| OFFICIAL_DOCUMENTATION: 200 ve full_name artan | HTTP [200] \| full_name alanı sayfa içinde asc yönde | PASS | COMPLIANT | evidence/20261209T112841Z-06d97ef10c/T12.json |

Uyumluluk oranı paydası, değerlendirilebilir senaryolardır.

```json
{
  "scenarios": 12,
  "suites": {
    "baseline": 12
  },
  "http_attempts": 13,
  "http_responses": 13,
  "max_http_attempts": 13,
  "client_checks": 1,
  "behavior": {
    "PASS": 12,
    "FAIL": 0,
    "INCONCLUSIVE": 0,
    "SKIPPED": 0,
    "ERROR": 0
  },
  "documentation": {
    "COMPLIANT": 7,
    "UNDOCUMENTED_STATUS": 1,
    "NOT_APPLICABLE": 1,
    "DOCUMENTATION_AMBIGUITY": 3
  },
  "compliance_numerator": 7,
  "compliance_denominator": 11,
  "findings": {
    "COMPLIANT": 7,
    "UNDOCUMENTED_STATUS": 1,
    "DOCUMENTATION_AMBIGUITY": 3
  },
  "endpoints": {
    "/orgs/{org}/repos": 7,
    "/repos/{owner}/{repo}": 2,
    "/users/{username}": 3
  },
  "categories": {
    "org": 1,
    "missing": 3,
    "repo": 1,
    "user": 1,
    "client": 1,
    "maximum": 1,
    "equal_pages": 2,
    "filter": 1,
    "sort": 1
  }
}
```
