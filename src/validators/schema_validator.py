from jsonschema.exceptions import SchemaError
from openapi_schema_validator import OAS30Validator, OAS31Validator
from referencing import Registry, Resource
from referencing.exceptions import Unresolvable
from referencing.jsonschema import DRAFT202012

ROOT_URI = "urn:github:openapi"


def select_content(response, media):
    content = response.get("content", {})
    for key in (media, media.partition("/")[0] + "/*", "*/*"):
        if media and key in content:
            return content[key]
    return None


def compare_examples(contract, response, media, body):
    definition = select_content(response, media) or {}
    examples = {
        name: contract.resolve(example)["value"]
        for name, example in definition.get("examples", {}).items()
        if "value" in contract.resolve(example)
    }
    if "example" in definition:
        examples["inline"] = definition["example"]

    def sample(value):
        return value[0] if isinstance(value, list) and value else value

    actual = sample(body)
    results = []
    for name, example in examples.items():
        expected = sample(example)
        result = {
            "example": name, "example_type": type(example).__name__, "actual_type": type(body).__name__,
        }
        if isinstance(expected, dict) and isinstance(actual, dict):
            result["example_only_keys"] = sorted(expected.keys() - actual.keys())
            result["actual_only_keys"] = sorted(actual.keys() - expected.keys())
            result["different_field_types"] = sorted(
                key for key in expected.keys() & actual.keys() if type(expected[key]) is not type(actual[key])
            )
        results.append(result)
    return results


def validate_json(contract, schema, body):
    cls = OAS30Validator if contract.version.startswith("3.0.") else OAS31Validator
    resource = Resource(contract.document, DRAFT202012)
    registry = Registry().with_resource(ROOT_URI, resource)
    cls.check_schema(schema)
    validator = cls(
        schema, registry=registry, _resolver=registry.resolver(ROOT_URI),
        format_checker=cls.FORMAT_CHECKER,
    )
    errors = []
    for error in validator.iter_errors(body):
        errors.append({
            "path": error.json_path, "rule": error.validator,
            "expected": error.validator_value,
            "actual_summary": type(error.instance).__name__,
        })
        if len(errors) == 30:
            break
    return errors


def evaluate_response(contract, response, reply):
    media = reply.headers.get("content-type", "").partition(";")[0].strip().lower()
    selected = select_content(response, media)
    if selected is None:
        if response.get("content"):
            return "SCHEMA_MISMATCH", [{"path": "$", "rule": "content-type",
                "expected": list(response["content"]), "actual_summary": media}]
        return "NO_SCHEMA", []
    if "schema" not in selected:
        return "NO_SCHEMA", []
    if "json" not in media:
        return "NO_SCHEMA", []
    if not reply.json_ok:
        return "SCHEMA_MISMATCH", [{"path": "$", "rule": "JSON", "expected": "Geçerli JSON",
                                    "actual_summary": "JSON ayrıştırılamadı"}]
    try:
        errors = validate_json(contract, selected["schema"], reply.body)
    except (SchemaError, KeyError, ValueError, Unresolvable):
        return "VALIDATOR_ERROR", []
    return ("SCHEMA_MISMATCH" if errors else "VALID"), errors
