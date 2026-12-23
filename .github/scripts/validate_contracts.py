from __future__ import annotations

import copy
import json
from pathlib import Path

import yaml
from jsonschema import Draft202012Validator, FormatChecker, ValidationError
from openapi_spec_validator import validate_spec

ROOT = Path(__file__).resolve().parents[2]
SCHEMA_PATH = ROOT / "docs/integration/schemas/catalog-price-snapshot-page.v1.schema.json"
FIXTURE_PATH = ROOT / "docs/integration/examples/catalog-snapshot-page.valid.json"
OPENAPI_PATH = ROOT / "docs/integration/openapi/catalog-price-snapshot.v1.yaml"


def main() -> None:
    schema = json.loads(SCHEMA_PATH.read_text(encoding="utf-8"))
    fixture = json.loads(FIXTURE_PATH.read_text(encoding="utf-8"))
    openapi = yaml.safe_load(OPENAPI_PATH.read_text(encoding="utf-8"))

    Draft202012Validator.check_schema(schema)
    validator = Draft202012Validator(schema, format_checker=FormatChecker())
    validator.validate(fixture)
    assert_page_bound(fixture)

    invalid_page_size = copy.deepcopy(fixture)
    invalid_page_size["page_size"] = 1
    try:
        assert_page_bound(invalid_page_size)
    except ValueError:
        pass
    else:
        raise AssertionError("Page-size semantic check accepted an oversized page")

    invalid_currency = copy.deepcopy(fixture)
    invalid_currency["items"][0]["price"]["currency"] = "USD"
    assert_rejected(validator, invalid_currency, "non-IRR currency")

    invalid_cursor = copy.deepcopy(fixture)
    invalid_cursor["has_more"] = True
    assert_rejected(validator, invalid_cursor, "missing continuation cursor")

    invalid_identity = copy.deepcopy(fixture)
    invalid_identity["source_instance_id"] = "not-a-uuid"
    assert_rejected(validator, invalid_identity, "malformed installation identity")

    invalid_tombstone = copy.deepcopy(fixture)
    invalid_tombstone["items"][1]["deactivated_at"] = None
    assert_rejected(validator, invalid_tombstone, "inactive item without deactivation timestamp")

    assert openapi.get("openapi") == "3.1.0", "OpenAPI document must use 3.1.0"
    validate_spec(openapi, base_uri=OPENAPI_PATH.as_uri())

    referenced_schema = OPENAPI_PATH.parent / "schemas/catalog-price-snapshot-page.v1.schema.json"
    assert referenced_schema.resolve() == SCHEMA_PATH.resolve()
    assert referenced_schema.is_file(), "OpenAPI external JSON Schema reference is missing"

    print("PASS: JSON Schema meta-validation")
    print("PASS: valid snapshot fixture and page-size semantic check")
    print("PASS: invalid currency rejected")
    print("PASS: cursor/has_more mismatch rejected")
    print("PASS: malformed installation ID rejected")
    print("PASS: malformed tombstone rejected")
    print("PASS: OpenAPI 3.1 validation")
    print("PASS: OpenAPI external schema reference")


def assert_page_bound(instance: dict) -> None:
    if len(instance["items"]) > instance["page_size"]:
        raise ValueError("items exceeds page_size")


def assert_rejected(validator: Draft202012Validator, instance: dict, label: str) -> None:
    try:
        validator.validate(instance)
    except ValidationError:
        return
    raise AssertionError(f"Schema unexpectedly accepted {label}")


if __name__ == "__main__":
    main()
