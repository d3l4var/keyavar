from __future__ import annotations

import copy
import json
from datetime import datetime, timedelta
from math import gcd
from pathlib import Path

import yaml
from jsonschema import Draft202012Validator, FormatChecker, ValidationError
from openapi_spec_validator import validate_spec

ROOT = Path(__file__).resolve().parents[2]
SCHEMA_PATH = ROOT / "docs/integration/schemas/catalog-price-snapshot-page.v1.schema.json"
FIXTURE_PATH = ROOT / "docs/integration/examples/catalog-snapshot-page.valid.json"
OPENAPI_PATH = ROOT / "docs/integration/openapi/catalog-price-snapshot.v1.yaml"
EXTERNAL_SCHEMA_REF = "../schemas/catalog-price-snapshot-page.v1.schema.json"
INTERNAL_SCHEMA_REF = "#/components/schemas/CatalogPriceSnapshotPage"
EXPECTED_SCHEMA_REF_COUNT = 3
INT64_MAX = 9_223_372_036_854_775_807
MIN_SNAPSHOT_LIFETIME = timedelta(hours=24)


def parse_utc_z(value: str) -> datetime:
    if not value.endswith("Z"):
        raise ValueError(f"timestamp is not UTC Z: {value!r}")
    return datetime.fromisoformat(value[:-1] + "+00:00")


def main() -> None:
    schema = json.loads(SCHEMA_PATH.read_text(encoding="utf-8"))
    fixture = json.loads(FIXTURE_PATH.read_text(encoding="utf-8"))
    openapi = yaml.safe_load(OPENAPI_PATH.read_text(encoding="utf-8"))

    Draft202012Validator.check_schema(schema)
    validator = Draft202012Validator(schema, format_checker=FormatChecker())

    # WA-04 fixture matrix: every examples/*.valid.json must satisfy schema + semantics.
    fixtures = sorted(FIXTURE_PATH.parent.glob("*.valid.json"))
    assert fixtures, "no valid fixture files found in examples/"
    for fpath in fixtures:
        loaded = json.loads(fpath.read_text(encoding="utf-8"))
        validator.validate(loaded)
        assert_snapshot_semantics(loaded)
    assert FIXTURE_PATH in fixtures, "canonical fixture file missing"

    validator.validate(fixture)
    assert_snapshot_semantics(fixture)

    invalid_page_size = copy.deepcopy(fixture)
    invalid_page_size["page_size"] = 1
    assert_semantic_rejection(invalid_page_size, "oversized page")

    invalid_duplicate = copy.deepcopy(fixture)
    invalid_duplicate["items"].append(copy.deepcopy(invalid_duplicate["items"][0]))
    assert_semantic_rejection(invalid_duplicate, "duplicate source identity")

    invalid_ratio = copy.deepcopy(fixture)
    invalid_ratio["items"][0]["factor_numerator"] = "12"
    invalid_ratio["items"][0]["factor_denominator"] = "2"
    assert_semantic_rejection(invalid_ratio, "unreduced unit ratio")

    invalid_amount_type = copy.deepcopy(fixture)
    invalid_amount_type["items"][0]["price"]["amount_rial"] = 1250000
    assert_rejected(validator, invalid_amount_type, "numeric rather than string rial amount")

    invalid_amount_range = copy.deepcopy(fixture)
    invalid_amount_range["items"][0]["price"]["amount_rial"] = "9223372036854775808"
    assert_semantic_rejection(invalid_amount_range, "rial amount outside int64 range")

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

    invalid_offset_tz = copy.deepcopy(fixture)
    invalid_offset_tz["generated_at"] = "2026-12-23T15:30:00+03:30"
    assert_rejected(validator, invalid_offset_tz, "timestamp with a numeric UTC offset")

    invalid_lifetime = copy.deepcopy(fixture)
    invalid_lifetime["expires_at"] = "2026-12-23T13:00:00Z"
    assert_semantic_rejection(invalid_lifetime, "snapshot lifetime shorter than 24 hours")

    invalid_short_life = copy.deepcopy(fixture)
    invalid_short_life["expires_at"] = "2026-12-23T11:00:00Z"
    assert_semantic_rejection(invalid_short_life, "snapshot expiring before it is generated")

    invalid_empty_sku = copy.deepcopy(fixture)
    invalid_empty_sku["items"][0]["sku"] = ""
    assert_rejected(validator, invalid_empty_sku, "empty sku string")

    invalid_snapshot_ws = copy.deepcopy(fixture)
    invalid_snapshot_ws["snapshot_id"] = "snapshot id with spaces!"
    assert_rejected(validator, invalid_snapshot_ws, "snapshot_id containing whitespace")

    invalid_validity = copy.deepcopy(fixture)
    invalid_validity["items"][0]["price"]["valid_until"] = "2026-12-22T00:00:00Z"
    assert_semantic_rejection(invalid_validity, "valid_until preceding valid_from")

    # --- WA-04 extended negative matrix ---
    invalid_unpriced_amount = copy.deepcopy(fixture)
    invalid_unpriced_amount["items"][1]["price"] = {
        "status": "unpriced",
        "amount_rial": "1000",
        "currency": "IRR",
        "valid_from": None,
        "valid_until": None,
    }
    assert_rejected(validator, invalid_unpriced_amount, "unpriced price with an amount")

    invalid_priced_null = copy.deepcopy(fixture)
    invalid_priced_null["items"][0]["price"]["amount_rial"] = None
    assert_rejected(validator, invalid_priced_null, "priced price with null amount")

    invalid_active_deactivated = copy.deepcopy(fixture)
    invalid_active_deactivated["items"][0]["deactivated_at"] = "2026-12-23T10:00:00Z"
    assert_rejected(validator, invalid_active_deactivated, "active item with deactivated_at")

    invalid_item_state = copy.deepcopy(fixture)
    invalid_item_state["items"][0]["item_state"] = "archived"
    assert_rejected(validator, invalid_item_state, "unknown item_state enum")

    invalid_factor_leading_zero = copy.deepcopy(fixture)
    invalid_factor_leading_zero["items"][0]["factor_numerator"] = "01"
    assert_rejected(validator, invalid_factor_leading_zero, "factor with leading zero")

    invalid_amount_leading_zero = copy.deepcopy(fixture)
    invalid_amount_leading_zero["items"][0]["price"]["amount_rial"] = "0125"
    assert_rejected(validator, invalid_amount_leading_zero, "amount with leading zero")

    invalid_cursor_terminal = copy.deepcopy(fixture)
    invalid_cursor_terminal["next_cursor"] = "cur-should-be-null"
    assert_rejected(validator, invalid_cursor_terminal, "cursor present on terminal page")

    invalid_long_sku = copy.deepcopy(fixture)
    invalid_long_sku["items"][0]["sku"] = "S" * 129
    assert_rejected(validator, invalid_long_sku, "sku longer than 128 characters")

    invalid_unknown_field = copy.deepcopy(fixture)
    invalid_unknown_field["items"][0]["purchase_cost"] = "100"
    assert_rejected(validator, invalid_unknown_field, "unknown item field (cost leak)")

    invalid_short_snapshot = copy.deepcopy(fixture)
    invalid_short_snapshot["snapshot_id"] = "snap-1"
    assert_rejected(validator, invalid_short_snapshot, "snapshot_id shorter than 16 characters")

    invalid_unit_name_empty = copy.deepcopy(fixture)
    invalid_unit_name_empty["items"][0]["unit_name"] = ""
    assert_rejected(validator, invalid_unit_name_empty, "empty unit_name")

    invalid_source_instance_upper = copy.deepcopy(fixture)
    invalid_source_instance_upper["source_instance_id"] = "AAAAAAA0-0000-4000-8000-00000000000A"
    assert_rejected(validator, invalid_source_instance_upper, "uppercase installation identity")

    assert openapi.get("openapi") == "3.1.0", "OpenAPI document must use 3.1.0"
    openapi_for_validation = copy.deepcopy(openapi)
    schema_ref_count = replace_external_schema_refs(openapi_for_validation)
    assert schema_ref_count == EXPECTED_SCHEMA_REF_COUNT, (
        f"Expected {EXPECTED_SCHEMA_REF_COUNT} external catalog schema references, "
        f"found {schema_ref_count}"
    )

    bundled_schema = copy.deepcopy(schema)
    rewrite_schema_internal_refs(bundled_schema)
    openapi_for_validation.setdefault("components", {}).setdefault("schemas", {})[
        "CatalogPriceSnapshotPage"
    ] = bundled_schema
    validate_spec(openapi_for_validation)

    referenced_schema = OPENAPI_PATH.parent / EXTERNAL_SCHEMA_REF
    assert referenced_schema.resolve() == SCHEMA_PATH.resolve()
    assert referenced_schema.is_file(), "OpenAPI external JSON Schema reference is missing"

    print("PASS: JSON Schema meta-validation")
    print("PASS: valid snapshot fixtures (matrix: %d file(s))" % len(fixtures))
    print("PASS: page-size, unique-identity, reduced-ratio, int64, snapshot-lifetime and validity-order semantic checks")
    print("PASS: JSON Schema negative cases (WA-04 matrix)")
    print("PASS: OpenAPI 3.1 validation with locally bundled external schema")
    print("PASS: OpenAPI external schema reference path and count")


def replace_external_schema_refs(value: object) -> int:
    if isinstance(value, dict):
        count = 0
        for key, child in list(value.items()):
            if key == "$ref" and child == EXTERNAL_SCHEMA_REF:
                value[key] = INTERNAL_SCHEMA_REF
                count += 1
            else:
                count += replace_external_schema_refs(child)
        return count
    if isinstance(value, list):
        return sum(replace_external_schema_refs(item) for item in value)
    return 0


def rewrite_schema_internal_refs(value: object) -> None:
    if isinstance(value, dict):
        for key, child in list(value.items()):
            if key == "$ref" and isinstance(child, str) and child.startswith("#/$defs/"):
                value[key] = (
                    "#/components/schemas/CatalogPriceSnapshotPage/"
                    + child.removeprefix("#/")
                )
            else:
                rewrite_schema_internal_refs(child)
    elif isinstance(value, list):
        for item in value:
            rewrite_schema_internal_refs(item)


def assert_snapshot_semantics(instance: dict) -> None:
    if len(instance["items"]) > instance["page_size"]:
        raise ValueError("items exceeds page_size")

    generated_at = parse_utc_z(instance["generated_at"])
    expires_at = parse_utc_z(instance["expires_at"])
    if expires_at - generated_at < MIN_SNAPSHOT_LIFETIME:
        raise ValueError("snapshot lifetime is shorter than the 24 hour minimum")

    seen: set[tuple[str, str]] = set()
    for item in instance["items"]:
        identity = (item["source_product_id"], item["source_product_unit_id"])
        if identity in seen:
            raise ValueError("duplicate source product/unit identity")
        seen.add(identity)

        numerator = int(item["factor_numerator"])
        denominator = int(item["factor_denominator"])
        if numerator > INT64_MAX or denominator > INT64_MAX:
            raise ValueError("unit ratio exceeds signed 64-bit range")
        if gcd(numerator, denominator) != 1:
            raise ValueError("unit ratio is not in lowest terms")

        price = item["price"]
        if price is not None and price["status"] == "priced":
            amount = int(price["amount_rial"])
            if amount > INT64_MAX:
                raise ValueError("rial amount exceeds signed 64-bit range")
            if price["valid_from"] is not None and price["valid_until"] is not None:
                if parse_utc_z(price["valid_until"]) < parse_utc_z(price["valid_from"]):
                    raise ValueError("valid_until precedes valid_from")


def assert_semantic_rejection(instance: dict, label: str) -> None:
    try:
        assert_snapshot_semantics(instance)
    except ValueError:
        return
    raise AssertionError(f"Semantic validation unexpectedly accepted {label}")


def assert_rejected(validator: Draft202012Validator, instance: dict, label: str) -> None:
    try:
        validator.validate(instance)
    except ValidationError:
        return
    raise AssertionError(f"Schema unexpectedly accepted {label}")


if __name__ == "__main__":
    main()
