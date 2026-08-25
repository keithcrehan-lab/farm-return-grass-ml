from __future__ import annotations

from grassml.mappings import (
    load_experimental_mapping,
    load_sentinel2_mapping,
    load_weather_mapping,
)


def test_experimental_mapping_maps_kg_ms_ha_to_dm_kg_ha() -> None:
    mapping = load_experimental_mapping()
    assert mapping["column_map"]["Kg MS/ha"] == "dm_kg_ha"
    assert mapping["column_map"]["Kg MV/ha"] == "fresh_matter_kg_ha"


def test_experimental_mapping_excludes_box_cox_from_the_column_map() -> None:
    """CLAUDE.md rule 9: Box-Cox columns are never canonical physical
    targets — they must never appear as a `column_map` destination."""
    mapping = load_experimental_mapping()
    mapped_targets = set(mapping["column_map"].values())
    assert not any("boxcox" in target.lower() for target in mapped_targets)
    box_cox_sources = [c for c in mapping["column_map"] if "BoxCox" in c]
    assert box_cox_sources == []
    assert "Kg MS/ha_BoxCox" in mapping["preserve_but_do_not_map_to_physical_target"]


def test_experimental_mapping_leaves_cut_height_unestablished() -> None:
    """CLAUDE.md rule 11: cut height remains null unless a primary source
    proves it."""
    mapping = load_experimental_mapping()
    constants = mapping["constants"]
    assert constants["cut_height_cm"] is None
    assert constants["cut_height_status"] == "not_established_in_verified_montado_source"


def test_experimental_mapping_records_verified_drying_protocol() -> None:
    mapping = load_experimental_mapping()
    constants = mapping["constants"]
    assert constants["drying_temperature_c"] == 65
    assert constants["drying_duration_hours"] == 72


def test_experimental_mapping_does_not_assert_product_target_compatibility() -> None:
    """CLAUDE.md rules 35/36: never treat MontadoDB dm_kg_ha as
    equivalent to the Irish 4 cm grazing product target by default."""
    mapping = load_experimental_mapping()
    assert mapping["constants"]["product_target_profile_compatibility"] == "not_established"
    assert mapping["constants"]["product_target_profile_id"] is None


def test_weather_mapping_marks_weather_as_non_canonical() -> None:
    mapping = load_weather_mapping()
    assert mapping["role"] == "source_auxiliary"
    assert mapping["canonical_weather"] is False


def test_weather_mapping_preserves_raw_headers_for_every_feature_column() -> None:
    mapping = load_weather_mapping()
    for spec in mapping["feature_columns"].values():
        assert spec["preserve_raw_header"] is True


def test_sentinel2_mapping_marks_remote_sensing_as_non_canonical() -> None:
    mapping = load_sentinel2_mapping()
    assert mapping["role"] == "source_auxiliary"
    assert mapping["canonical_remote_sensing"] is False


def test_sentinel2_mapping_requires_future_observation_flag() -> None:
    """CLAUDE.md rule 19: every satellite record with an acquisition date
    must carry a signed offset and a future_image_flag when offset > 0."""
    mapping = load_sentinel2_mapping()
    assert "future_observation_flag" in mapping["required_derived_audit_fields"]
    assert "signed_offset_days" in mapping["required_derived_audit_fields"]


def test_sentinel2_mapping_accepts_both_hyphen_and_underscore_aliases() -> None:
    mapping = load_sentinel2_mapping()
    assert set(mapping["source_file_candidates"]) == {"Sentinel-2.csv", "Sentinel_2.csv"}
