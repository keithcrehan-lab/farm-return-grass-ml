from __future__ import annotations

from grassml.provenance import RunManifest, canonical_content_hash


def test_content_hash_ignores_volatile_fields() -> None:
    """PHASE_GATES.md automatic FAIL: a volatile timestamp must never be
    included in the stable biological identity/content hash."""
    record_run_1 = {
        "measurement_event_id": "abc-123",
        "dm_kg_ha": 1400.0,
        "build_timestamp_utc": "2026-08-25T09:00:00+00:00",
        "git_commit": "aaaaaaa",
        "pipeline_version": "0.0.1",
    }
    record_run_2 = {
        "measurement_event_id": "abc-123",
        "dm_kg_ha": 1400.0,
        "build_timestamp_utc": "2026-08-26T14:32:11+00:00",
        "git_commit": "bbbbbbb",
        "pipeline_version": "0.0.2",
    }
    assert canonical_content_hash(record_run_1) == canonical_content_hash(record_run_2)


def test_content_hash_changes_if_biological_content_changes() -> None:
    base = {"measurement_event_id": "abc-123", "dm_kg_ha": 1400.0}
    changed = {"measurement_event_id": "abc-123", "dm_kg_ha": 1401.0}
    assert canonical_content_hash(base) != canonical_content_hash(changed)


def test_content_hash_is_key_order_independent() -> None:
    a = {"x": 1, "y": 2}
    b = {"y": 2, "x": 1}
    assert canonical_content_hash(a) == canonical_content_hash(b)


def test_run_manifest_to_dict_round_trips_volatile_fields() -> None:
    manifest = RunManifest(
        git_commit="deadbeef",
        pipeline_version="0.0.1",
        dataset_id="montado_v6",
        dataset_version="6",
        build_timestamp_utc="2026-08-25T09:00:00+00:00",
        environment={"python": "3.12"},
    )
    as_dict = manifest.to_dict()
    assert as_dict["git_commit"] == "deadbeef"
    assert as_dict["dataset_id"] == "montado_v6"
    assert as_dict["environment"] == {"python": "3.12"}
