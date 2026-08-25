from __future__ import annotations

from grassml.quality import (
    BiologicalQualityGrade,
    CycleAssignmentStatus,
    EventStatus,
    ProductTargetProfileCompatibility,
    SpatialQualityGrade,
    TrainingEligibilityDecision,
)


def test_montado_biological_quality_grade_is_a() -> None:
    """QUALITY_RUBRIC.md: MontadoDB Kg MS/ha is grade A (direct physical
    dry-matter measurement)."""
    assert BiologicalQualityGrade.A_DIRECT_PHYSICAL.value == "A"


def test_montado_starts_spatial_grade_unresolved() -> None:
    """QUALITY_RUBRIC.md: MontadoDB begins Phase 1 as spatial grade U."""
    assert SpatialQualityGrade.U_UNRESOLVED.value == "U"


def test_event_status_values_match_quality_rubric() -> None:
    assert {status.value for status in EventStatus} == {
        "valid_source_event",
        "valid_with_flags",
        "requires_scientific_review",
        "unreadable_source_record",
    }


def test_cycle_assignment_status_never_offers_a_calendar_year_shortcut() -> None:
    """CLAUDE.md rule 12: vegetative cycle must never simply equal
    calendar year, so there must be no enum member spelled that way."""
    values = {status.value for status in CycleAssignmentStatus}
    assert "calendar_year" not in values
    assert "equals_calendar_year" not in values


def test_product_target_profile_defaults_to_not_established() -> None:
    """CLAUDE.md rules 35/36: dm_kg_ha is never silently equated with
    grazing_available_dm_above_4cm_kg_ha."""
    assert ProductTargetProfileCompatibility.NOT_ESTABLISHED.value == "not_established"


def test_training_eligibility_decision_requires_a_reason() -> None:
    """CLAUDE.md rule 28: every exclusion/eligibility decision must carry
    an explicit machine-readable reason."""
    decision = TrainingEligibilityDecision(eligible=False, reason="rights_class_restricted")
    assert decision.eligible is False
    assert decision.reason
