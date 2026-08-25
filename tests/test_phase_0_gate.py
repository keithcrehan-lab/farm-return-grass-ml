"""Integration-level checks mirroring `scientific/PHASE_GATES.md`'s
Phase 0 exit gate. Each assertion below corresponds to one bullet in that
gate's "PASS only when" list.
"""

from __future__ import annotations

from grassml.mappings import load_experimental_mapping
from grassml.paths import repo_root
from grassml.registry import load_data_registry
from grassml.reporting import build_report_metadata
from grassml.rights import RightsClass, RightsPolicyError, assert_commercial_candidate_allowed
from grassml.schemas import load_measurement_event_schema


def test_repository_structure_exists() -> None:
    root = repo_root()
    for relative in [
        "CLAUDE.md",
        "scientific/PHASE_GATES.md",
        "scientific/DATASET_POLICY.md",
        "scientific/VALIDATION_PROTOCOL.md",
        "scientific/TARGET_DEFINITION.md",
        "scientific/QUALITY_RUBRIC.md",
        "scientific/SOURCE_VERIFICATION.md",
        "architecture/SCIENTIFIC_ARCHITECTURE.md",
        "integration/FARM_RETURN_BOUNDARY.md",
        "configs/data_registry.yaml",
        "configs/datasets/montado_v6.yaml",
        "schemas/measurement_event.schema.yaml",
        "schemas/source_auxiliary_feature_record.schema.yaml",
        "mappings/montado_experimental_mapping.yaml",
        "src/grassml/__init__.py",
    ]:
        assert (root / relative).exists(), f"missing expected Phase 0 artefact: {relative}"


def test_schemas_validate() -> None:
    schema = load_measurement_event_schema()
    assert schema.fields  # non-empty and loaded without raising


def test_dataset_registry_is_machine_readable() -> None:
    registry = load_data_registry()
    assert len(registry) >= 5


def test_rights_class_is_mechanically_enforced() -> None:
    try:
        assert_commercial_candidate_allowed(
            RightsClass.RESEARCH_RESTRICTED, dataset_id="vistamilk_irish_grass_clover"
        )
        raised = False
    except RightsPolicyError:
        raised = True
    assert raised


def test_volatile_run_metadata_is_separated_from_biological_identity() -> None:
    manifest = build_report_metadata(dataset_id="montado_v6", dataset_version="6")
    schema = load_measurement_event_schema()
    for volatile_field in ("git_commit", "build_timestamp_utc", "pipeline_version"):
        assert volatile_field not in schema.fields
    assert manifest.git_commit is not None


def test_no_model_training_is_needed_to_pass_phase_0() -> None:
    """There is no training entry point in this package at all."""
    import grassml

    assert not hasattr(grassml, "train")
    assert not hasattr(grassml, "fit_model")


def test_target_rule_dm_kg_ha_never_silently_equated_with_product_profile() -> None:
    mapping = load_experimental_mapping()
    assert mapping["column_map"]["Kg MS/ha"] == "dm_kg_ha"
    assert "grazing_available_dm_above_4cm_kg_ha" not in mapping["column_map"].values()
    assert mapping["constants"]["product_target_profile_compatibility"] == "not_established"
