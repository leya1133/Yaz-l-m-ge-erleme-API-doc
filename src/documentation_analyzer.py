import hashlib
import json

from config.settings import ENDPOINTS, META, SPEC


class Contract:
    def __init__(self, document, metadata=None):
        self.document = document
        self.metadata = metadata or {}
        self.version = document["openapi"]
        if not self.version.startswith(("3.0.", "3.1.")):
            raise ValueError(f"Desteklenmeyen OpenAPI sürümü {self.version}")

    @classmethod
    def load(cls):
        if not SPEC.exists() or not META.exists():
            raise ValueError("OpenAPI dosyası eksik. python scripts/download_openapi.py komutunu çalıştırın.")
        raw = SPEC.read_bytes()
        metadata = json.loads(META.read_text(encoding="utf-8"))
        if hashlib.sha256(raw).hexdigest() != metadata["sha256"]:
            raise ValueError("OpenAPI SHA-256 doğrulaması başarısız.")
        return cls(json.loads(raw), metadata)

    def pointer(self, ref):
        if not ref.startswith("#/"):
            raise ValueError(f"Yerel olmayan OpenAPI referansı: {ref}")
        from urllib.parse import unquote
        node = self.document
        for key in unquote(ref[2:]).split("/"):
            node = node[key.replace("~1", "/").replace("~0", "~")]
        return node

    def resolve(self, node):
        visited = set()
        while "$ref" in node:
            ref = node["$ref"]
            if ref in visited:
                raise ValueError("Döngüsel OpenAPI nesne referansı.")
            visited.add(ref)
            node = self.pointer(ref)
        return node

    def operation(self, path):
        return self.resolve(self.document["paths"][path])["get"]

    def parameters(self, path):
        item = self.resolve(self.document["paths"][path])
        parameters = {}
        for raw in item.get("parameters", []) + self.operation(path).get("parameters", []):
            param = self.resolve(raw)
            parameters[param["in"], param["name"]] = param
        return list(parameters.values())

    def parameter(self, path, name):
        return next((p for p in self.parameters(path) if p["name"] == name), {})

    def inventory(self):
        items = []
        for path in ENDPOINTS:
            operation = self.operation(path)
            params = []
            for param in self.parameters(path):
                entry = dict(param)
                if "schema" in entry:
                    entry["schema"] = self.resolve(entry["schema"])
                params.append(entry)
            responses = {code: self.resolve(value) for code, value in operation["responses"].items()}
            items.append({
                "path": path, "method": "GET", "operation_id": operation.get("operationId"),
                "description": operation.get("description"), "parameters": params,
                "request_body": operation.get("requestBody"), "responses": responses,
                "official_docs": operation.get("externalDocs", {}).get("url"),
            })
        return items
