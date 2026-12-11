# 04: Inspect every body and hand annotation record

Type: task
Parent: 02 — Stage 00 — Reproducible Environment and Dataset Access
Spec: [Stage 00 — Environment and Dataset Setup](../spec.md)
User stories: 10–18, 22–23, 43, 45–46.

**What to build:** A researcher can inspect every body and hand annotation record in the selected takes through a consistent skeleton convention, trace each value back to the source, and see incomplete or empty observations explicitly through public access, a local record inventory, and a notebook example.

**Blocked by:** 03 — Inspect a selected take.

**Status:** ready-for-agent

- [ ] Public access exposes body, left-hand, and right-hand representations with documented name-based joint ordering of 17, 21, and 21 joints. Reordering source JSON keys does not change joint meaning.
- [ ] Preserve every source annotation record, its original fields, camera/view references, anatomical side, and source file/frame/record-position references across the selected annotation ranges.
- [ ] Multiple records remain independently accessible without automatically choosing the first or most complete record. Source position and record count are not person or track identity.
- [ ] Absent joints, empty records, and unavailable optional identity/confidence/visibility fields remain explicit. Do not interpolate, fabricate values, infer occlusion, or silently exclude records from the inventory.
- [ ] Expose 2D annotation input separately from 3D ground truth access. Reference values must not enter the reconstruction-input representation for the same sample.
- [ ] Body and hand records can be inspected when they occupy different frame ranges, including the non-overlapping windows in the selected GeorgiaTech take.
- [ ] Preserve manual/auto placement labels as source provenance without interpreting them as confidence. Placement filtering and comparative reports are delivered by ticket 06.
- [ ] A command/notebook example shows source traceability, missing joints, and multiple or empty records through package behavior. Inventory counts cover all records even when the display is sampled.
- [ ] Public-boundary fixtures verify reordered names, anatomical sides, missing observations, empty/multiple records, unavailable optional fields, and separate 2D/reference access. Malformed records, conflicting supplied IDs, and unexpected joint names produce actionable source diagnostics without silent repair.
- [ ] Document the observed released annotation layout and normalized access contract. Reads and inventories remain offline and leave raw inputs unchanged.
