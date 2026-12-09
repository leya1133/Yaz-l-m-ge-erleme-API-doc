# Swagger ile manuel doğrulama

1. [Swagger Editor](https://editor.swagger.io/) üzerinde `specifications/github-openapi.json` dosyasını açın. Aynı dosya yerel Swagger UI ile de kullanılabilir. Metadata’daki sürümü ve SHA-256 değerini not alın.
2. `GET /orgs/{org}/repos` altında Responses listesini okuyun. **Try it out** üzerinden org alanına `github` yazın. **Execute** ile gerçek kodu, içerik türünü ve ilk depo adını kaydedin.
3. `olmayan-organizasyon-12345` ile tekrar edin. HTTP 404 dönüyorsa Yanıtlar tablosundaki 404, 4XX veya default kapsamasına bakın. Raporun s. 7’deki tarihsel ekranında 404 Undocumented görülür.
4. Aynı girdiyi CLI’da `python main.py --test T02` ile uygulayın. İstemci GitHub API sürüm başlığını açıkça ekler. Swagger isteğinde bu başlık yoksa sürüm karşılaştırması için Streamlit kanıtındaki cURL komutunu kullanın.
5. `GET /repos/{owner}/{repo}` için `github/docs`, `GET /users/{username}` için `octocat` deneyin. Örnek yanıttaki alan tiplerini ve zorunlu alanları gerçek JSON’la karşılaştırın.
6. Username’i boş bırakın. Swagger validasyon uyarısını ve tarayıcı ağ panelinde HTTP çağrısı oluşmadığını birlikte gösterin.
7. Rate limit oluşursa kodu, `X-RateLimit-Remaining` ve `Retry-After` değerlerini kaydedin. Canlı demo için geçmiş PDF görüntüsü ve çevrimdışı mock testi kullanılabilir.
