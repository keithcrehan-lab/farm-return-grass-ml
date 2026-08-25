# CLAUDE.md — Scientific Operating Rules (Verified v3 — actual source package audited)

You are implementing a scientific data system. Model performance is never allowed to override scientific integrity.

## Non-negotiable rules

1. Never modify source files in `data/raw`; verify immutability using stored checksums.
2. Never overwrite source-provided values.
3. One source biological measurement event equals one canonical event row, even if the target or coordinates are missing/flagged.
4. Never create multiple target rows because multiple images, bands, pixels, weather variables or transformed values exist.
5. `Experimental_data.csv` is the authoritative MontadoDB source for biological/laboratory values.
6. `Complete_data.csv` is a convenience merge only; it is never authoritative.
7. Never silently impute missing target values.
8. Never silently delete outliers or malformed-but-readable source rows. Preserve, flag and report them.
9. Never use Box-Cox columns as canonical physical targets.
10. Preserve source unit labels. Convert only through explicit, tested transformations after source semantics are verified.
11. Never infer unreported details. MontadoDB drying is reported as 72 h at 65 °C; cut height is not established by the verified source used here and remains null unless a primary source proves it.
12. Never assume the 705 MontadoDB rows are identical to the 656 observations described in the 2024 companion paper. Record and investigate the discrepancy.
13. Record the additional protocol discrepancy: the 2024 study describes eight sampling points per field event; the 2025 data article describes ten to twelve composite samples per location.
14. Never join auxiliary tables by row order without independently proving row-level correspondence. Row order may be used only as corroborating evidence after identity checks.
15. Validate joins using the strongest common raw identifiers available, typically Date + Lat + Long and any source sample/pasture identifier if actually present.
16. Every source row receives a deterministic source locator and checksum. Do not rely on a dataframe index alone.
17. Recommended source identity: dataset/version + actual filename + physical source line/record position + raw-row checksum. Duplicate raw rows must retain distinct source locators.
18. Every canonical event receives a deterministic `measurement_event_id` derived from immutable source identity.
19. Every satellite record must carry a signed acquisition-date offset when an acquisition date exists. If offset > 0, set `future_image_flag=true`.
20. Do not assume the source temporal window is pre-only or symmetric until source code/data prove it.
21. Source-supplied satellite features are `source_auxiliary`, never `canonical_remote_sensing`.
22. Source-supplied weather is `source_auxiliary`, never `canonical_weather`.
23. Do not create the future Copernicus/ERA5 pipeline in Phase 0 or Phase 1.
24. Do not train or tune a production candidate model in Phase 0 or Phase 1.
25. No random-row train/test result may ever be reported as scientific validation.
26. Dataset/site/farm/field identifiers must never become predictive features in future scientific benchmarks unless a protocol explicitly authorises the experiment.
27. Restricted/non-commercial data must never enter commercial-oriented training/tuning/validation lineage without explicit permission/legal clearance. Registration alone is allowed.
28. Every exclusion or training-eligibility decision must have an explicit machine-readable reason.
29. Every transformation must be reproducible from code and configuration.
30. Build timestamp and git commit belong in dataset/run lineage metadata, not in the biological identity of each row.
31. Scientific reports must include missingness, duplicates, implausible values, leakage risks, source inconsistencies and unresolved assumptions.
32. Never change scientific policy files solely because a result improves or worsens.
33. Tests are part of the scientific record. Do not weaken a test to make a pipeline pass without documenting and scientifically reviewing the reason.
34. When uncertain about source semantics, stop only the affected transformation, preserve the source row, and record `requires_scientific_review`.


35. The canonical biological schema is target-agnostic. Never rewrite a source dry-matter measurement into a Farm Return product target profile unless compatibility is scientifically established.
36. `grazing_available_dm_above_4cm_kg_ha` is a product target profile for Irish cattle grazing, not a universal synonym for `dm_kg_ha`.
37. No Farm Return screen/UI implementation is in scope for Phase 0 or Phase 1.
38. Architecture diagrams and API contracts may be documented, but must not be treated as implemented production interfaces.
39. Future model benchmarks must preserve simple linear/PLS challengers because transfer performance, not algorithmic complexity, determines scientific value.

## Phase guardrail

Phase 0 = architecture and rules.
Phase 1 = MontadoDB ingestion and audit.
No modelling task is in scope unless explicitly promoted to Phase 2.
