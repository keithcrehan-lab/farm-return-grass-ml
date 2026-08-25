"""Dataset-rights policy objects and enforcement.

Implements `scientific/DATASET_POLICY.md` and CLAUDE.md rule 27:
restricted/non-commercial or unresolved data must never enter a
commercial-oriented training/tuning/validation lineage without explicit
permission/legal clearance. Registration alone (appearing in
`configs/data_registry.yaml`) is always allowed regardless of rights
class — the guard below is only invoked when something is actually being
assembled for a `commercial_candidate` build.
"""

from __future__ import annotations

from enum import Enum

from pydantic import BaseModel


class RightsClass(str, Enum):
    COMMERCIAL_COMPATIBLE = "commercial_compatible_subject_to_legal_review"
    RESEARCH_RESTRICTED = "research_restricted_permission_required_for_this_commercially_oriented_project"
    UNKNOWN_PENDING_REVIEW = "unknown_pending_review"


class DatasetRights(BaseModel):
    """A dataset's rights object. Deliberately distinct from an
    associated *article's* rights (DATASET_POLICY.md: "the article and
    dataset are separate rights objects")."""

    dataset_licence: str
    rights_class: RightsClass
    legal_review_required_before_production: bool = True


class RightsPolicyError(Exception):
    """Raised when a dataset's rights class cannot legally enter the
    lineage it was asked to enter."""


#: The only rights classes allowed into a `commercial_candidate` lineage
#: without an explicit, separately-recorded permission/legal-clearance
#: override.
_ALLOWED_FOR_COMMERCIAL_CANDIDATE = frozenset({RightsClass.COMMERCIAL_COMPATIBLE})


def assert_commercial_candidate_allowed(
    rights_class: RightsClass | str,
    *,
    dataset_id: str,
    permission_override: bool = False,
) -> None:
    """Hard guard for any `commercial_candidate`-labelled
    training/tuning/validation lineage build.

    Raises `RightsPolicyError` unless the dataset's rights class is
    `commercial_compatible_subject_to_legal_review`, or the caller passes
    `permission_override=True` to record that explicit permission/legal
    clearance was separately obtained (CLAUDE.md rule 27). The override
    must never be set silently/automatically by pipeline code — it exists
    for a human decision to be threaded through, not bypassed.
    """
    try:
        resolved = RightsClass(rights_class)
    except ValueError as exc:
        raise RightsPolicyError(
            f"dataset {dataset_id!r} has an unrecognised rights_class {rights_class!r}"
        ) from exc

    if resolved in _ALLOWED_FOR_COMMERCIAL_CANDIDATE:
        return
    if permission_override:
        return
    raise RightsPolicyError(
        f"dataset {dataset_id!r} rights_class={resolved.value!r} is not permitted in a "
        "commercial_candidate lineage without explicit permission/legal clearance "
        "(pass permission_override=True only after that clearance is actually obtained)"
    )
