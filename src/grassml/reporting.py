"""Report metadata helper.

Produces a `RunManifest` (git commit, dataset id/version, pipeline
version, UTC build timestamp) suitable for embedding in a
`reports/**/lineage.json`, kept structurally separate from any canonical
biological row — see `grassml.provenance`.
"""

from __future__ import annotations

import subprocess
from pathlib import Path

from .paths import repo_root
from .provenance import RunManifest, utc_now_iso

#: Bump alongside `pyproject.toml`'s `[project].version`. Deliberately a
#: separate constant (not read back out of pyproject.toml at runtime) so
#: report metadata never silently depends on packaging/import side effects.
PIPELINE_VERSION = "0.0.1"


def get_git_commit(repo_path: Path | None = None) -> str:
    """Return the current commit SHA, or `"unknown"` if git is unavailable
    (e.g. a source distribution with no `.git` directory). Never raises."""
    try:
        result = subprocess.run(
            ["git", "rev-parse", "HEAD"],
            cwd=repo_path or repo_root(),
            capture_output=True,
            text=True,
            check=True,
            timeout=5,
        )
        return result.stdout.strip() or "unknown"
    except (OSError, subprocess.SubprocessError):
        return "unknown"


def build_report_metadata(
    *,
    dataset_id: str,
    dataset_version: str,
    repo_path: Path | None = None,
) -> RunManifest:
    """Build a fresh `RunManifest` for the current process/commit/time."""
    return RunManifest(
        git_commit=get_git_commit(repo_path),
        pipeline_version=PIPELINE_VERSION,
        dataset_id=dataset_id,
        dataset_version=dataset_version,
        build_timestamp_utc=utc_now_iso(),
    )
