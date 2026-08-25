# Farm Return Grass ML — Phase 0 & Phase 1 Build Brief (Verified v3 — actual source package audited)

## Mission

Build the scientific and data-engineering foundation for a future Irish grass-mass prediction system. Phase 0 establishes the scientific constitution, provenance rules, schemas, repository structure, reproducibility controls and quality gates. Phase 1 ingests and audits MontadoDB v6 only. No model-training result is allowed to be treated as a scientific result in Phase 0 or Phase 1.

The eventual Farm Return production target is a design target: **available herbage dry matter above a 4 cm grazing residual, kg DM/ha**. Teagasc explicitly uses a 4 cm residual when estimating grass covers. MontadoDB's dry-matter target must not be relabelled as this Irish target; preserve its source definition and mark target equivalence as `not_equivalent_confirmed`.

## Scientific principle

One row in the canonical biological table represents one source biological measurement event. Satellite images, weather observations, laboratory transformations and repeated pixels are evidence attached to that event; they are not new biological observations.

## Phase 0 deliverables

1. Repository skeleton and environment.
2. `CLAUDE.md` scientific non-negotiables.
3. Machine-readable dataset registry.
4. Canonical measurement-event schema.
5. Source-feature schema.
6. Dataset policy and licence controls.
7. Validation protocol.
8. Source-verification record.
9. Quality rubric.
10. Phase gates.
11. MontadoDB mapping configuration.
12. Tests proving mechanically enforceable rules.

## Phase 1 deliverables

1. Acquire MontadoDB v6 exactly from the publisher repository.
2. Record the filenames actually present, source package metadata, byte sizes and SHA-256 checksums.
3. Freeze the acquired source files against mutation by checksum policy.
4. Parse `Experimental_data.csv` into canonical measurement events without dropping rows for missing/flagged values.
5. Preserve source-supplied weather and satellite data in auxiliary tables.
6. Verify all joins between experimental, weather and satellite files.
7. Produce a comprehensive QA report.
8. Produce dataset cards and column-level lineage.
9. Produce no scientific model headline.

## MontadoDB v6 verified source facts

- DOI: `10.17632/f9n9s3p99t.6`
- Version: 6
- Mendeley publication date: 11 June 2025
- Repository: Mendeley Data
- Dataset licence shown by Mendeley: CC BY 4.0
- Associated Data in Brief article licence: CC BY-NC 4.0 (separate rights object)
- Publisher-reported samples: 705; actual uploaded v6 CSVs contain 704 data records each (705 text lines including header)
- Paddocks/locations: 8
- Measurement years represented: 2019, 2020 and 2021
- Expected pasture codes from the published study: AZI, CUB, GRO, MIT, MUR, PAD, QF, TAP
- Sampling: composite pasture samples comprising five subsamples collected with a 0.5 m × 0.5 m metal quadrat and electric shears from tree-free areas.
- Nominal area of one quadrat: 0.25 m²; nominal sum of five quadrat areas: 1.25 m². Do not assume those five subsamples form one contiguous 1.25 m² footprint.
- Laboratory drying: 72 hours at 65 °C.
- Target fields include dry matter `Kg MS/ha` and fresh/green weight `Kg MV/ha`.
- Source weather fields include Tmax, Tmin, solar radiation, rainfall, wind speed, evapotranspiration, atmospheric pressure and relative humidity.
- The released `Weather_data.csv` is reported by the paper to use Open-Meteo data.
- Source Sentinel-2 data include surface-reflectance and TOA image acquisition dates and bands.

## MontadoDB source package naming

Publisher sources are inconsistent about three filenames. Mendeley prose uses hyphens; the Data in Brief prose uses underscores. Phase 1 must accept the documented aliases, inspect the actual downloaded v6 package, and record the exact filename used.

Logical resources and documented aliases:

- `Experimental_data.csv`
- `Weather_data.csv`
- Sentinel-2 logical file: `Sentinel-2.csv` OR `Sentinel_2.csv`
- Sentinel-3 logical file: `Sentinel-3.csv` OR `Sentinel_3.csv`
- Landsat-8 logical file: `Landsat-8.csv` OR `Landsat_8.csv`
- `Modis.csv`
- `Complete_data.csv`
- `satellites_info.json` (actual uploaded filename; publisher prose uses `Satellite_info.json`)

Scripts:
- `multispectral_api.py`
- `weather_api.py`
- `build_dataset.ipynb`

Do not use `Complete_data.csv` as authoritative biological truth. `Experimental_data.csv` is authoritative for source biological/laboratory values. Component files must be validated independently before convenience merges are trusted.

## Critical caveats

1. The related 2024 pasture paper reports 656 georeferenced observations. MontadoDB v6 reports 705. The earlier paper also describes eight sampling points per field event, whereas the 2025 data article describes ten to twelve composite samples per location. Audit these differences; do not invent an explanation.
2. The Mendeley data are CC BY 4.0, while the associated Data in Brief article is CC BY-NC 4.0. Keep dataset and article rights separate.
3. The source satellite search can expand to 14, 30 or 60-day windows and progressively relax cloud thresholds. These source-extracted values are useful auxiliary evidence, not the future canonical Farm Return satellite pipeline.
4. The published search description does not establish in this brief that every selected image is pre-measurement. Compute signed date offsets and flag any future image rather than assuming directionality.
5. Even a 10 m Sentinel-2 pixel covers 100 m², much larger than the five small quadrat subsamples; several Sentinel-2 bands have coarser native resolution. Carry spatial-support mismatch explicitly.
6. Do not derive `vegetative_cycle` simply from calendar year. December 2020 belongs to the 2020/2021 winter–spring cycle in the companion study. Preserve `measurement_year`; assign a source cycle only by a documented, tested rule.
7. Preserve raw weather unit labels. In particular, do not convert `RAD_SOL` until the downloaded CSV and source script establish the value semantics/unit consistently.

## Completion criterion

Phase 1 is complete only when a fresh checkout **plus the exact source package identified by DOI/version/checksum** can recreate the same canonical biological table and the same semantic content hashes, reproduce all QA counts, verify source-to-canonical lineage and pass all tests without model training.

## How Phase 1 is activated later (not performed now)

Phase 0 deliberately stops short of touching `incoming/MontadoDB_v6_SOURCE_DO_NOT_MODIFY.zip`. To activate Phase 1 in a future session:

1. Confirm the ZIP is present under `incoming/` and its SHA-256 matches `SOURCE_README.md` / `actual_source_checksums.json`.
2. Obtain explicit authorisation to unpack it (per `SOURCE_README.md`).
3. Copy — never move — the verified contents into `data/raw/commercial_compatible/montado_v6/` (git-ignored; see `.gitignore`).
4. Run the (not-yet-implemented) Montado adapter built against the `src/grassml/adapters` interface, driven by `configs/datasets/montado_v6.yaml` and `mappings/montado_*.yaml`.
5. Execute `CLAUDE_PHASE_1_MASTER_PROMPT.md` in full, generating every report listed in `EXPECTED_OUTPUTS.csv` under `reports/montado_v6/`.
6. Phase 1 exits only against `scientific/PHASE_GATES.md`; a green Phase 0 `make check` is a precondition, not a substitute.

No file in this repository performs steps 1–5 automatically. This is intentional: Phase 1 ingestion requires an explicit human/agent decision, never an implicit one triggered by Phase 0 tooling.
