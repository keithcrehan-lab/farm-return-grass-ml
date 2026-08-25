# Validation Protocol — Foundational Rules

Phase 0/1 does not train a scientific model, but validation policy is fixed now to prevent future leakage.

## Scientific validation prohibited

Random row-level train/test splitting is prohibited for headline performance because repeated observations can share paddocks, sites, dates, environments or adjacent pixels.

## Required future outer validation families

1. Leave-site-out.
2. Leave-field/paddock-out where field identifiers exist.
3. Leave-year/season-out.
4. Leave-country/domain-out for transfer experiments.
5. Final Irish external holdout on farms never seen during training.

## Primary future metrics

- MAE in kg DM/ha
- RMSE in kg DM/ha
- R²
- mean signed bias
- median absolute error
- error by biomass band
- error by month/season
- error by site
- error by satellite age
- error by optical-data quality

## Leakage checks fixed now

- imagery date after target date
- same field/site in train and test
- transformed target accidentally used as feature
- fresh matter and moisture used to mathematically reconstruct the target in an experiment intended to simulate remote prediction
- target-derived laboratory variables used in a deployment feature set
- dataset/site/farm IDs used as predictors


## Additional v4 validation decision

Recent large grazingland transferability work demonstrates that random k-fold performance can be materially over-optimistic and that simpler models can transfer more consistently than complex ML models.

Therefore Phase 2+ must include simple models such as linear/regularised regression and PLS regression as genuine competitors, not merely ceremonial baselines.

Hyperparameter tuning, feature selection and ensemble weighting must occur entirely inside the training portion of each outer grouped/temporal split.
