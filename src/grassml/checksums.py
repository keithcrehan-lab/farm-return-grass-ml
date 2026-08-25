"""SHA-256 file and row-checksum utilities.

CLAUDE.md rule 16/17: every source row receives a deterministic source
locator and checksum; a dataframe index alone is not sufficient identity,
and duplicate raw rows must still resolve to distinct locators (achieved
by combining this row checksum with the row's physical position — see
`grassml.identity`).
"""

from __future__ import annotations

import hashlib
from collections.abc import Iterable
from pathlib import Path
from typing import Any

_DEFAULT_CHUNK_SIZE = 1 << 20  # 1 MiB
_ROW_JOIN_CHAR = "\x1f"  # ASCII unit separator: won't collide with real CSV text
_NULL_SENTINEL = "\x00<grassml-null>"


def sha256_bytes(data: bytes) -> str:
    return hashlib.sha256(data).hexdigest()


def sha256_file(path: Path, *, chunk_size: int = _DEFAULT_CHUNK_SIZE) -> str:
    """Stream a file through SHA-256 without loading it entirely into memory."""
    digest = hashlib.sha256()
    with Path(path).open("rb") as fh:
        for chunk in iter(lambda: fh.read(chunk_size), b""):
            digest.update(chunk)
    return digest.hexdigest()


def file_size_bytes(path: Path) -> int:
    return Path(path).stat().st_size


def row_checksum(values: Iterable[Any]) -> str:
    """Deterministic checksum over an ORDERED sequence of raw row values.

    Callers must pass values in the raw source column order (not any
    post-mapping/canonical order), so the checksum can be independently
    recomputed from the original file alone. `None`/missing cells are
    normalised to a fixed sentinel so a genuinely-empty cell never
    collides with the literal string "None" or an empty string typed by
    a source author.
    """
    normalised = _ROW_JOIN_CHAR.join(
        _NULL_SENTINEL if value is None else str(value) for value in values
    )
    return sha256_bytes(normalised.encode("utf-8"))
