# 06: Compare manual and automatic placement coverage

Type: task
Parent: 02 — Stage 00 — Reproducible Environment and Dataset Access
Spec: [Stage 00 — Environment and Dataset Setup](../spec.md)
User stories: 19–21, 43, 45–46.

**What to build:** A researcher can compare the complete annotation population with an explicit manual-only inspection, see manual/auto joint coverage, and trace filtered observations to the original records without losing source-population accounting.

**Blocked by:** 04 — Inspect every body and hand annotation record.

**Status:** resolved

- [x] Public inspection retains both manual and automatic placements by default and offers an explicit manual-only view without changing source records.
- [x] Placement provenance remains available with joint names, anatomical sides, camera/view references, and source file/frame/record-position references. Do not convert labels into numeric confidence or visibility.
- [x] Command output reports the full source record population separately from filtered observation/joint coverage, including incomplete and empty records. A filtered display must not silently redefine the population used for inventory counts.
- [x] Records with no retained manual observations remain accounted for and traceable to their original positions; filtering must not fabricate identity or choose a different source record automatically.
- [x] A notebook example compares unfiltered and manual-only coverage through the public package boundary and explains what the counts measure.
- [x] Public-boundary fixtures cover mixed manual/auto placements, records containing only automatic placements, missing joints, empty/multiple records, stable provenance, and unchanged unfiltered counts across repeated filtering.
- [x] Document the filtering behavior and report interpretation. Local inspection does not need capture-timestamp work, network access, or credentials and leaves raw inputs unchanged.



## Answer

Implemented `Dataset.annotation_inputs(..., manual_only=True)` retaining every source record, view, skeleton position, original field and provenance. Only exact manual labels retain coordinates; automatic/unlabelled observations become unavailable in this inspection view. Confidence, visibility and ground truth remain unchanged.

`Dataset.placement_coverage(..., manual_only=False)` reports full source inventory separately from total and per-view/anatomical-skeleton observation counts. Every supplied camera/joint/record observation counts separately. CLI `--manual-only` includes complete coverage independently of sampled display. Documentation and notebook explain interpretation.

Three public-boundary red-to-green cycles cover filtering, coverage and CLI. Merged integration `661a9e47`; complete suite: **20 passed**. Real-source comparison and notebook comparison cell executed offline for all three takes and both kinds. Body: 241 records, 17,320 observations (10,644 manual / 6,676 auto). Hand: 217 records including four empty, 27,440 observations (17,061 manual / 10,379 auto). Filtering preserves full inventory and record provenance. Raw annotation SHA-256 hashes unchanged. No parent/spec or preparation implementation added.
