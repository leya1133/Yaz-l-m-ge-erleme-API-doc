import re
from urllib.parse import quote


def required_errors(contract, endpoint, values):
    errors = []
    for parameter in contract.parameters(endpoint):
        name = parameter["name"]
        value = values.get(name)
        if (parameter["in"] == "path" and parameter.get("required")
                and (not isinstance(value, str) or not value.strip())):
            errors.append(name)
    return errors


def render_path(endpoint, values):
    def encode(match):
        value = values[match[1]]
        if not re.fullmatch(r"[A-Za-z0-9_.-]+", value) or value in {".", ".."}:
            raise ValueError("Geçersiz path segmenti.")
        return quote(value, safe="")
    return re.sub(r"\{([^}]+)\}", encode, endpoint)
