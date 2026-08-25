# Quarantined Source Archive

File:
`MontadoDB_v6_SOURCE_DO_NOT_MODIFY.zip`

SHA-256:
`f445c3abb31f3375853be5cadcc73768b63aa5fec1082dbb3d73bcfbbfa8d69f`

This is the untouched user-downloaded MontadoDB v6 source archive.

Phase 0 must not unpack, edit or ingest it.

Phase 1 may copy/unpack it into the raw-data area only after explicit authorisation and must verify this checksum first.

The `incoming/` directory is gitignored deliberately.

## Phase 0 status note

At the time this bootstrap was assembled into this repository, the actual ZIP file was **not present** in this environment/working tree. This file documents its expected identity (checksum) so that whenever the ZIP is added, its integrity can be verified before any Phase 1 unpacking. Phase 0 tooling in `src/grassml` never opens this directory's contents; see `tests/test_raw_data_immutability.py`.
