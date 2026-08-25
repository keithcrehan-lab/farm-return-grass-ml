# Reference Notes for Scientific Decisions

This file records external evidence behind major design choices. It is not a substitute for the source papers.

## Irish 4 cm grazing convention

Teagasc grass-measurement guidance states that 4 cm residuals are used when estimating cattle grass covers and describes cut-and-weigh to 4 cm.

Use:
- product-target definition for Irish cattle grazing;
- not as a universal raw measurement definition.

## Transferability and validation

Scientific Reports (2026), "Bringing cross-validation into the real world to evaluate transferability of satellite-based vegetation models", used nearly 10,000 standing herbaceous grazingland biomass samples and found random k-fold validation materially more optimistic than unseen-year evaluation. Simpler models were more consistent in extrapolative tests.

Implication:
- site/year/domain holdouts are mandatory;
- simple linear/PLS baselines remain scientific challengers.

## Remote-sensing spatial support

Recent grassland biomass work explicitly identifies field-quadrat versus 10 m satellite support mismatch as a source of uncertainty.

Implication:
- biological measurement quality and satellite spatial-compatibility quality are separate dimensions.

## Irish growth-process modelling

Teagasc's MoSt grass growth system uses weather, fertiliser, historical grass measurement, soil and management information and is integrated with PastureBase Ireland.

Implication:
- Farm Return should eventually separate a remote observation model from a growth/process model, then combine them.

## High-frequency imagery

Recent pasture work reports Sentinel-2 biomass performance around R² 0.87 / MAE 255 kg DM/ha and improvement when higher-frequency imagery is available.

Implication:
- temporal availability matters;
- Sentinel-1 and state propagation are important for cloudy Ireland;
- model quality should not be judged only on clear-image days.
