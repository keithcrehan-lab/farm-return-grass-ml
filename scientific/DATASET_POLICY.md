# Dataset and Licence Policy (Verified v3 — actual source package audited)

This is an engineering policy, not legal advice. Published licences must be preserved exactly and legal review is required before commercial deployment or before relying on a dataset whose use case is legally ambiguous.

## Rights classes

### commercial_compatible_subject_to_legal_review
The published **dataset** licence permits commercial reuse in general (for example CC BY 4.0), subject to attribution/terms and legal review of the intended ML use and downstream distribution.

### research_restricted_permission_required_for_this_commercially_oriented_project
A non-commercial or otherwise restrictive licence is present. Because Farm Return is a commercially oriented project, do not assume that a prototype/training/validation use qualifies as non-commercial merely because it is not yet shipped. Do not ingest into model-development lineage without explicit permission or legal clearance.

### unknown_pending_review
Rights unresolved. No training/tuning/validation use.

## Registered datasets

### MontadoDB v6
- Data DOI: 10.17632/f9n9s3p99t.6
- Mendeley dataset licence: CC BY 4.0
- Associated Data in Brief article DOI: 10.1016/j.dib.2025.112029
- Associated article licence: CC BY-NC 4.0
- Class for the dataset: commercial_compatible_subject_to_legal_review
- Phase 1 status: active_ingestion

The article and dataset are separate rights objects. Do not assume permissions from one automatically apply to the other.

### North Wyke pasture dry matter
- Dataset DOI: 10.23637/ihvddnpp
- Repository item DOI: 10.23637/rothamsted.99077
- Licence: CC BY 4.0
- Class: commercial_compatible_subject_to_legal_review
- Phase 1 status: registered_only

### Brazil 312 pasture dataset
- DOI: 10.17632/8tjgtkktky.5
- Version: 5
- Licence: CC BY 4.0
- Class: commercial_compatible_subject_to_legal_review
- Phase 1 status: registered_only

### VistaMilk Irish Grass Clover
- DOI: 10.5281/zenodo.14191859
- Licence: CC BY-NC-SA 4.0
- Class: research_restricted_permission_required_for_this_commercially_oriented_project
- Phase 1 status: registered_only; do not ingest for model development without permission/legal clearance

### Teagasc AYAF grass-yield datasets identified
- AYAF Grassland
- AYAF PGSH Plot Trial
- AYAF Reseed Methods Plot Trial
- Licence shown for these three: CC-BY-NC
- Class: research_restricted_permission_required_for_this_commercially_oriented_project
- Phase 1 status: registered_only

Do not generalise this licence to all AYAF resources; other AYAF datasets may have different terms.

## Lineage enforcement

Every future model/evaluation build must export a dataset manifest. Any build marked `commercial_candidate` must fail if any input has a restricted or unresolved rights class.
