# 08: Reproduce the complete research inspection workflow

Type: task
Parent: 02 — Stage 00 — Reproducible Environment and Dataset Access
Spec: [Stage 00 — Environment and Dataset Setup](../spec.md)
User stories: 1–2, 8–11, 36, 39–40, 43–48; completes the spec's combined acceptance evidence.

**What to build:** A researcher can follow the documented workflow from a fresh project environment, validate the entire setup subset offline, run a real-data smoke check covering every selected view, and execute the research notebook from a clean kernel to obtain reviewable Stage 00 evidence.

**Blocked by:** 07 — Validate and reproduce the complete setup inventory.

**Status:** ready-for-agent

- [ ] Fresh-shell locked-environment installation and package import succeed, and the research notebook uses that same project environment.
- [ ] The real-subset smoke workflow exercises the existing public dataset-access/preparation boundary, validates the fixed setup selection, and reads at least one sample from each of the six original-resolution selected videos.
- [ ] Body and hand annotation access is demonstrated for every selected take, including non-overlapping annotation windows, with full record inventories and separate sampled-display counts.
- [ ] The notebook runs from a clean kernel without network access or download credentials, imports reusable package behavior, and reports take/camera metadata, joint availability, manual/auto coverage, source traceability, timestamp limitations, and image-space distinctions.
- [ ] The smoke workflow provides an actionable failing result if a required selected asset cannot be read; unavailable optional fields or supported boundary timestamps are represented explicitly rather than silently skipped or fabricated.
- [ ] Reviewable acceptance evidence distinguishes actual successful checks, structural errors, and known source limitations. Do not claim that record-0 exploratory artifacts or provisional local experiment labels satisfy the accepted manifest contract.
- [ ] The combined fixture suite exercises observable contracts at the agreed public boundary; licensed videos are required only for the separately documented real-subset checks. Avoid a new independent implementation or testing seam.
- [ ] Verify bounded single-frame access without loading a complete video into RAM and unchanged raw source contents after preparation, smoke checks, and notebook execution.
- [ ] Documentation gives the reproducible local workflow, official CLI download prerequisite, setup manifest/schema interpretation, supported missing-data behavior, and limitations. Keep downloading separate from ordinary offline inspection.
- [ ] Completion satisfies the canonical spec without adding detector inference, association, geometry validation, reconstruction, experiment split design, or custom download behavior. Do not close or modify the parent issue as part of this ticket.
