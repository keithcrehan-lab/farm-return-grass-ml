from __future__ import annotations

from grassml.registry import load_data_registry, load_montado_v6_config
from grassml.rights import RightsClass


def test_data_registry_loads_all_expected_datasets() -> None:
    registry = load_data_registry()
    expected_ids = {
        "montado_v6",
        "north_wyke_rpm",
        "brazil_312_v5",
        "vistamilk_irish_grass_clover",
        "teagasc_ayaf_grass_yield_datasets",
    }
    assert expected_ids <= set(registry)


def test_montado_v6_is_commercial_compatible_and_active() -> None:
    registry = load_data_registry()
    montado = registry["montado_v6"]
    assert montado.rights_class is RightsClass.COMMERCIAL_COMPATIBLE
    assert montado.dataset_licence == "CC-BY-4.0"
    assert montado.role == "phase_1_primary"


def test_vistamilk_and_teagasc_are_restricted() -> None:
    """DATASET_POLICY.md: these two are non-commercial and must be
    registered as research_restricted, not commercial_compatible."""
    registry = load_data_registry()
    for dataset_id in ("vistamilk_irish_grass_clover", "teagasc_ayaf_grass_yield_datasets"):
        assert registry[dataset_id].rights_class is RightsClass.RESEARCH_RESTRICTED


def test_montado_article_licence_is_tracked_separately_from_dataset_licence() -> None:
    registry = load_data_registry()
    montado_raw = registry["montado_v6"].raw
    assert montado_raw["rights"]["dataset_licence"] == "CC-BY-4.0"
    assert montado_raw["article"]["licence"] == "CC-BY-NC-4.0"
    assert montado_raw["rights"]["dataset_licence"] != montado_raw["article"]["licence"]


def test_montado_v6_config_records_the_704_vs_705_discrepancy() -> None:
    config = load_montado_v6_config()
    actual = config["source"]["actual_uploaded_package"]
    assert actual["csv_data_records_each"] == 704
    assert config["source"]["publication_metadata"]["samples_reported"] == 705
    assert actual["discrepancy_status"] == (
        "published_705_vs_actual_704_data_records_requires_documentation"
    )


def test_montado_v6_config_never_asserts_705_as_actual_records() -> None:
    """ACTUAL_SOURCE_PACKAGE_AUDIT.md implication 1: do not hard-code 705
    as the expected number of actual biological records."""
    config = load_montado_v6_config()
    assert config["biology"]["target"]["actual_missing_values"] == 0
    assert config["source"]["actual_uploaded_package"]["csv_data_records_each"] != 705


def test_montado_v6_config_target_is_dm_kg_ha_from_kg_ms_ha_only() -> None:
    config = load_montado_v6_config()
    target = config["biology"]["target"]
    assert target["canonical_name"] == "dm_kg_ha"
    assert target["source_column_exact"] == "Kg MS/ha"
    assert target["intended_irish_target_equivalent"] is False
