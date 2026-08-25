"""Abstract dataset-adapter interface.

Every future source-dataset adapter (Montado, North Wyke, Brazil-312,
...) implements this so the rest of the pipeline (schema validation,
identity, rights enforcement, reporting) never depends on a specific
source format.

CLAUDE.md rule 3: one source biological measurement event -> one
canonical event row.
CLAUDE.md rule 21/22: satellite/weather adapters emit `source_auxiliary`
records, never `canonical_remote_sensing`/`canonical_weather`.
"""

from __future__ import annotations

from abc import ABC, abstractmethod
from collections.abc import Iterator, Mapping
from typing import Any


class DatasetAdapter(ABC):
    """Interface every future source-dataset adapter must implement."""

    dataset_id: str
    dataset_version: str

    @abstractmethod
    def audit_raw(self) -> Mapping[str, Any]:
        """Return a structural audit of the raw source files: row/column
        counts, exact headers, missingness, duplicate rows, encoding —
        without transforming or dropping any value."""
        raise NotImplementedError

    @abstractmethod
    def iter_canonical_events(self) -> Iterator[Mapping[str, Any]]:
        """Yield one canonical `measurement_event` record per source
        biological measurement event, including rows with
        missing/flagged values (CLAUDE.md rule 3, rule 7)."""
        raise NotImplementedError

    @abstractmethod
    def iter_auxiliary_records(self, feature_family: str) -> Iterator[Mapping[str, Any]]:
        """Yield `source_auxiliary_feature_record`s for one feature
        family (e.g. `"weather"`, `"sentinel2"`, `"sentinel3"`,
        `"landsat8"`, `"modis"`). Never `canonical_*`."""
        raise NotImplementedError


class NotYetImplementedAdapter(DatasetAdapter):
    """Placeholder proving the interface is wired correctly end-to-end.

    Every method deliberately raises `NotImplementedError` — Phase 0 must
    not ship a working Montado (or any other) transformation. See
    `tests/test_adapter_interface.py`.
    """

    def __init__(self, dataset_id: str, dataset_version: str) -> None:
        self.dataset_id = dataset_id
        self.dataset_version = dataset_version

    def audit_raw(self) -> Mapping[str, Any]:
        raise NotImplementedError(
            "Phase 1 ingestion is not yet authorised: no adapter implementation exists"
        )

    def iter_canonical_events(self) -> Iterator[Mapping[str, Any]]:
        raise NotImplementedError(
            "Phase 1 ingestion is not yet authorised: no adapter implementation exists"
        )
        yield {}  # pragma: no cover - unreachable; keeps this a generator function

    def iter_auxiliary_records(self, feature_family: str) -> Iterator[Mapping[str, Any]]:
        raise NotImplementedError(
            "Phase 1 ingestion is not yet authorised: no adapter implementation exists"
        )
        yield {}  # pragma: no cover - unreachable; keeps this a generator function
