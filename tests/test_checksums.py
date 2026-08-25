from __future__ import annotations

from pathlib import Path

from grassml.checksums import file_size_bytes, row_checksum, sha256_bytes, sha256_file


def test_sha256_bytes_matches_known_vector() -> None:
    # SHA-256("") is a well-known constant.
    assert sha256_bytes(b"") == "e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855"


def test_sha256_file_is_deterministic_and_matches_bytes(tmp_path: Path) -> None:
    p = tmp_path / "sample.csv"
    p.write_bytes(b"Date,Lat,Long\n2019-01-09,38.1,-8.2\n")
    first = sha256_file(p)
    second = sha256_file(p)
    assert first == second
    assert first == sha256_bytes(p.read_bytes())


def test_sha256_file_changes_if_content_changes(tmp_path: Path) -> None:
    p = tmp_path / "sample.csv"
    p.write_bytes(b"a")
    checksum_a = sha256_file(p)
    p.write_bytes(b"b")
    checksum_b = sha256_file(p)
    assert checksum_a != checksum_b


def test_file_size_bytes(tmp_path: Path) -> None:
    p = tmp_path / "sample.bin"
    p.write_bytes(b"0123456789")
    assert file_size_bytes(p) == 10


def test_row_checksum_is_order_sensitive() -> None:
    a = row_checksum(["2019-01-09", 38.1, -8.2])
    b = row_checksum([-8.2, 38.1, "2019-01-09"])
    assert a != b


def test_row_checksum_distinguishes_none_from_string_none() -> None:
    with_none = row_checksum([None, "x"])
    with_literal = row_checksum(["None", "x"])
    assert with_none != with_literal


def test_row_checksum_is_deterministic() -> None:
    values = ["2019-01-09", "AZI1", 38.1, -8.2, 1234.5]
    assert row_checksum(values) == row_checksum(list(values))


def test_row_checksum_differs_for_different_rows() -> None:
    row1 = ["2019-01-09", "AZI1", 38.1, -8.2, 1234.5]
    row2 = ["2019-01-09", "AZI2", 38.1, -8.2, 1234.5]
    assert row_checksum(row1) != row_checksum(row2)
