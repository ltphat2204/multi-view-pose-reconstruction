# 07: Validate and reproduce the complete setup inventory

Type: task
Parent: 02 — Stage 00 — Reproducible Environment and Dataset Access
Spec: [Stage 00 — Environment and Dataset Setup](../spec.md)
User stories: 6, 31–40, 42–43, 45–46.

**What to build:** A researcher can run one documented offline preparation/validation command over the fixed setup subset and receive a deterministic manifest and complete inventory, with source identity, annotation coverage, time/camera provenance, and actionable pass/fail diagnostics.

**Blocked by:** 05 — Trace frames to capture time and camera conventions; 06 — Compare manual and automatic placement coverage.

**Status:** resolved

- [x] The public preparation/validation command covers the exact three takes, six selected videos, and selected frame ranges in the canonical spec without automatically expanding the subset or assigning experiment roles.
- [x] The generated setup manifest records dataset/release identity, setup purpose, official source split labels, relative asset references, source versions/checksums, selected cameras, frame ranges, and selection/filter settings.
- [x] The full inventory accounts for every annotation record, including empty/multiple records, missing joints, original provenance, placement coverage, and timestamp availability/reasons. Source-provided and derived fields remain distinguishable.
- [x] Camera metadata, image-space labels, units/transform provenance, and unresolved limitations remain accessible and traceable without implying verified geometry.
- [x] Missing required selected assets, malformed annotations, conflicting IDs, and unexpected joint names cause validation to fail with actionable source locations and reasons. Partial inspection is not complete success, and unselected videos are not required assets.
- [x] Legitimate missing joints, empty records, absent optional fields, and unavailable capture timestamps are supported cases, reported separately from structural failures without silent repair.
- [x] Identical local sources and configuration reproduce the same inventory and source identities. The command uses repository-relative references and works without network access or credentials after downloading.
- [x] Generated inventories are separated from immutable raw inputs; licensed source data, generated outputs, and secrets remain outside commits. Preparation neither downloads data nor modifies raw files.
- [x] Public-boundary fixtures verify complete counting, manifest provenance, deterministic repeated runs, structural-error failure, supported missing-data success, offline operation, and unchanged raw source contents.
- [x] A command/notebook demonstration validates the downloaded setup subset and explains the report. Document the command, schema, filtering/counting semantics, and known limitations for ticket 08's complete acceptance run.


## Answer

Implemented public `pose_reconstruction.prepare.prepare(repository, *, config=None, raw=..., output=None)` and `python -m pose_reconstruction.prepare`. Default output is deterministic sorted JSON under `data/processed/stage00/setup-inventory.json`; failed structural validation exits 1. Generated output is restricted to processed data outside raw inputs. Manifest preserves release/split/configuration, original source fields and relative references, streams SHA-256 for required assets, and checks the complete local raw tree against 20 GiB. Complete annotations retain separate input/reference records, all record positions, explicit availability and placement counts. Every selected frame has clock/image-space provenance; all camera source entries and unresolved conventions remain inspectable.

Structural validation diagnoses missing selected assets, conflicting capture/take/video/config identifiers, shared selected-video sources, malformed annotations/camera matrices, unexpected joints and invalid synchronization/video metadata. Supported missing joints/optional fields, empty records/frame lists, unavailable indexed extrinsics and timestamp boundaries remain explicit. Source CSV reads are bounded to one selected interval per take; capture/synchronization caches invalidate on file size/mtime changes. No raw edits, downloads, credentials, geometry or ticket 08 implementation was added.

TDD at the approved public seam: missing-module red then deterministic complete-inventory green; malformed camera/sync-range red then green; conflicting take-name red then green; shared selected-video diagnostic red then green. **32 tests pass**: all 20 existing tests and 12 preparation cases, including repeated deterministic CLI outputs, missing-source exit 1, raw-output rejection, supported missing data and unchanged raw fixture checksums. `git diff --check` passes.

Real offline command demonstration: **valid=true, 21 required assets, three takes, six selected native-resolution videos**, no errors. Local raw bytes **418,356,367**, below **21,474,836,480**. Complete report has **3,252 camera/frame contexts**, **3,246 mapped timestamps**, and **6 supported final-boundary unavailable contexts**. Body record counts **34/101/106**, hand **30/95/92**, including **4 empty hand records**, match source notes. Body/hand windows remain independent.

Two final real runs produced identical **62,077,842-byte** reports, SHA-256 **ba2354071c5160a5326197c345d6d3949e0bdcdb93fc5d4c0d37aa7138527327**, with identical checksums for all **21 raw assets**. Generated inventory is ignored, not committed. Video validation decodes selected boundary frames and probes metadata, not every encoded frame. `docs/setup-preparation.md` documents command/API, schema, source versus derived fields, counting/filter rules and limits. Ticket 08 retains final notebook/smoke acceptance.
