# 07: Validate and reproduce the complete setup inventory

Type: task
Parent: 02 — Stage 00 — Reproducible Environment and Dataset Access
Spec: [Stage 00 — Environment and Dataset Setup](../spec.md)
User stories: 6, 31–40, 42–43, 45–46.

**What to build:** A researcher can run one documented offline preparation/validation command over the fixed setup subset and receive a deterministic manifest and complete inventory, with source identity, annotation coverage, time/camera provenance, and actionable pass/fail diagnostics.

**Blocked by:** 05 — Trace frames to capture time and camera conventions; 06 — Compare manual and automatic placement coverage.

**Status:** ready-for-agent

- [ ] The public preparation/validation command covers the exact three takes, six selected videos, and selected frame ranges in the canonical spec without automatically expanding the subset or assigning experiment roles.
- [ ] The generated setup manifest records dataset/release identity, setup purpose, official source split labels, relative asset references, source versions/checksums, selected cameras, frame ranges, and selection/filter settings.
- [ ] The full inventory accounts for every annotation record, including empty/multiple records, missing joints, original provenance, placement coverage, and timestamp availability/reasons. Source-provided and derived fields remain distinguishable.
- [ ] Camera metadata, image-space labels, units/transform provenance, and unresolved limitations remain accessible and traceable without implying verified geometry.
- [ ] Missing required selected assets, malformed annotations, conflicting IDs, and unexpected joint names cause validation to fail with actionable source locations and reasons. Partial inspection is not complete success, and unselected videos are not required assets.
- [ ] Legitimate missing joints, empty records, absent optional fields, and unavailable capture timestamps are supported cases, reported separately from structural failures without silent repair.
- [ ] Identical local sources and configuration reproduce the same inventory and source identities. The command uses repository-relative references and works without network access or credentials after downloading.
- [ ] Generated inventories are separated from immutable raw inputs; licensed source data, generated outputs, and secrets remain outside commits. Preparation neither downloads data nor modifies raw files.
- [ ] Public-boundary fixtures verify complete counting, manifest provenance, deterministic repeated runs, structural-error failure, supported missing-data success, offline operation, and unchanged raw source contents.
- [ ] A command/notebook demonstration validates the downloaded setup subset and explains the report. Document the command, schema, filtering/counting semantics, and known limitations for ticket 08's complete acceptance run.
