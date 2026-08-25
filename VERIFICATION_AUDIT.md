# Verification Audit — Changes from starter pack v1 to verified v3

## Confirmed correct in v1

- MontadoDB v6 DOI, version and Mendeley publication date.
- 705 published rows/samples.
- Eight paddocks and expected codes.
- 2019, 2020, 2021 measurement years.
- Five 0.5 × 0.5 m subsamples, electric shears, tree-free sampling.
- Kg MS/ha and Kg MV/ha target/source fields.
- Weather variable family.
- Sentinel-2 SR/TOA band families.
- 14/30/60-day source image search and progressive cloud-threshold relaxation.
- Dataset licence CC BY 4.0.
- Article and dataset rights should be tracked separately.
- 656-vs-705 discrepancy is real and requires audit.
- North Wyke CC BY 4.0, six-year period, GPS individual readings and field summaries.
- VistaMilk CC BY-NC-SA 4.0.
- The three identified Teagasc AYAF grass-yield datasets are CC-BY-NC.

## Corrected

1. **Drying protocol** — v1 left temperature/duration unknown. Source explicitly reports **65 °C for 72 h**. Corrected.
2. **Vegetative cycle** — v1 derived cycle from calendar year. This can be wrong for December 2020 in the 2020/2021 cycle. Corrected to preserve measurement year and assign cycle only under a documented rule.
3. **Brazil dataset version** — future registry pointed to v4. The paper/current dataset points to **v5, DOI 10.17632/8tjgtkktky.5**, 312 rows. Corrected.
4. **North Wyke identifiers** — v1 stored only `10.23637/ihvddnpp`; Rothamsted also exposes repository DOI `10.23637/rothamsted.99077`. Both now retained.
5. **Montado satellite filenames** — publisher sources disagree between hyphens and underscores. v1 would stop on a documented alias. v2 accepts only the documented aliases and records the actual downloaded filename.
6. **Sentinel raw headers** — v1 listed short band names, while the published CSV schema includes wavelength annotations in full column headers. v2 matches stable prefixes and preserves exact raw headers.
7. **Weather units** — v1 normalised solar radiation directly to J/m². v2 preserves raw units and requires source-code verification before conversion, because source labels/API semantics must be reconciled.
8. **Run metadata/reproducibility** — v1 required row-level ingestion timestamps while also expecting identical reruns. v2 moves volatile run metadata to lineage/run manifests and uses a stable semantic content hash.
9. **Missing targets** — v1 schema effectively required a non-null DM target. v2 preserves all source biological events and flags target missingness rather than dropping rows.
10. **NC dataset use** — v2 is stricter: VistaMilk/Teagasc NC datasets are registration-only for this commercially oriented project unless permission/legal clearance is obtained. A prototype is not automatically non-commercial.
11. **Spatial support wording** — v2 clarifies that 10 m is only the finest relevant Sentinel-2 support; several bands are coarser.
12. **Source protocol discrepancy** — v2 adds the 2024 eight-points-per-event versus 2025 ten-to-twelve-composites wording as an explicit reconciliation task.

## Status

The overall architecture and scientific strategy in v1 were sound, but v1 should **not** be handed to Claude unchanged because corrections 1, 2, 5, 6 and 8 can materially affect ingestion/reproducibility. Use verified v3.
