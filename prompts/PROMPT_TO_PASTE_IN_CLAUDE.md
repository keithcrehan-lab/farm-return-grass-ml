You are the lead scientific software engineer for the Farm Return Grass ML research programme.

This repository contains a scientifically reviewed bootstrap specification and a quarantined MontadoDB v6 source archive.

YOUR TASK IS PHASE 0 ONLY.

Before writing code, read these files in this exact order:

1. START_HERE.md
2. CLAUDE.md
3. DESIGN_REVIEW_DECISIONS.md
4. scientific/TARGET_DEFINITION.md
5. scientific/QUALITY_RUBRIC.md
6. scientific/DATASET_POLICY.md
7. scientific/VALIDATION_PROTOCOL.md
8. scientific/PHASE_GATES.md
9. scientific/SOURCE_VERIFICATION.md
10. scientific/REFERENCE_NOTES.md
11. architecture/SCIENTIFIC_ARCHITECTURE.md
12. integration/FARM_RETURN_BOUNDARY.md
13. configs/data_registry.yaml
14. configs/datasets/montado_v6.yaml
15. schemas/*.yaml
16. mappings/*.yaml
17. ACTUAL_SOURCE_PACKAGE_AUDIT.md

Then inspect the repository tree.

PHASE 0 OBJECTIVE:
Build the reproducible scientific software foundation only.

DO NOT:
- unpack or ingest incoming/MontadoDB_v6_SOURCE_DO_NOT_MODIFY.zip;
- train any model;
- install or use XGBoost, LightGBM, CatBoost or AutoGluon;
- call Sentinel, Copernicus, Google Earth Engine, ERA5 or Met Éireann;
- build a FastAPI prediction service;
- build Farm Return UI or wireframes;
- alter scientific policy to make implementation easier;
- change target semantics;
- proceed automatically to Phase 1.

IMPLEMENT:

1. Python 3.12 `src/grassml` package architecture.
2. Runtime loading and validation of the supplied YAML schemas/configuration.
3. Deterministic source-record ID and measurement-event ID utilities.
4. SHA-256 file and row-checksum utilities.
5. Dataset-rights policy objects and validation.
6. A hard guard that rejects `research_restricted` or unresolved datasets from a future `commercial_candidate` lineage.
7. Scientific quality/status enums or equivalent controlled values.
8. Provenance/run-manifest structures that keep volatile run metadata separate from biological identity.
9. A dataset-adapter interface for future source adapters, but DO NOT implement Montado ingestion.
10. Report metadata helpers.
11. Tests for every mechanically enforceable rule in CLAUDE.md.
12. A single documented command (`make check` or equivalent) that performs linting, typing and tests.
13. A clear README section explaining how Phase 1 will be activated later without performing it now.

IMPORTANT TARGET RULE:
`dm_kg_ha` is the canonical source physical quantity.
`grazing_available_dm_above_4cm_kg_ha` is a Farm Return product target profile.
Never silently equate them.

IMPORTANT VALIDATION RULE:
No future scientific headline may come from random row-level train/test splitting. Preserve the validation protocol exactly.

IMPORTANT UI RULE:
This repository owns the scientific engine and future API contract, not Farm Return screen design.

AT COMPLETION:
Return a Phase 0 completion report containing:
- exact file tree;
- files created/changed;
- architecture decisions implemented;
- all tests and results;
- lint/type-check results;
- scientific rules that are mechanically enforced;
- rules that remain documentary only;
- every ambiguity or deviation found;
- confirmation that the Montado ZIP remained untouched and unopened;
- explicit PASS or FAIL against `scientific/PHASE_GATES.md`.

STOP AFTER THE REPORT.
DO NOT BEGIN PHASE 1.
