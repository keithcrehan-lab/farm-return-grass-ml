from __future__ import annotations

import pytest

from grassml.rights import (
    DatasetRights,
    RightsClass,
    RightsPolicyError,
    assert_commercial_candidate_allowed,
)


def test_commercial_compatible_dataset_is_allowed() -> None:
    assert_commercial_candidate_allowed(
        RightsClass.COMMERCIAL_COMPATIBLE, dataset_id="montado_v6"
    )


def test_research_restricted_dataset_is_rejected() -> None:
    """CLAUDE.md rule 27 / DATASET_POLICY.md: VistaMilk and the Teagasc
    AYAF datasets must never enter a commercial_candidate lineage without
    explicit permission/legal clearance."""
    with pytest.raises(RightsPolicyError):
        assert_commercial_candidate_allowed(
            RightsClass.RESEARCH_RESTRICTED, dataset_id="vistamilk_irish_grass_clover"
        )


def test_unknown_pending_review_dataset_is_rejected() -> None:
    with pytest.raises(RightsPolicyError):
        assert_commercial_candidate_allowed(
            RightsClass.UNKNOWN_PENDING_REVIEW, dataset_id="some_new_dataset"
        )


def test_restricted_dataset_allowed_only_with_explicit_override() -> None:
    with pytest.raises(RightsPolicyError):
        assert_commercial_candidate_allowed(
            RightsClass.RESEARCH_RESTRICTED, dataset_id="teagasc_ayaf_grass_yield_datasets"
        )
    # Only an explicit, separately-recorded override lets it through.
    assert_commercial_candidate_allowed(
        RightsClass.RESEARCH_RESTRICTED,
        dataset_id="teagasc_ayaf_grass_yield_datasets",
        permission_override=True,
    )


def test_unrecognised_rights_class_string_is_rejected() -> None:
    with pytest.raises(RightsPolicyError):
        assert_commercial_candidate_allowed("totally_made_up_class", dataset_id="x")


def test_dataset_rights_model_accepts_montado_values() -> None:
    rights = DatasetRights(
        dataset_licence="CC-BY-4.0",
        rights_class=RightsClass.COMMERCIAL_COMPATIBLE,
        legal_review_required_before_production=True,
    )
    assert rights.rights_class is RightsClass.COMMERCIAL_COMPATIBLE
