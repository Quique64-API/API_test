"""Validate illustrative contracts; never authorize execution."""
import json
from jsonschema import Draft202012Validator
from contract_checks import ROOT, load_json, schema_errors, bundle_errors


def validate_all():
    results = {}
    examples = {}
    for name in ("job", "plan", "result", "handoff"):
        schema = load_json(ROOT / "contracts" / f"{name}.schema.json")
        example = load_json(ROOT / "examples" / f"{name}.example.json")
        Draft202012Validator.check_schema(schema)
        errors = schema_errors(name, example)
        if errors:
            raise ValueError(errors)
        examples[name] = example
        results[name] = {"schema_valid": True, "example_valid": True}
    errors = bundle_errors(examples["job"], examples["plan"], examples["result"])
    if errors:
        raise ValueError(errors)
    results["example_bundle"] = {"cross_contract_valid": True, "plan_status": examples["plan"]["status"], "result_status": examples["result"]["status"]}
    return results


if __name__ == "__main__":
    print(json.dumps(validate_all(), indent=2))
