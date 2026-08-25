# Claude Master Prompt — Phase 1 (Verified v3 — actual source package audited)

You are implementing Phase 1 only: MontadoDB v6 acquisition, canonicalisation and scientific audit.

Do not train a grass-mass model.

Before coding, read all Phase 0 scientific policies, `scientific/SOURCE_VERIFICATION.md`, `scientific/QUALITY_RUBRIC.md`, and the Montado mappings. If any implementation conflicts with `CLAUDE.md`, the scientific policy wins.

## Source package

Use MontadoDB v6, DOI `10.17632/f9n9s3p99t.6`.

Expected logical resources:
- Experimental_data.csv
- Weather_data.csv
- Sentinel-2 logical file: documented aliases `Sentinel-2.csv` / `Sentinel_2.csv`
- Sentinel-3 logical file: documented aliases `Sentinel-3.csv` / `Sentinel_3.csv`
- Landsat-8 logical file: documented aliases `Landsat-8.csv` / `Landsat_8.csv`
- Modis.csv
- Complete_data.csv
- Satellite_info.json
- multispectral_api.py
- weather_api.py
- build_dataset.ipynb

Publisher documents disagree on hyphen versus underscore spellings for three satellite files. Resolve against the actual downloaded v6 package, record the exact names in `raw_manifest.json`, and accept only the documented aliases. Stop for any other unexplained missing/renamed resource.

## Required tasks

1. Freeze raw files.
   - Place the exact source package under `data/raw/commercial_compatible/montado_v6/`.
   - Never mutate it.
   - Generate SHA-256 and byte size for every source file.
   - Generate `raw_manifest.json` containing DOI, version, exact filename and aliases resolved.

2. Audit source structure.
   - File presence and exact names.
   - Row counts and column counts.
   - Exact raw column names.
   - Dtypes after read and raw text/header preservation.
   - missingness.
   - duplicate raw rows.
   - duplicate candidate biological keys.
   - encoding/delimiter.
   - unexpected columns.
   - Confirm or refute the paper's statement that each tabular component contains 705 rows.

3. Ingest Experimental_data.csv.
   - It is authoritative for source biological/laboratory values.
   - Create deterministic source identity using actual filename + physical data-record locator + raw-row checksum.
   - Map according to `mappings/montado_experimental_mapping.yaml`.
   - Preserve all source biological event rows, including rows with missing/flagged values.
   - Write `data/processed/measurement_events/montado_v6.parquet`.
   - Published expectation is 705 rows; mismatch triggers investigation, not silent filtering.
   - Never use Box-Cox values as canonical physical targets.
   - Populate drying temperature = 65 °C and drying duration = 72 h from the verified 2025 data article.
   - Leave cut height null unless a primary source in the acquired package establishes it.

4. Validate dates and cycles.
   - Parse Date.
   - Recalculate DOY and compare with source DOY.
   - Report every mismatch.
   - Derive `measurement_year` from Date.
   - Do NOT set vegetative cycle equal to calendar year.
   - If assigning a source cycle label, implement a documented rule consistent with the companion study and explicitly handle December 2020; anything outside the rule remains null/needs review.

5. Validate source pasture code and coordinates.
   - Source paper defines `Sample` as identification of the pasture. Verify observed unique values and whether they match AZI/CUB/GRO/MIT/MUR/PAD/QF/TAP.
   - Hard coordinate bounds.
   - Soft Iberian-region bounds.
   - repeated coordinates.
   - unique coordinates by source pasture/date.
   - identical Date/Lat/Long combinations.
   - coordinate precision.
   - do not infer polygons.

6. Audit biological variables.
   - Missing/non-finite values.
   - negatives.
   - soft percent-range flags.
   - quantiles and robust IQR/MAD flags for reporting only.
   - do not delete flagged rows.
   - calculate/report `dm_kg_ha > fresh_matter_kg_ha` violations.
   - calculate an explicitly exploratory moisture-consistency residual using DM/fresh weight versus PMC where all values exist; do not use it as a hard exclusion rule.

7. Reconcile source-protocol discrepancy.
   - Companion 2024 study: 656 samples total, eight points per field event.
   - MontadoDB v6: 705 rows; 2025 methods text says ten to twelve composite samples per location.
   - Compare observed rows by pasture/date/year against the 2024 published event counts.
   - Identify which rows appear additional/different if possible.
   - If unresolved, document exactly what is known and unknown. Do not guess.

8. Audit Weather_data.csv.
   - Paper reports all released values came from Open-Meteo.
   - Prove correspondence to biological events using strongest common source keys; do not trust row order by itself.
   - Preserve exact raw headers and values.
   - Treat all weather as source auxiliary, non-canonical.
   - Inspect `weather_api.py` / notebook to identify exact source variable semantics and transformations.
   - In particular, verify `RAD_SOL` unit/value semantics before any conversion; preserve source label if unresolved.

9. Audit Sentinel-2.
   - Resolve actual filename alias.
   - Prove correspondence to measurement events.
   - Match bands by stable prefix while preserving complete original header (wavelength annotations may be part of the raw header).
   - Parse SR and TOA acquisition dates.
   - Compute signed and absolute date offsets.
   - Flag post-measurement imagery.
   - Count offsets by bins: 0–2, 3–5, 6–10, 11–14, 15–30, 31–60, >60 days.
   - Inspect source code to determine temporal-window directionality if possible.
   - Preserve all source bands.
   - Do not calculate a headline biomass model.
   - label as `source_auxiliary`.

10. Audit Sentinel-3, Landsat-8 and MODIS at the same lineage level.
   - Resolve documented filename aliases.
   - File/join/date/availability/missingness audit required.
   - Full feature engineering not required.
   - Note documented source limitation: no usable Landsat-8 Tier-2 collections; Sentinel-3 Oa01 and Oa10 removed due invalid pixels.

11. Compare Complete_data.csv.
   - Non-authoritative.
   - Verify whether values/columns can be reproduced from component data.
   - Report differences by row/column.
   - Never overwrite component values from it.

12. Generate reports:
   - `reports/montado_v6/dataset_card.md`
   - `reports/montado_v6/source_file_audit.csv`
   - `reports/montado_v6/column_dictionary.csv`
   - `reports/montado_v6/missingness.csv`
   - `reports/montado_v6/duplicate_audit.csv`
   - `reports/montado_v6/date_doy_cycle_audit.csv`
   - `reports/montado_v6/coordinate_audit.md`
   - `reports/montado_v6/target_quality.md`
   - `reports/montado_v6/source_protocol_reconciliation.md`
   - `reports/montado_v6/join_audit.md`
   - `reports/montado_v6/satellite_temporal_offset.csv`
   - `reports/montado_v6/complete_data_reconciliation.csv`
   - `reports/montado_v6/lineage.json`
   - `reports/montado_v6/phase_1_gate.md`

13. Build/run metadata.
   - Store build timestamp, git commit, pipeline version and environment metadata in `lineage.json` / run manifest, not as volatile fields defining biological row identity.
   - Compute a canonical semantic hash over stable canonical fields so reruns can prove identical content even if run timestamp changes.

14. Tests.
   - raw checksums unchanged;
   - expected logical manifest present and aliases resolved;
   - canonical schema validation;
   - deterministic IDs;
   - no duplicate measurement_event_id;
   - published row count reconciled;
   - missing targets preserved rather than silently removed;
   - physical target mapped only from raw `Kg MS/ha`;
   - no Box-Cox target substitution;
   - 65 °C / 72 h drying provenance retained;
   - no false 4 cm target equivalence;
   - no calendar-year-as-cycle shortcut;
   - rights class preserved;
   - auxiliary features cannot masquerade as canonical;
   - join integrity;
   - acquisition-date offset/flags correct;
   - raw full headers preserved;
   - repeatability based on stable canonical content hash.

## Scientific questions Phase 1 must answer

- Why does the publisher report 705 samples while the actual v6 `Experimental_data.csv` contains 704 data records (705 text lines including the header)?
- Confirm that all seven actual CSV files contain 704 data records each and document the publisher's 705-row statement separately.
- How do the 92 actual `Sample` identifiers map to the eight published paddocks, including MITA/MITB and QFA/QFB?
- How many unique GPS coordinates exist?
- How many observations exist by measurement year, source pasture and date?
- How many repeated measurements occur at the same coordinates across dates?
- Are there duplicate Date/Lat/Long records, and are they legitimate distinct source events?
- How do the 705 rows relate to the 656 observations and eight-points-per-event design in the 2024 paper?
- How does the 2025 statement of 10–12 composite samples per location relate to the raw data?
- What is the actual distribution of `Kg MS/ha`?
- Are dry matter/fresh matter/moisture values internally coherent?
- What exact Open-Meteo variables/transforms generated each source weather column?
- What is the actual unit/value convention of `RAD_SOL`?
- How often is source Sentinel-2 imagery later than field measurement?
- How old is source Sentinel-2 relative to each measurement?
- Is the source image search temporal window symmetric, pre-only, post-only or otherwise implemented?
- What proportion of rows have usable SR, TOA and weather values?
- Are there source-merge discrepancies in `Complete_data.csv`?
- Which source semantics remain unresolved?

## Completion behaviour

Stop at the Phase 1 gate. Do not proceed to training. Give PASS/FAIL and enumerate every unresolved scientific issue.
