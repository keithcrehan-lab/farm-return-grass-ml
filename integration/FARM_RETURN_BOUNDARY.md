# Farm Return Integration Boundary

## No UI wireframes in Phase 0/1

The ML repository does not decide screen layout.

It defines a future machine-readable prediction contract.

The Farm Return application can later design mobile/desktop UI around that contract.

## Draft future response contract

Illustrative only — not implemented in Phase 0/1:

```json
{
  "field_id": "uuid",
  "target_profile": "grazing_available_dm_above_4cm_kg_ha",
  "prediction_date": "2026-08-25",
  "estimate_kg_dm_ha": 2380,
  "prediction_interval_kg_dm_ha": {
    "lower": 2150,
    "upper": 2610,
    "coverage": 0.90
  },
  "data_quality": {
    "confidence": "moderate",
    "last_optical_observation_days": 3,
    "last_radar_observation_days": 1,
    "direct_measurement_age_days": 8
  },
  "model": {
    "name": "grass_state_ie",
    "version": "1.0.0"
  }
}
```

## UI design timing

Design detailed Farm Return screens when:
1. the target profile is fixed;
2. uncertainty semantics are fixed;
3. the model outputs and update cadence are stable;
4. we know which fields are useful rather than merely technically available.

At that stage wireframes should cover:
- field map;
- current grass cover;
- confidence/age;
- growth trend;
- grazing readiness;
- measurement calibration workflow;
- historical chart;
- farmer correction/plate-meter entry.
