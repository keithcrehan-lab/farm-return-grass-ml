# Source Verification Record — MontadoDB v6 and Registered Future Datasets

Verified on 2026-08-25 against primary or publisher-hosted sources.

## MontadoDB v6

Verified:
- Mendeley dataset DOI: 10.17632/f9n9s3p99t.6
- Mendeley version: 6
- Mendeley publication date: 2025-06-11
- Dataset licence shown by Mendeley: CC BY 4.0
- Data in Brief article DOI: 10.1016/j.dib.2025.112029
- Article licence: CC BY-NC 4.0; this is distinct from the Mendeley dataset licence.
- Dataset size: 705 rows/samples in each published tabular component according to the Data in Brief article.
- Eight paddocks/locations: AZI, CUB, GRO, MIT, MUR, PAD, QF, TAP; seven in Portugal and CUB in Spain.
- Sampling years: 2019, 2020 and 2021, corresponding to the three winter-spring vegetative cycles described in the companion study.
- Experimental protocol: composite sample formed from five subsamples; metal quadrat 0.5 m × 0.5 m; electric shears; tree-free areas.
- Laboratory protocol: sample weighed fresh, oven-dried for 72 h at 65 °C, then weighed again to determine DM and moisture; AOAC-based laboratory methods.
- Experimental_data target columns include Kg MS/ha and Kg MV/ha and Box-Cox versions.
- Source weather variables: TEMP_MAX, TEMP_MIN, RAD_SOL, RAIN, WIND_SPD, EVAPOT, PRES_ATM, HUM_REL.
- Released Weather_data.csv values were obtained from Open-Meteo according to the Data in Brief limitations section.
- Satellite search method: initial <1% cloud threshold for S2/L8 and 14-day window; progressive thresholds 1%, 5%, 10%, 20%, 50%, then removal of cloud filter; if no image, windows expand to 30 and 60 days; nearest valid image selected; adjacent pixel values averaged.

Source inconsistency to handle explicitly:
- The Mendeley description uses file spellings `Sentinel-2.csv`, `Sentinel-3.csv`, `Landsat-8.csv`.
- The Data in Brief prose uses `Sentinel_2.csv`, `Sentinel_3.csv`, `Landsat_8.csv`, while its table headings use hyphenated sensor names.
- Therefore Phase 1 must resolve the filenames actually present in the downloaded v6 package and record them; both spellings are documented aliases. It must not fail solely because one documented alias is used.

Known scientific discrepancy:
- Serrano et al. (Agriculture 2024, 14, 1350) reports 656 georeferenced samples, with eight sampling points per field event and totals of 192 (2019), 232 (2020), 232 (2021).
- MontadoDB v6 reports 705 samples and its 2025 Data in Brief methods describe ten to twelve composite samples per location.
- Phase 1 must reconcile or document this difference. No explanation is to be assumed.

## Long-term Irish target

Teagasc explicitly states that grass cover estimation uses a 4 cm residual in its Grass10 measurement guidance. Therefore `available_herbage_dm_above_4cm_kg_ha` is a defensible long-term Irish grazing target. It remains a Farm Return target definition, not a retroactive redefinition of MontadoDB's `Kg MS/ha`.

## North Wyke

Verified:
- CKAN dataset DOI: 10.23637/ihvddnpp
- Rothamsted repository item also exposes repository DOI: 10.23637/rothamsted.99077
- Licence: CC BY 4.0
- Coverage: 2018-04-02 to 2024-03-29
- individual GPS-tagged RPM measurements and field/date summary data
- minimum 30 readings per field/sampling occasion
- RPM equation multiplier changed from 125 to 140 after 2023-04-06

Both Rothamsted identifiers should be retained as aliases/provenance identifiers.

## Brazil pasture dataset

Corrected registration:
- Current/paper-linked version: v5
- DOI: 10.17632/8tjgtkktky.5
- Published 2024-01-29
- Licence: CC BY 4.0
- 312 samples in each of the four CSV tables according to the Data in Brief paper.

Earlier registry value v4 is superseded for future ingestion unless a deliberate version-comparison experiment is requested.

## VistaMilk

Verified:
- Zenodo DOI: 10.5281/zenodo.14191859
- Licence: CC BY-NC-SA 4.0
- Camera GT: 0.5 × 0.5 m quadrats, cut 2–4 cm, dried 16 h.
- Drone GT: two 1.2 × 8 m strips cut at 4 cm, 100 g sample dried at 95 °C for 16 h.

For this commercially oriented project, do not use VistaMilk in training, tuning or product-development validation without appropriate permission/legal clearance. Registration only is safe.

## Teagasc AYAF

The three specific grass-yield datasets identified — AYAF Grassland, AYAF PGSH Plot Trial, and AYAF Reseed Methods Plot Trial — are listed under CC-BY-NC by Teagasc. Do not generalise that licence to every AYAF dataset; some other AYAF resources use different licences.
