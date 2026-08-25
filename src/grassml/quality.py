"""Controlled scientific quality/status vocabularies.

Sourced from `scientific/QUALITY_RUBRIC.md`, `scientific/TARGET_DEFINITION.md`
and the `measurement_event.schema.yaml` field notes. These are enums, not
behaviour: no grade here determines training eligibility by itself
(QUALITY_RUBRIC.md: "training eligibility is a separate, model-specific
decision recorded with an explicit reason" — see
`grassml.quality.TrainingEligibilityDecision`).
"""

from __future__ import annotations

from enum import Enum

from pydantic import BaseModel


class BiologicalQualityGrade(str, Enum):
    """`scientific/QUALITY_RUBRIC.md` — biological measurement quality."""

    A_DIRECT_PHYSICAL = "A"
    B_CALIBRATED_FIELD_PROXY = "B"
    C_INDIRECT_AGGREGATE = "C"
    U_UNRESOLVED = "U"


class SpatialQualityGrade(str, Enum):
    """`scientific/QUALITY_RUBRIC.md` — spatial match quality for remote
    sensing. New datasets must start at `U`; MontadoDB begins Phase 1 at
    `U` and may only be promoted with documented evidence."""

    A_WELL_MATCHED = "A"
    B_MODERATE_MISMATCH = "B"
    C_STRONG_MISMATCH = "C"
    U_UNRESOLVED = "U"


class EventStatus(str, Enum):
    """`scientific/QUALITY_RUBRIC.md` — event status."""

    VALID_SOURCE_EVENT = "valid_source_event"
    VALID_WITH_FLAGS = "valid_with_flags"
    REQUIRES_SCIENTIFIC_REVIEW = "requires_scientific_review"
    UNREADABLE_SOURCE_RECORD = "unreadable_source_record"


class CycleAssignmentStatus(str, Enum):
    """A vegetative cycle label may never simply equal calendar year
    (CLAUDE.md rule 12; README_PHASE_0_1.md December-2020 caveat)."""

    ASSIGNED_BY_DOCUMENTED_RULE = "assigned_by_documented_rule"
    NOT_ASSIGNED = "not_assigned"
    REQUIRES_REVIEW = "requires_review"


class ReferencePlaneStatus(str, Enum):
    """`scientific/TARGET_DEFINITION.md` reference-plane provenance."""

    ESTABLISHED_FROM_PRIMARY_SOURCE = "established_from_primary_source"
    NOT_ESTABLISHED_IN_VERIFIED_SOURCE = "not_established_in_verified_source"


class BiomassComponentScope(str, Enum):
    LIVE_ONLY = "live_only"
    LIVE_PLUS_DEAD = "live_plus_dead"
    GREEN_COMPONENT = "green_component"
    TOTAL_ABOVE_REFERENCE_PLANE = "total_above_reference_plane"
    UNKNOWN = "unknown"


class ManagementContext(str, Enum):
    PRE_GRAZING = "pre_grazing"
    POST_GRAZING = "post_grazing"
    PRE_CUT_SILAGE = "pre_cut_silage"
    POST_CUT = "post_cut"
    UNGRAZED_RESEARCH_PLOT = "ungrazed_research_plot"
    UNKNOWN = "unknown"


class ProductTargetProfileCompatibility(str, Enum):
    """A raw physical target is never silently treated as a Farm Return
    product target profile (CLAUDE.md rules 35/36)."""

    NOT_ESTABLISHED = "not_established"
    COMPATIBLE = "compatible"
    NOT_COMPATIBLE = "not_compatible"


class TrainingEligibilityDecision(BaseModel):
    """Every exclusion or training-eligibility decision must carry an
    explicit machine-readable reason (CLAUDE.md rule 28)."""

    eligible: bool
    reason: str
