# Scientific Architecture

## Development boundary

```mermaid
flowchart LR
    A[Public / licensed ground truth] --> B[Canonical measurement events]
    B --> C[Quality + provenance]
    C --> D[Canonical feature factory]
    D --> E[Observation models]
    C --> F[Growth/process models]
    E --> G[State estimator]
    F --> G
    G --> H[Inference API]
    H --> I[Farm Return]
```

## Long-term paddock state concept

```mermaid
flowchart TD
    P[Previous grass state] --> G[Growth/process model]
    W[Weather] --> G
    N[N fertiliser / slurry] --> G
    M[Grazing / cutting management] --> G
    S[Soil / terrain] --> G
    G --> PRIOR[Prior biomass state]

    O[Sentinel-2 / Sentinel-1 observation] --> OBS[Observation model]
    OBS --> STATE[State estimator]
    PRIOR --> STATE
    DIRECT[Plate meter / cut-and-dry measurement] --> STATE

    STATE --> OUT[Current biomass estimate + uncertainty]
```

## Why this architecture

A satellite image is an observation of vegetation state, not a complete biological growth model.

Weather and management explain how the paddock state evolves between direct or remotely sensed observations.

The state-estimation layer allows Farm Return eventually to update a field every day rather than merely displaying the most recent cloud-free satellite value.

## Phase boundaries

Phase 0/1 build only the left-hand data foundation.

No state estimator, production API or Farm Return integration is built yet.
