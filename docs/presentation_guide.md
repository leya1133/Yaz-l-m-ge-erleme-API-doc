# Sunum kılavuzu

[Ekip görev dağılımı](task_distribution.md)

## Sorular ve teknik cevaplar

- **Amaç ve API seçimi.** GitHub’ın kamuya açık GET uçları ve yayınlanmış OpenAPI dosyası, aynı işlem için dokümantasyon ve gerçek yanıt karşılaştırmasını mümkün kılıyor. Üç endpoint etkili bir sunum için denetlenebilir bir kapsam sağlar. GET istekleri kaynakları değiştirmeden okur.
- **Swagger ve OpenAPI.** OpenAPI makinece okunur sözleşmedir. Swagger UI bu sözleşmeyi görselleştirir ve manuel istek gönderir.
- **Senaryolar.** Tablo 7’nin 12 senaryosu temel regresyon seti. Extended değerleri mantıksal tiplere, geçerli/geçersiz sınıflara ve 0/1, 99/100/101/102 sınırlarına göre seçildi. Örneğin abc metin, 2.5 kesir ve true Boolean yazımı integer sözleşmesini farklı biçimlerde sınar.
- **Oracle.** Gözlenen veriyi beklenen davranışa bağlayan karar kuralı. Beklenen kaynağı rapor, resmî dokümantasyon, OpenAPI veya bir mantıksal ilişki olabilir. Bulunmayan kaynak için 404 alınması davranış testini geçirebilir. Aynı kod sözleşmede yoksa ayrı bir dokümantasyon bulgusu doğar.
- **Şema.** Zorunlu alan ve nested tip kontrolleri, doğru status’a rağmen yapısal problemleri yakalar. `$ref` başka bir bileşene JSON Pointer ile işaret eder. 200 ve 404 gerçek kodlarına göre farklı şemayla değerlendirilir.
- **Metamorfik test.** Tek tek doğru depo ID’lerini önceden bilmek yerine iki beşli sayfanın sıralı birleşimini onluk sayfayla karşılaştırır. Canlı veri oynaklığı varsa tekrar ve INCONCLUSIVE kararı kullanılır.
- **Rate limit.** 429, 403 ile kalan kotanın sıfır olması, Retry-After veya kota mesajı değerlendirilir. Genel 403 erişim sorunu olarak gösterilir. Kota sonrası HTTP durur ve local required testi çalışabilir.
- **Yanlış alarm ve sınırlar.** Canlı veri değişimi, erişim izinleri, ad sıralamasında casefold varsayımı ve sabit octocat ID’si sonucu etkileyebilir. Anonim kullanıcı zaten public depolar gördüğü için T11 filtreyi sınırlı güçte sınar. Kod kapsamı ölçülmedi.
- **Rapordan sonra.** Şema doğrulama, ayrı sözleşme oracle’ı, parametre sınıfları, kanıt ve etkileşimli panel eklendi. Tarihsel 404 ekranı s. 7’dedir. Canlı T02 ile yeniden doğrulama yapılır.

## 6 dakikalık demo

| Süre | Gösterim |
|---|---|
| 0:00–0:50 | Swagger’da organizasyon işlemi, parametreler ve Responses |
| 0:50–1:50 | Geçerli ve olmayan organizasyonla iki GET, beklenen ve gerçekleşenin yan yana karşılaştırılması |
| 1:50–2:15 | Depo ve kullanıcı işlemlerinde örnek JSON ve response kodu |
| 2:15–3:10 | Baseline CLI ve T07, ayrı davranış ve sözleşme kararı |
| 3:10–4:00 | Gerçek evidence dosyası. Kota varsa yalnızca ortam kanıtını gösterin. Rapor s. 7 tarihsel kanıttır |
| 4:00–4:45 | Pytest ile mock 404 ve bozuk JSON şeması, JSON path ve $ref |
| 4:45–5:30 | Streamlit filtreli karşılaştırma tablosu, kanıt sekmesi |
| 5:30–6:00 | Doğrulanmışsa diff ve patch. Aksi durumda değerlendirme nedeni ve tarihsel öneri |
