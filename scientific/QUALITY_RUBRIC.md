# Quality Rubric v0.1

Quality grades describe the evidence actually present. They do **not** imply that two datasets measure the same target.

## Biological measurement quality

### A — direct physical dry-matter measurement
Destructive/harvested plant material is physically collected and dry matter is determined through a documented drying/weighing laboratory procedure. Sampling support and target definition may still differ from Farm Return's intended Irish 4 cm target.

### B — calibrated field proxy
An indirect instrument such as a rising plate meter produces kg DM/ha using a documented calibration/equation, without destructive dry-matter determination for every observation.

### C — indirect/aggregate target
Harvest yield, visual estimate, model-derived biomass or another indirect quantity not directly equivalent to the desired instantaneous pasture dry-matter state.

### U — unresolved
Source information is insufficient to assign a grade without review.

For MontadoDB `Kg MS/ha`, biological measurement quality is A because fresh material was collected, oven-dried for 72 h at 65 °C, and weighed. This does **not** mean the target is equivalent to herbage above 4 cm.

## Spatial match quality for remote sensing

### A — remote-sensing support well matched
Ground measurement is intentionally aggregated over a field/plot/pixel support that is demonstrably representative of the remote-sensing extraction footprint, with geometry/support documented.

### B — useful co-location with moderate support mismatch
Ground sampling is georeferenced and uses multiple subsamples or a defensible aggregate, but its sampled support is materially smaller/different from the remote-sensing footprint.

### C — strong support mismatch or weak geometry
Ground truth is point/quadrat scale relative to a much larger pixel and the relationship between sampled support and remote footprint is poorly documented.

### U — unresolved
Do not guess. Use during initial ingestion until Phase 1 establishes the support relationship.

MontadoDB begins Phase 1 as spatial grade U. Phase 1 may promote it to B only if the raw package/source documentation demonstrates a defensible relationship between composite sample locations and the satellite extraction footprint.

## Event status

- `valid_source_event`: parsed and internally valid enough for retention.
- `valid_with_flags`: retained but one or more QA flags exist.
- `requires_scientific_review`: source semantics or values prevent reliable interpretation.
- `unreadable_source_record`: only for records that cannot be parsed without loss; preserve raw locator and report separately.

No grade automatically determines future training eligibility. Training eligibility is a separate, model-specific decision recorded with an explicit reason.
