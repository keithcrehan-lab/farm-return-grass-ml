from __future__ import annotations

import pytest

from grassml.adapters import DatasetAdapter, NotYetImplementedAdapter


def test_dataset_adapter_cannot_be_instantiated_directly() -> None:
    with pytest.raises(TypeError):
        DatasetAdapter()  # type: ignore[abstract]


def test_not_yet_implemented_adapter_audit_raw_raises() -> None:
    """Phase 0 must not ship a working Montado transformation
    (CLAUDE_PHASE_1_MASTER_PROMPT.md is explicit that Phase 1 is a
    separate, explicitly-authorised step)."""
    adapter = NotYetImplementedAdapter(dataset_id="montado_v6", dataset_version="6")
    with pytest.raises(NotImplementedError):
        adapter.audit_raw()


def test_not_yet_implemented_adapter_iter_canonical_events_raises() -> None:
    adapter = NotYetImplementedAdapter(dataset_id="montado_v6", dataset_version="6")
    with pytest.raises(NotImplementedError):
        next(adapter.iter_canonical_events())


def test_not_yet_implemented_adapter_iter_auxiliary_records_raises() -> None:
    adapter = NotYetImplementedAdapter(dataset_id="montado_v6", dataset_version="6")
    with pytest.raises(NotImplementedError):
        next(adapter.iter_auxiliary_records("weather"))


def test_not_yet_implemented_adapter_carries_dataset_identity() -> None:
    adapter = NotYetImplementedAdapter(dataset_id="montado_v6", dataset_version="6")
    assert adapter.dataset_id == "montado_v6"
    assert adapter.dataset_version == "6"
