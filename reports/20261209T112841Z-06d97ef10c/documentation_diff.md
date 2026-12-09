# OpenAPI düzeltme değerlendirmesi

T02 canlı 404 kanıtına dayalı proje önerisi.

```diff
--- seçilen OpenAPI
+++ proje önerisi
@@ -12,3 +12,5 @@
   headers:
     Link:
       $ref: '#/components/headers/link'
+'404':
+  $ref: '#/components/responses/not_found'
```
