# Design Review Decisions — v4

These decisions were made after reviewing the actual MontadoDB v6 files, the source methodology, Irish grazing measurement conventions and recent work on transferability of satellite biomass models.

## 1. Build outside Farm Return first

The scientific ML system remains a separate Python repository.

Farm Return will consume an inference API later.

Reason: experimental data processing and model iteration must not destabilise the production application or force model choices into frontend code.

## 2. Do not add Farm Return UI wireframes now

No screen mock-ups belong in the ML repository during Phase 0/1.

What belongs here:
- scientific architecture diagrams;
- data contracts;
- inference API draft;
- uncertainty semantics;
- product-target definitions.

Actual Farm Return screens are designed after a defensible output contract exists.

## 3. Separate source measurement from Farm Return product target

The canonical biological event stores what the source actually measured.

It does not force every dataset into "available DM above 4 cm".

The Farm Return cattle-grazing product target is a **target profile**:

`grazing_available_dm_above_4cm_kg_ha`

Other future profiles may include sheep grazing, silage standing crop or total above-ground biomass.

## 4. MontadoDB is the right first engineering dataset, not the final Irish model

Why use it first:
- measured dry matter;
- exact dates and coordinates;
- complete source weather;
- complete Sentinel-2;
- transparent extraction code;
- small enough to audit completely;
- clean actual source package.

Why not treat it as final:
- Iberian system differs from Irish perennial ryegrass grazing;
- spatial support is much smaller than Sentinel pixels;
- source imagery frequently occurs after measurement;
- target cut/reference height is not equivalent to the Irish 4 cm product target.

## 5. Preserve source satellite/weather but rebuild canonical features later

Montado source features are `source_auxiliary`.

Later all compatible datasets should receive the same canonical processing:
- Sentinel-2 surface reflectance;
- Sentinel-1 radar;
- common cloud/quality masking;
- common temporal rules;
- consistent field/pixel aggregation;
- common ERA5-Land features;
- Met Éireann augmentation for Irish production.

This prevents provider/preprocessing differences from becoming hidden dataset identifiers.

## 6. Validation is a first-class scientific component

Random row k-fold performance is not an acceptable headline metric.

Future evaluation must include:
- leave-site-out;
- leave-field/paddock-out;
- leave-year-out;
- leave-domain/country-out;
- final unseen Irish farm holdout.

Simple models must remain in the benchmark set. Complex models do not automatically transfer better.

## 7. Phase 2 must include simple challengers

Minimum model ladder:
- seasonal/mean baseline;
- simple vegetation-index regression;
- ordinary/regularised linear regression;
- PLS regression;
- random forest;
- XGBoost;
- LightGBM;
- CatBoost.

AutoML/ensembles may be challengers later, but only under the same outer scientific split.

## 8. Model two related but distinct problems

Long-term architecture:

A. **Observation model**
Remote sensing -> standing biomass estimate.

B. **Growth/process model**
Previous state + weather + N + soil + grazing/cutting management -> biomass change.

C. **State estimator**
Combines previous state, growth prediction, new remote observations and direct measurements with uncertainty.

Do not collapse these into one opaque model prematurely.

## 9. Uncertainty is part of the product

Every future prediction should be capable of returning:
- point estimate;
- prediction interval;
- model version;
- last usable optical/radar observation;
- data-age/quality indicators;
- confidence reason.

Farm Return should never present false precision.

## 10. Do not optimise away scientific discrepancies

The published 705 vs actual 704 Montado records, the earlier 656-study count, source protocol differences and future-image prevalence remain explicit audit items.

Discrepancies are evidence, not inconveniences.
