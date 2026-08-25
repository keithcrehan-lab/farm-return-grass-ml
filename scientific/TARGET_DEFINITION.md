# Target and Measurement Definition

## Principle

The canonical biological schema records **what was actually measured**.

Farm Return product outputs are separate target profiles that define how a source measurement relates to a user-facing agronomic quantity.

This prevents one dataset's definition of dry matter from being silently treated as another dataset's definition.

---

## Canonical physical quantity

Primary raw quantity:

`dm_kg_ha`

Meaning:

Dry matter mass per hectare according to the source protocol.

This field alone does **not** imply:
- a 4 cm residual plane;
- pre-grazing availability;
- live-only biomass;
- dairy-cow grazing convention;
- silage harvestable mass.

Those semantics are stored separately.

---

## Measurement semantics to preserve

Where known, every event should store:

- `reference_plane_cm`
- `reference_plane_status`
- `biomass_component_scope`
- `management_context`
- `measurement_method`
- `sampling_design`
- `cutting_tool`
- `subsamples_per_composite`
- `sample_support_area_m2`
- `drying_temperature_c`
- `drying_duration_hours`

Recommended controlled values:

### `biomass_component_scope`
- `live_only`
- `live_plus_dead`
- `green_component`
- `total_above_reference_plane`
- `unknown`

### `management_context`
- `pre_grazing`
- `post_grazing`
- `pre_cut_silage`
- `post_cut`
- `ungrazed_research_plot`
- `unknown`

---

## Farm Return product target profiles

### `grazing_available_dm_above_4cm_kg_ha`

Intended use:
Irish cattle grazing.

Definition:
Dry herbage mass per hectare available above a 4 cm residual reference plane at prediction time.

Important:
This is a **product target profile**, not a universal source-data definition.

Teagasc uses a 4 cm residual convention when estimating cattle grass covers.

### Future profiles

Potential later profiles:
- `sheep_grazing_available_dm_profile`
- `silage_harvestable_dm_kg_ha`
- `total_aboveground_biomass_kg_ha`

These are not yet scientifically defined and must not be implemented by assumption.

---

## Phase 1 MontadoDB target

Canonical raw field:

`dm_kg_ha`

Source:

`Kg MS/ha`

Source semantics:

Dry matter per hectare as reported by the MontadoDB field/laboratory protocol.

Known:
- composite sample;
- five 0.5 m × 0.5 m subsamples;
- electric shears;
- 65 °C;
- 72 hours drying.

Not established for the Farm Return cattle product target:
- reference/cut height equivalent to 4 cm;
- exact live/dead component equivalence;
- pre-grazing management equivalence.

Therefore:

`grazing_available_dm_above_4cm_compatibility = not_established`

Do not convert or relabel MontadoDB to the 4 cm Farm Return product target in Phase 1.

---

## Forbidden substitutions

Never use any of the following as if they were direct physical ground truth without an explicit experiment:

- Box-Cox transformed dry matter;
- NDVI-derived biomass;
- satellite-modelled biomass;
- predicted grass growth;
- fresh matter mathematically converted to DM when direct DM exists;
- plate-meter cover as if it were destructive cut-and-dry without method metadata.
