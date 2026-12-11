# 08: Reproduce the complete research inspection workflow

Type: task
Parent: 02 — Stage 00 — Reproducible Environment and Dataset Access
Spec: [Stage 00 — Environment and Dataset Setup](../spec.md)
User stories: 1–2, 8–11, 36, 39–40, 43–48; completes the spec's combined acceptance evidence.

**What to build:** A researcher can follow the documented workflow from a fresh project environment, validate the entire setup subset offline, run a real-data smoke check covering every selected view, and execute the research notebook from a clean kernel to obtain reviewable Stage 00 evidence.

**Blocked by:** 07 — Validate and reproduce the complete setup inventory.

**Status:** resolved

- [x] Fresh-shell locked-environment installation and package import succeed, and the research notebook uses that same project environment.
- [x] The real-subset smoke workflow exercises the existing public dataset-access/preparation boundary, validates the fixed setup selection, and reads at least one sample from each of the six original-resolution selected videos.
- [x] Body and hand annotation access is demonstrated for every selected take, including non-overlapping annotation windows, with full record inventories and separate sampled-display counts.
- [x] The notebook runs from a clean kernel without network access or download credentials, imports reusable package behavior, and reports take/camera metadata, joint availability, manual/auto coverage, source traceability, timestamp limitations, and image-space distinctions.
- [x] The smoke workflow provides an actionable failing result if a required selected asset cannot be read; unavailable optional fields or supported boundary timestamps are represented explicitly rather than silently skipped or fabricated.
- [x] Reviewable acceptance evidence distinguishes actual successful checks, structural errors, and known source limitations. Do not claim that record-0 exploratory artifacts or provisional local experiment labels satisfy the accepted manifest contract.
- [x] The combined fixture suite exercises observable contracts at the agreed public boundary; licensed videos are required only for the separately documented real-subset checks. Avoid a new independent implementation or testing seam.
- [x] Verify bounded single-frame access without loading a complete video into RAM and unchanged raw source contents after preparation, smoke checks, and notebook execution.
- [x] Documentation gives the reproducible local workflow, official CLI download prerequisite, setup manifest/schema interpretation, supported missing-data behavior, and limitations. Keep downloading separate from ordinary offline inspection.
- [x] Completion satisfies the canonical spec without adding detector inference, association, geometry validation, reconstruction, experiment split design, or custom download behavior. Do not close or modify the parent issue as part of this ticket.


## Answer

Completed the combined workflow through public `prepare(..., smoke=True)` / `python -m pose_reconstruction.prepare --smoke` and `Dataset` APIs. The clean research notebook imports package behavior and preserves full-record accounting separately from one displayed annotation record per kind/take and six native video previews. `scripts/execute_stage00.py` starts the current `.venv` fresh kernel, excludes inherited credential environment variables, verifies the application network guard and compares full raw-tree streaming hashes.

Validation: fresh-shell locked installation; red-to-green inspection contract; final fixture suite **33 passed**; independent real smoke command exit 0 with **21 assets, three takes, zero errors**; exact final notebook **five code cells, six PNG previews, no errors**; **all 29 raw files unchanged**, local raw bytes **418,356,367**. Actual six video arrays are 2160�3840�3 / 24,883,200 bytes each, processed sequentially. Body records **34/101/106**, hand **30/95/92**, including four empty hand records and independent GeorgiaTech windows. Final boundaries **109/478/1036** remain readable with unavailable capture timestamps. Placement, identity, availability and image-space distinctions remain explicit; no overlays or geometry claims.

See [reviewable acceptance evidence](../../../docs/stage00-acceptance.md) and [reproducible workflow](../../../docs/setup-preparation.md#complete-research-notebook-and-real-subset-smoke-check). Generated full reports, hashes and executed notebook stay ignored in the source repository `data/processed/stage00`; no licensed data or figures are committed. The parent ticket and canonical spec remain unchanged.
