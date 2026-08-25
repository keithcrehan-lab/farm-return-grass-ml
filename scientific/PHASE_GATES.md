# Phase Gates (Verified v3 — actual source package audited)

## Phase 0 exit gate

PASS only when:
- repository structure exists;
- schemas validate;
- dataset registry is machine-readable;
- dataset/article rights can be represented separately;
- rights class is mechanically enforced;
- deterministic source identity and canonical event IDs are defined;
- volatile run metadata is separated from canonical biological identity;
- raw data are gitignored and protected by checksum policy;
- tests run in one command;
- no model training is needed to pass.

## Phase 1 exit gate

PASS only when:
- MontadoDB v6 source files are frozen/checksummed;
- exact source filenames are recorded and documented aliases resolved;
- published 705-row expectation is confirmed or discrepancy formally investigated;
- no source biological row is silently lost;
- exact raw headers are preserved;
- dates parse and DOY audit exists;
- vegetative cycle is not incorrectly equated with calendar year;
- source pasture-code audit exists;
- coordinate audit exists;
- target missingness/distribution/consistency report exists;
- 65 °C / 72 h drying provenance is represented;
- cut height remains unasserted unless independently verified;
- 656-vs-705 and 8-vs-10/12 source-protocol reconciliation exists;
- weather join and exact source-variable audit exists;
- source Sentinel-2 join/date-offset audit exists;
- source Sentinel-3/Landsat/MODIS audits exist or explicit, justified deferrals are documented;
- `Complete_data.csv` reconciliation exists;
- source satellite/weather records are auxiliary, not canonical;
- lineage and stable semantic content hash are generated;
- restricted datasets remain registration-only;
- all tests pass.

## Automatic FAIL conditions

- raw source edited;
- target events duplicated by imagery;
- source events silently deleted;
- silent target imputation;
- Box-Cox value used as physical target;
- drying information reverted to unknown despite verified source;
- cut height invented;
- Montado target relabelled as Irish above-4-cm target;
- vegetative cycle set equal to year without documented cycle logic;
- source weather/satellite called canonical;
- future image treated as contemporaneous without flag;
- restricted dataset ingested into model-development lineage without permission/legal clearance;
- volatile timestamp included in the stable biological identity/content hash;
- model performance reported as Phase 1 success.
