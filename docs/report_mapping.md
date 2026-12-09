# Orijinal rapor eşlemesi

| Rapor bölümü ve PDF sayfası | Tarihsel içerik | Yeni proje karşılığı |
|---|---|---|
| §1–§2, s. 1–2 | Amaç, üç endpoint, Swagger ve Requests | README, config, HTTP istemcisi |
| Şekil 1, s. 2 | Swagger UI’da GitHub v3 REST API. Girdi alanında resmî deponun hareketli main dalındaki sürümsüz api.github.com.json yolu | Yerel 2022-11-28 sözleşmesi ve metadata. Tarihsel commit veya dosya özeti ekrandan belirlenemiyor |
| §3.2, Tablo 1–6, s. 3–4 | Endpoint, parametre ve durum kodu tabloları | Envanter Markdown ve JSON |
| §3.3, Tablo 7, s. 4–5 | T1–T12 | T01–T12 baseline, aynı senaryo sırası |
| §3.4, Şekil 2–7, s. 5–8 | Organizasyon 200, 404 Undocumented, per_page=101 ile 200 | T01, T02, T08 |
| §3.4, Şekil 8–13, s. 8–10 | Depo sahibi/adı kombinasyonları | T03, T04 ve iki extended kombinasyon |
| §3.4, Şekil 14–16, s. 10–11 | Kullanıcı 404 ve Swagger zorunlu alan uyarısı | T06 ve T07 |
| Tablo 8, s. 11–12 | Manuel T1–T10 numaraları | Sırasıyla T01, T02, T08, T03, E32, T04, E31, T05, T06, T07 |
| §3.5, Şekil 17–19, s. 12–13 | Terminalde tarihsel 12/12 sonucu, T08=100, T09=30 | Rapor ve kanıt dosyaları. Yeniden çalıştırmanın sonuçları bağımsızdır |
| §3.6, Tablo 9, s. 14 | 200 korunarak 404 ekleme önerisi | Canlı ve doğrulanmış T02 bulgusuna koşullu öneri |
| §4–§5, s. 14–15 | Sonuç ve test sınırları | Bulgular, güven düzeyi, sunum kılavuzu |
| Ek 1, s. 15–19 | Python kaynak kodu, elle beklenen kod, her 403’te durdurma, T10 liste kontrolü | Ayrı oracle’lar, kotaya özgü durdurma ve ilişkili istekler |

Resmî kopya ve GitHub Docs, organizasyon için type ve sort enum’larını, direction asc/desc, per_page varsayılan 30 ve page varsayılan 1 değerlerini doğruluyor. 100 sınırı resmî açıklama metninde yer alıyor. İncelenen OpenAPI’nin per_page şemasında sayısal maximum anahtarı bulunmuyor. 101’in 100’e kırpılması ve sıfırın varsayılana dönmesi tarihsel deneysel davranışlardır.

[Organizasyon depoları dokümantasyonu](https://docs.github.com/en/rest/repos/repos#list-organization-repositories)
