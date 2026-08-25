from __future__ import annotations

import uuid

from grassml.checksums import row_checksum
from grassml.identity import measurement_event_id, source_record_locator


def test_source_record_locator_is_human_readable_and_deterministic() -> None:
    locator = source_record_locator(
        dataset_id="montado_v6",
        dataset_version="6",
        source_filename="Experimental_data.csv",
        record_position=1,
    )
    assert locator == "montado_v6:v6:Experimental_data.csv:record1"
    assert locator == source_record_locator(
        dataset_id="montado_v6",
        dataset_version="6",
        source_filename="Experimental_data.csv",
        record_position=1,
    )


def test_measurement_event_id_is_a_valid_uuid5_and_deterministic() -> None:
    checksum = row_checksum(["2019-01-09", "AZI1", 38.1, -8.2, 1234.5])
    id_a = measurement_event_id(
        dataset_id="montado_v6",
        dataset_version="6",
        source_filename="Experimental_data.csv",
        record_position=1,
        source_row_checksum=checksum,
    )
    id_b = measurement_event_id(
        dataset_id="montado_v6",
        dataset_version="6",
        source_filename="Experimental_data.csv",
        record_position=1,
        source_row_checksum=checksum,
    )
    assert id_a == id_b
    parsed = uuid.UUID(id_a)
    assert parsed.version == 5


def test_measurement_event_id_distinguishes_duplicate_raw_rows_by_position() -> None:
    """CLAUDE.md rule 17: duplicate raw rows must retain distinct source
    locators. Two byte-identical rows at different physical positions in
    the source file must therefore receive different measurement_event_ids.
    """
    checksum = row_checksum(["2020-03-01", "MUR1", 38.0, -8.0, 900.0])
    id_row_5 = measurement_event_id(
        dataset_id="montado_v6",
        dataset_version="6",
        source_filename="Experimental_data.csv",
        record_position=5,
        source_row_checksum=checksum,
    )
    id_row_312 = measurement_event_id(
        dataset_id="montado_v6",
        dataset_version="6",
        source_filename="Experimental_data.csv",
        record_position=312,
        source_row_checksum=checksum,
    )
    assert id_row_5 != id_row_312


def test_measurement_event_id_changes_if_source_row_content_changes() -> None:
    id_original = measurement_event_id(
        dataset_id="montado_v6",
        dataset_version="6",
        source_filename="Experimental_data.csv",
        record_position=1,
        source_row_checksum=row_checksum(["a"]),
    )
    id_mutated = measurement_event_id(
        dataset_id="montado_v6",
        dataset_version="6",
        source_filename="Experimental_data.csv",
        record_position=1,
        source_row_checksum=row_checksum(["b"]),
    )
    assert id_original != id_mutated


def test_measurement_event_id_differs_across_dataset_version() -> None:
    checksum = row_checksum(["x"])
    id_v5 = measurement_event_id(
        dataset_id="montado_v6",
        dataset_version="5",
        source_filename="Experimental_data.csv",
        record_position=1,
        source_row_checksum=checksum,
    )
    id_v6 = measurement_event_id(
        dataset_id="montado_v6",
        dataset_version="6",
        source_filename="Experimental_data.csv",
        record_position=1,
        source_row_checksum=checksum,
    )
    assert id_v5 != id_v6
