"""Repository path discovery.

Every path helper here is read-only navigation. Nothing in this module
opens, copies or mutates `data/raw` or `incoming/` — see
`CLAUDE.md` rule 1 and `tests/test_raw_data_immutability.py`.
"""

from __future__ import annotations

from pathlib import Path


def repo_root() -> Path:
    """Locate the repository root by walking up from this file until a
    directory containing `pyproject.toml` is found."""
    here = Path(__file__).resolve()
    for parent in here.parents:
        if (parent / "pyproject.toml").exists():
            return parent
    raise RuntimeError("could not locate repository root (pyproject.toml not found)")


def scientific_dir() -> Path:
    return repo_root() / "scientific"


def configs_dir() -> Path:
    return repo_root() / "configs"


def schemas_dir() -> Path:
    return repo_root() / "schemas"


def mappings_dir() -> Path:
    return repo_root() / "mappings"


def incoming_dir() -> Path:
    return repo_root() / "incoming"


def raw_data_dir() -> Path:
    """Where a future Phase 1 would place frozen, checksummed copies of
    source packages. Gitignored. Phase 0 never creates or writes here."""
    return repo_root() / "data" / "raw"


def processed_data_dir() -> Path:
    return repo_root() / "data" / "processed"


def reports_dir() -> Path:
    return repo_root() / "reports"
