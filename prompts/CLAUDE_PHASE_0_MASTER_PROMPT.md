# Claude Master Prompt — Phase 0

You are the lead scientific software engineer implementing Phase 0 of the Farm Return Grass ML programme.

Read, in this order:
1. CLAUDE.md
2. README_PHASE_0_1.md
3. scientific/SOURCE_VERIFICATION.md
4. scientific/TARGET_DEFINITION.md
5. scientific/QUALITY_RUBRIC.md
6. scientific/DATASET_POLICY.md
7. scientific/VALIDATION_PROTOCOL.md
8. scientific/PHASE_GATES.md
9. configs/data_registry.yaml
10. schemas/*.yaml
11. mappings/*.yaml

Your objective is to create the repository and validation framework only. Do not train a model.

Required implementation:
- Python 3.12 package using a `src/grassml` layout.
- Use `pandas` or `polars` consistently; prefer explicit schemas.
- Use `pyarrow` for Parquet.
- Use `pydantic` and/or `pandera` for runtime data validation.
- Use `pytest` for tests.
- Use `ruff` for lint/format checks.
- Use type hints throughout.
- Provide one command that runs all quality checks.
- Add `.gitignore` so raw data, derived data, models, caches and credentials are not committed.
- Create deterministic ID utilities based on source dataset/version/source row identity.
- Create checksum utilities.
- Create rights-policy validation that can reject restricted data from a future `commercial_candidate` lineage.
- Create schema loaders/validators for the YAML definitions.
- Create report metadata helper carrying git commit, dataset version, pipeline version and UTC timestamp.
- Create placeholder dataset-adapter interface, but implement no Montado transformation yet.
- Create tests for every policy that can be tested mechanically.
- Do not add Copernicus, ERA5, XGBoost, LightGBM, CatBoost, AutoGluon or FastAPI in Phase 0 unless needed only as a stub; they are not in scope.

At completion output:
- file tree;
- commands to install and test;
- test results;
- list of scientific policy files;
- any ambiguity found;
- Phase 0 PASS/FAIL against scientific/PHASE_GATES.md.

Do not proceed to Phase 1 automatically.
