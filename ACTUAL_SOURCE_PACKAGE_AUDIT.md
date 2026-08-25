# Actual MontadoDB v6 Source Package Audit

## Package identity

Uploaded ZIP SHA-256:

`f445c3abb31f3375853be5cadcc73768b63aa5fec1082dbb3d73bcfbbfa8d69f`

The package contains the expected seven CSV datasets, one satellite metadata JSON file and three scripts/notebook artefacts.

Actual metadata filename:

`dataset/satellites_info.json`

This differs from publisher prose that refers to `Satellite_info.json`.

## Critical row-count finding

Publisher metadata and the 2025 data article state that the files contain 705 samples/rows.

The actual uploaded v6 package contains:

- 704 data records in every CSV;
- 705 physical text lines in every CSV when the header is included.

Therefore Phase 1 must treat this as a source-metadata discrepancy rather than assert 705 biological records.

## Experimental_data.csv

Shape: 704 × 15.

Exact headers:

- Date
- DOY
- Sample
- Lat
- Long
- PMC (%)
- PB (g/100g)
- NDF (g/100g)
- Kg MS/ha
- Kg MV/ha
- PB (g/100g)_BoxCox
- PMC (%)_BoxCox
- NDF (g/100g)_BoxCox
- Kg MS/ha_BoxCox
- Kg MV/ha_BoxCox

No missing cells.

Date range: 2019-01-09 through 2021-05-18.

Year counts:

- 2019: 232
- 2020: 295
- 2021: 177

Unique measurement dates: 59.

Unique Sample identifiers: 92.

Unique Lat/Long pairs: 92.

Duplicate Date/Lat/Long events: 0.

Duplicate complete rows: 0.

DOY mismatches: 0.

## Dry matter target

`Kg MS/ha`:

- minimum: 103.3
- 5th percentile: 433.0
- median: 1,400.0
- mean: 1,851.46
- 95th percentile: 4,828.05
- maximum: 13,000.0

No missing target values.

No record has dry matter greater than fresh matter.

The relationship between `Kg MS/ha`, `Kg MV/ha` and `PMC (%)` is internally extremely consistent; the median absolute residual between DM/fresh fraction and `1 - PMC/100` is approximately 0.00026.

## Weather_data.csv

Shape: 704 × 11.

No missing cells.

Exact headers include:

- TEMP_MAX (ºC)
- TEMP_MIN (ºC)
- RAD_SOL (MJ/m²)
- RAIN (mm)
- WIND_SPD (km/h)
- EVAPOT (mm)
- PRES_ATM (hPa)
- HUM_REL (%)

The actual package therefore resolves an earlier source-prose ambiguity: the radiation column is labelled MJ/m², not J/m².

Source code calls the Open-Meteo ERA5 archive endpoint and uses `shortwave_radiation_sum`.

All 704 experimental records join one-to-one to weather using Date + Lat + Long.

## Sentinel-2.csv

Shape: 704 × 30.

No missing cells.

All 704 experimental records join one-to-one using Date + Lat + Long.

Surface-reflectance acquisition offsets relative to biological sampling:

- range: -7 to +6 days
- same day: 58
- future imagery: 342
- past imagery: 304
- absolute offset 0–2 days: 343
- 3–5 days: 251
- 6–10 days: 110
- >10 days: 0

TOA acquisition offsets:

- range: -7 to +6 days
- same day: 66
- future imagery: 295
- past imagery: 343
- absolute offset 0–2 days: 359
- 3–5 days: 250
- 6–10 days: 95
- >10 days: 0

This confirms that future imagery is common and must be explicitly flagged in future modelling.

## Source satellite search code

The actual notebook searches symmetric windows around the sample date:

- ±7 days
- ±15 days
- ±30 days

These correspond to total spans of 14, 30 and 60 days.

The helper then sorts candidate imagery by absolute date difference from the target date.

For Sentinel-2 and Landsat-8 the notebook tries cloud thresholds of 1, 5, 10, 20 and 50 percent, followed by no cloud threshold.

The helper script uses bicubic resampling and a 3×3 focal operation to derive the average of the eight neighbouring pixels.

## Other satellite tables

- Sentinel-3.csv: 704 rows, no missing cells.
- Modis.csv: 704 rows, no missing cells.
- Landsat-8.csv: 704 rows, 8 missing cells.
- Complete_data.csv: 704 rows × 129 columns, 8 missing cells.

## Implications for Phase 1

1. Do not hard-code 705 as the expected number of actual biological records.
2. Preserve the publisher's 705 claim as provenance and reconcile it against the 704-row source.
3. Use the exact uploaded headers, not the normalised headers from publisher prose.
4. Use `satellites_info.json` as the actual filename while retaining the publisher alias in provenance.
5. Preserve all 92 Sample identifiers.
6. Do not equate Sample directly with one of eight paddock codes without explicit mapping.
7. Treat source Sentinel-2 as auxiliary because 42–49% of acquisition dates, depending on product, occur after the biological measurement.
8. The actual source search is symmetric around the measurement date.
9. The actual package is internally clean enough to proceed to Phase 1 after Phase 0 passes.

## Note on this transcription

Several publisher/source documents in this bootstrap pack (this audit included) were supplied to Claude Code with visible character-encoding corruption (mojibake) in narrative prose — e.g. multiplication signs, en dashes, degree signs and the m² unit. Those narrative artefacts have been normalised to their evident intended characters in the copies committed to this repository (this file, `CLAUDE.md`, `README_PHASE_0_1.md`, etc.) because they are almost certainly a copy/paste or transport encoding defect, not source semantics, and CLAUDE.md rule 32 forbids treating narrative clean-up as a policy change.

Exact-header fields that are asserted to be literal transcriptions of real uploaded CSV column names (for example `Weather_data.csv` headers such as `TEMP_MAX (ºC)` and `RAD_SOL (MJ/m²)`, and the Sentinel-2 band prefixes) have been preserved as given, including the `º`/`²` glyphs, because CLAUDE.md rule 10 requires preserving source unit labels and the Phase 1 master prompt requires exact raw headers. **This is an unresolved ambiguity**: nobody in this environment has opened the actual MontadoDB v6 ZIP (it is not present on disk here — see the Phase 0 completion report), so the true byte-for-byte header spelling cannot be confirmed yet. Phase 1 must re-derive these headers directly from the real file and treat any mismatch against this document as authoritative evidence over this audit note.
