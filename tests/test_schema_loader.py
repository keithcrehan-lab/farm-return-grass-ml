from __future__ import annotations

from typing import Any

from grassml.schemas import (
    Schema,
    load_measurement_event_schema,
    load_source_auxiliary_feature_record_schema,
)

_PLACEHOLDER_BY_TYPE: dict[str, Any] = {
    "string": "placeholder",
    "float": 0.0,
    "integer": 0,
    "boolean": True,
    "date": "2019-01-09",
    "datetime": "2019-01-09T00:00:00+00:00",
    "json": {},
    "array[string]": [],
}


def _synthesize_valid_row(schema: Schema) -> dict[str, Any]:
    """Build a minimal structurally-valid row straight from the schema
    itself: nullable fields get None, non-nullable fields get a
    type-appropriate placeholder. This keeps the test robust to future
    field additions in the YAML without hand-maintaining ~50 keys."""
    row: dict[str, Any] = {}
    for name, field in schema.fields.items():
        # A fixed/allowed value always wins, even over a permissive
        # `nullable` default, since None would otherwise violate it.
        if field.const_value is not None:
            row[name] = field.const_value
        elif field.allowed:
            row[name] = field.allowed[0]
        elif field.nullable:
            row[name] = None
        else:
            row[name] = _PLACEHOLDER_BY_TYPE.get(field.type, "placeholder")
    return row


def test_measurement_event_schema_loads() -> None:
    schema = load_measurement_event_schema()
    assert schema.name == "measurement_event_v0_3"
    assert schema.primary_key == "measurement_event_id"
    assert "dm_kg_ha" in schema.fields
    assert "measurement_event_id" in schema.fields


def test_measurement_event_synthetic_valid_row_has_no_errors() -> None:
    schema = load_measurement_event_schema()
    row = _synthesize_valid_row(schema)
    assert schema.validate_row(row) == []


def test_measurement_event_missing_required_field_is_an_error() -> None:
    schema = load_measurement_event_schema()
    row = _synthesize_valid_row(schema)
    del row["measurement_event_id"]
    errors = schema.validate_row(row)
    assert any("measurement_event_id" in e for e in errors)


def test_measurement_event_non_nullable_field_rejects_none() -> None:
    schema = load_measurement_event_schema()
    row = _synthesize_valid_row(schema)
    assert schema.fields["source_dataset_id"].nullable is False
    row["source_dataset_id"] = None
    errors = schema.validate_row(row)
    assert any("source_dataset_id" in e for e in errors)


def test_measurement_event_unexpected_field_is_an_error() -> None:
    schema = load_measurement_event_schema()
    row = _synthesize_valid_row(schema)
    row["totally_unexpected_column"] = "x"
    errors = schema.validate_row(row)
    assert any("totally_unexpected_column" in e for e in errors)


def test_measurement_event_crs_default_is_epsg4326() -> None:
    schema = load_measurement_event_schema()
    assert schema.fields["crs"].default == "EPSG:4326"


def test_dm_kg_ha_is_nullable_so_missing_targets_are_preserved_not_dropped() -> None:
    """CLAUDE.md rule 7/3: a missing target must never force the row to
    be dropped; the schema must allow dm_kg_ha to be null."""
    schema = load_measurement_event_schema()
    assert schema.fields["dm_kg_ha"].nullable is True
    assert schema.fields["target_observed_flag"].nullable is False


def test_box_cox_fields_are_not_present_in_canonical_schema() -> None:
    """CLAUDE.md rule 9: Box-Cox columns are never canonical physical
    targets, so they must not appear as canonical schema fields at all."""
    schema = load_measurement_event_schema()
    assert not any("boxcox" in name.lower() for name in schema.fields)


def test_source_auxiliary_schema_loads() -> None:
    schema = load_source_auxiliary_feature_record_schema()
    assert "feature_family" in schema.fields
    assert "canonical_feature" in schema.fields


def test_source_auxiliary_feature_origin_is_locked_to_source_auxiliary() -> None:
    """CLAUDE.md rules 21/22: source-supplied weather/satellite features
    are source_auxiliary, never canonical."""
    schema = load_source_auxiliary_feature_record_schema()
    row = _synthesize_valid_row(schema)
    assert row["feature_origin"] == "source_auxiliary"
    assert row["canonical_feature"] is False

    row["feature_origin"] = "canonical_remote_sensing"
    errors = schema.validate_row(row)
    assert any("feature_origin" in e for e in errors)


def test_source_auxiliary_feature_family_is_restricted_to_allowed_set() -> None:
    schema = load_source_auxiliary_feature_record_schema()
    row = _synthesize_valid_row(schema)
    row["feature_family"] = "not_a_real_family"
    errors = schema.validate_row(row)
    assert any("feature_family" in e for e in errors)
