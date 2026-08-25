"""Provenance / run-manifest structures.

CLAUDE.md rule 30: build timestamp and git commit belong in dataset/run
lineage metadata, not in the biological identity of each row.
PHASE_GATES.md automatic FAIL: "volatile timestamp included in the stable
biological identity/content hash".

`RunManifest` carries exactly the volatile fields; `canonical_content_hash`
computes a stable hash that structurally cannot include them.
"""

from __future__ import annotations

import hashlib
import json
from collections.abc import Mapping
from dataclasses import dataclass, field
from datetime import UTC, datetime
from typing import Any

#: Field names that must never influence the stable canonical content hash.
#: Kept as an explicit deny-list (rather than an allow-list) so that a new
#: canonical biological field is hashed by default, while a new *volatile*
#: field must be deliberately added here to be excluded — the safer
#: failure mode is "too much included", which is loud, not silent.
VOLATILE_FIELD_NAMES: frozenset[str] = frozenset(
    {
        "build_timestamp_utc",
        "git_commit",
        "pipeline_version",
        "run_id",
        "ingested_at",
        "ingestion_timestamp",
    }
)


@dataclass(frozen=True)
class RunManifest:
    """Volatile run/lineage metadata for one pipeline execution. Never
    merge this into a canonical measurement-event record."""

    git_commit: str
    pipeline_version: str
    dataset_id: str
    dataset_version: str
    build_timestamp_utc: str
    environment: Mapping[str, str] = field(default_factory=dict)

    def to_dict(self) -> dict[str, Any]:
        return {
            "git_commit": self.git_commit,
            "pipeline_version": self.pipeline_version,
            "dataset_id": self.dataset_id,
            "dataset_version": self.dataset_version,
            "build_timestamp_utc": self.build_timestamp_utc,
            "environment": dict(self.environment),
        }


def utc_now_iso() -> str:
    return datetime.now(UTC).isoformat()


def canonical_content_hash(record: Mapping[str, Any]) -> str:
    """Stable SHA-256 hash of a canonical record's content, with every
    `VOLATILE_FIELD_NAMES` key stripped first. Two pipeline runs over
    byte-identical frozen source content must produce an identical hash
    even if their run timestamps/commits differ — this is what
    README_PHASE_0_1.md's "same semantic content hashes" reproducibility
    criterion depends on.
    """
    stable = {k: v for k, v in record.items() if k not in VOLATILE_FIELD_NAMES}
    encoded = json.dumps(stable, sort_keys=True, default=str, ensure_ascii=True)
    return hashlib.sha256(encoded.encode("utf-8")).hexdigest()
