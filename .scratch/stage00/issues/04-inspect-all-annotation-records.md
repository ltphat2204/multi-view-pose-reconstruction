# 04: Inspect every body and hand annotation record

Type: task
Parent: 02 — Stage 00 — Reproducible Environment and Dataset Access
Spec: [Stage 00 — Environment and Dataset Setup](../spec.md)
User stories: 10–18, 22–23, 43, 45–46.

**What to build:** A researcher can inspect every body and hand annotation record in the selected takes through a consistent skeleton convention, trace each value back to the source, and see incomplete or empty observations explicitly through public access, a local record inventory, and a notebook example.

**Blocked by:** 03 — Inspect a selected take.

**Status:** resolved

- [x] Public access exposes body, left-hand, and right-hand representations with documented name-based joint ordering of 17, 21, and 21 joints. Reordering source JSON keys does not change joint meaning.
- [x] Preserve every source annotation record, its original fields, camera/view references, anatomical side, and source file/frame/record-position references across the selected annotation ranges.
- [x] Multiple records remain independently accessible without automatically choosing the first or most complete record. Source position and record count are not person or track identity.
- [x] Absent joints, empty records, and unavailable optional identity/confidence/visibility fields remain explicit. Do not interpolate, fabricate values, infer occlusion, or silently exclude records from the inventory.
- [x] Expose 2D annotation input separately from 3D ground truth access. Reference values must not enter the reconstruction-input representation for the same sample.
- [x] Body and hand records can be inspected when they occupy different frame ranges, including the non-overlapping windows in the selected GeorgiaTech take.
- [x] Preserve manual/auto placement labels as source provenance without interpreting them as confidence. Placement filtering and comparative reports are delivered by ticket 06.
- [x] A command/notebook example shows source traceability, missing joints, and multiple or empty records through package behavior. Inventory counts cover all records even when the display is sampled.
- [x] Public-boundary fixtures verify reordered names, anatomical sides, missing observations, empty/multiple records, unavailable optional fields, and separate 2D/reference access. Malformed records, conflicting supplied IDs, and unexpected joint names produce actionable source diagnostics without silent repair.
- [x] Document the observed released annotation layout and normalized access contract. Reads and inventories remain offline and leave raw inputs unchanged.


## Answer

Implemented read-only `Dataset.annotation_inputs`, `ground_truth`, and `annotation_inventory`, backed by explicit 17/21/21 name conventions. Every source position survives; empty records and unavailable joints remain explicit. Separate original-field groups prevent reference coordinates entering 2D input. Source-aware structural diagnostics reject unexpected joints, malformed points, and conflicting supplied take/frame identifiers. Placement labels are preserved without filtering.

`docs/annotation-access.md`, `python -m pose_reconstruction.inspect_annotations`, and `notebooks/annotation-records.ipynb` document and demonstrate traceability and full versus sampled populations. The notebook is an example; clean-kernel full workflow acceptance remains ticket 08.

Validation: 13 public-boundary tests passed (3 inherited, 10 annotation cases). Red evidence: missing annotation_inputs failed first; malformed fixtures and zero-record frame accounting failed before implementation. Command fixture checks all raw JSON bytes unchanged. Offline real-subset inventory found body records 34/101/106 and hand records 30/95/92 across the three selected takes; cmu_bike08_5 retains four empty hand records. GeorgiaTech independent windows remain body624�924 and hand64�361. No raw assets modified.
