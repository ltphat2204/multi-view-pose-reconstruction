# Stage 00 — Reproducible Environment and Dataset Access

Type: task
Status: resolved

Spec: [Stage 00 — Environment and Dataset Setup](../spec.md)

## Scope

Implement the agreed setup-only dataset-access and local preparation/validation workflow against the already downloaded three-take, six-video EgoPose subset. Preserve every annotation record and its provenance, explicitly represent unavailable data, and provide reproducible offline inventories and notebook evidence. Downloading remains the official Lab22 CLI's responsibility; geometry and final experiment split design are outside this task.

The linked spec is the authoritative requirement and acceptance source. It includes the fixed take/camera/frame coverage, extensive user stories, data contracts, failure behavior, and testing decisions.

## Validation

Use the user-confirmed public dataset-access/preparation boundary. Small fixtures test observable records, manifests, diagnostics, and raw-data preservation; a separate real-subset smoke check and clean-kernel notebook provide integration evidence. Follow all completion requirements in the spec.

## Comments

- Published through the user-invoked to-spec skill after the completed grilling session. All twelve design decisions and the proposed testing boundary were explicitly confirmed.
- Ready-for-agent indicates specification readiness. No implementation is authorized by this publication; wait for a separate explicit implementation request.


## Answer

Resolved on `codex/stage00-integration` after tickets 03–08 and the review fixes were integrated. The read-only public dataset-access/preparation workflow now preserves all annotation records, name-based 17/21/21 skeletons, source availability and separate inspection retention, placement provenance, separate 2D/reference access, explicit synchronization boundaries, camera/image-space provenance, and deterministic offline validation/inventories. Duplicate JSON keys fail with source diagnostics.

Acceptance passed: 42 public-boundary fixtures; locked fresh environment; real smoke with 21 required assets, three takes and zero structural errors; five clean-kernel notebook cells and six native-resolution video previews; all 29 raw-file hashes unchanged. The fixed setup subset remains below the 20 GiB cap. Geometry and final experiment split design remain later work. See [acceptance evidence](../../../docs/stage00-acceptance.md) and [review resolution](../../../docs/stage00-review-resolution.md). Original approved requirements and historical comments remain preserved above.
