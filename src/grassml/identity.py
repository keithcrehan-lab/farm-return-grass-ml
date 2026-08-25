"""Deterministic source-record and measurement-event identity utilities.

CLAUDE.md rule 17: recommended source identity is
`dataset/version + actual filename + physical source line/record position
+ raw-row checksum`; duplicate raw rows must retain distinct source
locators.

CLAUDE.md rule 18: every canonical event receives a deterministic
`measurement_event_id` derived from immutable source identity — so the
same source row always produces the same id on every rerun, and two
different source rows (even if their mapped/canonical values happen to
match) never collide.
"""

from __future__ import annotations

import uuid

# Fixed project namespace, itself deterministically derived (uuid5) from a
# stable name rather than hand-picked, so anyone can reproduce it. This
# constant must NEVER change: doing so would silently change every
# historical measurement_event_id.
GRASSML_NAMESPACE: uuid.UUID = uuid.uuid5(uuid.NAMESPACE_URL, "https://farmreturn.example/grassml")


def source_record_locator(
    *,
    dataset_id: str,
    dataset_version: str,
    source_filename: str,
    record_position: int,
) -> str:
    """A human-readable, deterministic pointer to one physical source
    record. `record_position` must be the physical data-record position
    in the source file (e.g. 1-based row number after the header),
    independent of any dataframe index that could change between reads.
    """
    return f"{dataset_id}:v{dataset_version}:{source_filename}:record{record_position}"


def measurement_event_id(
    *,
    dataset_id: str,
    dataset_version: str,
    source_filename: str,
    record_position: int,
    source_row_checksum: str,
) -> str:
    """Deterministic UUID5 measurement_event_id.

    Includes both `record_position` and `source_row_checksum` so that:
    - reruns over the unchanged source file reproduce the identical id;
    - two byte-identical duplicate raw rows at different physical
      positions still receive distinct ids (position differs);
    - any change to row content changes the id (checksum differs), which
      would only happen if the frozen source file itself changed, and
      that is exactly the scenario the raw-checksum immutability check
      (CLAUDE.md rule 1) exists to catch.
    """
    name = "|".join(
        [
            dataset_id,
            dataset_version,
            source_filename,
            str(record_position),
            source_row_checksum,
        ]
    )
    return str(uuid.uuid5(GRASSML_NAMESPACE, name))
