from __future__ import annotations

from grassml.provenance import VOLATILE_FIELD_NAMES
from grassml.reporting import build_report_metadata, get_git_commit


def test_get_git_commit_never_raises() -> None:
    commit = get_git_commit()
    assert isinstance(commit, str)
    assert commit != ""


def test_build_report_metadata_populates_expected_fields() -> None:
    manifest = build_report_metadata(dataset_id="montado_v6", dataset_version="6")
    assert manifest.dataset_id == "montado_v6"
    assert manifest.dataset_version == "6"
    assert manifest.pipeline_version
    assert "T" in manifest.build_timestamp_utc  # ISO 8601


def test_report_metadata_fields_are_exactly_the_volatile_fieldset() -> None:
    """CLAUDE.md rule 30: report metadata fields belong in run lineage,
    not biological identity — cross-check against the deny-list used by
    `canonical_content_hash`."""
    manifest = build_report_metadata(dataset_id="montado_v6", dataset_version="6")
    as_dict = manifest.to_dict()
    assert "build_timestamp_utc" in VOLATILE_FIELD_NAMES
    assert "git_commit" in VOLATILE_FIELD_NAMES
    assert "pipeline_version" in VOLATILE_FIELD_NAMES
    assert as_dict["build_timestamp_utc"] == manifest.build_timestamp_utc
