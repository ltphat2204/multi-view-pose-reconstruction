# 06: Compare manual and automatic placement coverage

Type: task
Parent: 02 — Stage 00 — Reproducible Environment and Dataset Access
Spec: [Stage 00 — Environment and Dataset Setup](../spec.md)
User stories: 19–21, 43, 45–46.

**What to build:** A researcher can compare the complete annotation population with an explicit manual-only inspection, see manual/auto joint coverage, and trace filtered observations to the original records without losing source-population accounting.

**Blocked by:** 04 — Inspect every body and hand annotation record.

**Status:** ready-for-agent

- [ ] Public inspection retains both manual and automatic placements by default and offers an explicit manual-only view without changing source records.
- [ ] Placement provenance remains available with joint names, anatomical sides, camera/view references, and source file/frame/record-position references. Do not convert labels into numeric confidence or visibility.
- [ ] Command output reports the full source record population separately from filtered observation/joint coverage, including incomplete and empty records. A filtered display must not silently redefine the population used for inventory counts.
- [ ] Records with no retained manual observations remain accounted for and traceable to their original positions; filtering must not fabricate identity or choose a different source record automatically.
- [ ] A notebook example compares unfiltered and manual-only coverage through the public package boundary and explains what the counts measure.
- [ ] Public-boundary fixtures cover mixed manual/auto placements, records containing only automatic placements, missing joints, empty/multiple records, stable provenance, and unchanged unfiltered counts across repeated filtering.
- [ ] Document the filtering behavior and report interpretation. Local inspection does not need capture-timestamp work, network access, or credentials and leaves raw inputs unchanged.
