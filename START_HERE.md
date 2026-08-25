# START HERE — Farm Return Grass ML Bootstrap v4

## What this pack is

This is the controlled bootstrap package for the separate `farm-return-grass-ml` repository.

It is designed to be dropped into a fresh GitHub Codespace and handed to Claude Code.

## What Claude should do first

**Phase 0 only.**

Phase 0 builds the scientific software skeleton, schemas, provenance controls, rights controls, tests and reproducibility framework.

Claude must **not** train a grass-mass model, build Farm Return UI, call Sentinel/ERA5 APIs, or ingest the MontadoDB source archive during Phase 0.

## Source data included

The user's untouched MontadoDB v6 ZIP is stored under:

`incoming/MontadoDB_v6_SOURCE_DO_NOT_MODIFY.zip`

It is present for convenience but quarantined from Phase 0. It must not be unpacked or processed until Phase 1 is explicitly authorised.

## Order of reading

1. `CLAUDE.md`
2. `DESIGN_REVIEW_DECISIONS.md`
3. `scientific/TARGET_DEFINITION.md`
4. `scientific/QUALITY_RUBRIC.md`
5. `scientific/DATASET_POLICY.md`
6. `scientific/VALIDATION_PROTOCOL.md`
7. `scientific/PHASE_GATES.md`
8. `architecture/SCIENTIFIC_ARCHITECTURE.md`
9. `integration/FARM_RETURN_BOUNDARY.md`
10. `prompts/PROMPT_TO_PASTE_IN_CLAUDE.md`

## UI / wireframes

There are deliberately **no Farm Return screen wireframes** in this repository.

This repository owns scientific measurement, feature engineering, model evaluation and inference contracts.

The Farm Return application owns user experience and presentation.

Architecture diagrams and a draft API contract are included because they define technical boundaries without prematurely designing UI.

## Current scientific sequence

Phase 0 — scientific software foundation
Phase 1 — MontadoDB v6 canonicalisation and audit
Phase 2 — controlled baseline modelling
Phase 3 — North Wyke temperate pasture ingestion
Phase 4+ — canonical satellite/weather pipeline and transfer experiments
Later — Irish external validation, growth model, state estimator and Farm Return API integration
