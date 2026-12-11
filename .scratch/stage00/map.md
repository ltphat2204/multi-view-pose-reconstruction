# Stage 00 specification and ticket map

## Notes

- [Published spec](spec.md), [resolved grilling ticket](issues/01-setup.md), and [resolved parent task](issues/02-environment-dataset-setup.md).
- Historical interview state: real data established source facts; implementation was not yet authorized and premature files were removed. Superseded by the user explicit implement-spec request and completed implementation below.
- Source metadata, annotations, camera JSON, and timesync files remain local under data/raw/egoexo4d; provisional survey artifacts under data/processed/stage00.

## Decisions-so-far

- [02 - Stage 00 parent](issues/02-environment-dataset-setup.md) and [canonical spec](spec.md) resolved on `codex/stage00-integration`: all slices and review fixes delivered, 42 fixtures passed, six native video previews and clean-kernel real-data acceptance completed, and all 29 raw hashes unchanged. See [acceptance evidence](../../docs/stage00-acceptance.md) and [review resolution](../../docs/stage00-review-resolution.md).

- Review findings against `20ef2ae` addressed: glossary availability preserved with separate inspection retention, strict duplicate-key source/config JSON parsing, and shared source-path/hash operations. Public regressions and full 42-test suite passed; see [review resolution](../../docs/stage00-review-resolution.md) and refreshed [acceptance evidence](../../docs/stage00-acceptance.md). Parent task 02 and canonical spec are now resolved.

- [08 � Complete research inspection](issues/08-reproduce-research-inspection-workflow.md) resolved: locked fresh `.venv`, 33 fixture tests, offline-guarded fresh kernel, all six native previews, full body/hand counts and independent windows, and 29 raw-file hashes unchanged. Real smoke validated 21 assets with no structural errors. See [acceptance evidence](../../docs/stage00-acceptance.md); generated inventories and executed notebook remain ignored.

- [07 - Reproducible setup inventory](issues/07-validate-reproducible-setup-inventory.md) resolved: offline deterministic complete manifest/validation covers all configured sources, all annotation records and complete time/camera provenance. Suite 32 passed; real 21-asset validation passed; repeated report SHA-256 ba2354071c5160a5326197c345d6d3949e0bdcdb93fc5d4c0d37aa7138527327 and all source hashes unchanged. Ticket 08 retains final notebook/smoke acceptance.

- [05 — Frame context and camera conventions](issues/05-trace-time-and-camera-conventions.md) resolved: exact tutorial capture-row mapping, unavailable final boundary, clock/image-space provenance and static/indexed source cameras; seven fixture tests pass, real first/final frame and Aria metadata demonstrated, five raw checksums unchanged.
- [04 � Inspect every annotation record](issues/04-inspect-all-annotation-records.md) resolved: all-record 17/21/21 access separates 2D and references, preserves source/availability/placement, and supplies offline inventory command plus notebook example. Thirteen fixtures pass; real body records34/101/106 and hand30/95/92 include four empty hand records.

- [03 — Inspect a selected take](issues/03-inspect-selected-take.md) resolved: fixed setup configuration, read-only selected metadata, native RGB frame/camera source access and offline command now work; three public fixture tests pass and both cmu_bike02_4 boundary views decoded at original resolution. Tickets 04 and 05 can extend `pose_reconstruction.dataset.Dataset`.

- User approved both body and hand, original-resolution data under the repo, at least two synchronized camera views, a 20 GiB cap, and allowing separate takes for body and hand.
- User approved Lab22 credential creation and local configuration; secrets remain outside the repository.
- Grilling is complete: the user confirmed the consolidated shared understanding. Implementation then required a separate explicit request; the later implement-spec request authorized the completed work.
- User confirmed all four data-policy questions: the three takes are a setup subset only; preserve incomplete and empty samples; preserve every source annotation record with unresolved identity explicit; retain manual and auto placements with provenance and optional manual-only inspection. See [spec](spec.md#implementation-decisions).
- User confirmed Q5–Q9: freeze setup coverage and retain official source splits; use documented name-based 17/21/21 representations with source references; preserve frames with unavailable capture timestamps; keep original/undistorted image spaces distinct and defer geometry to Stage 01; use the official Lab22 downloader and keep local preparation limited to indexing/validation/documentation.
- User confirmed Q10–Q12: structural errors prevent acceptance while legitimate missing data remains supported; raw sources remain unchanged and local inventories are reproducible offline; completion requires the locked environment, manifest/validator, schema docs, clean-kernel notebook, all-record accounting, fixture tests, and real-subset smoke evidence.
- User confirmed the single public dataset-access/preparation testing boundary. Published the requested template-based spec and [resolved parent task](issues/02-environment-dataset-setup.md); [grilling ticket](issues/01-setup.md) resolved.
- The user approved the six-ticket vertical-slice breakdown and its blocking edges. Published tickets 03–08 with ready-for-agent status. At publication, parent ticket 02 and canonical spec were unchanged and implementation was not authorized; the later implement-spec request authorized the completed work.

## Implementation slices

| Ticket | What it makes verifiable | Blocked by |
| --- | --- | --- |
| [03 — Inspect a selected take](issues/03-inspect-selected-take.md) | Locked environment, selected metadata, original frame, camera source access | None |
| [04 — Inspect every body and hand annotation record](issues/04-inspect-all-annotation-records.md) | Name-based skeletons, all records, missing data, source traceability | 03 |
| [05 — Trace frames to capture time and camera conventions](issues/05-trace-time-and-camera-conventions.md) | Supported/unavailable capture time and camera/image-space provenance | 03 |
| [06 — Compare manual and automatic placement coverage](issues/06-compare-placement-coverage.md) | Manual-only inspection with full population accounting | 04 |
| [07 — Validate and reproduce the complete setup inventory](issues/07-validate-reproducible-setup-inventory.md) | Offline deterministic manifest/inventory and validation diagnostics | 05, 06 |
| [08 — Reproduce the complete research inspection workflow](issues/08-reproduce-research-inspection-workflow.md) | Every selected view, real-data smoke evidence, clean-kernel notebook | 07 |

Every slice includes observable public behavior, a command/notebook demonstration, and relevant tests. No prefactoring is needed for the current scaffold. The historical initial frontier was 03. All six child tickets and parent 02 are now resolved.

- [06 - Placement coverage](issues/06-compare-placement-coverage.md) resolved: manual-only inspection retains every source position and provenance; full inventory remains independent of per-view/skeleton observation counts. Three red-to-green cycles; integration suite 20 passed; real-source counts match source notes and raw hashes unchanged.

## Fog

- No open Stage 00 implementation, review, or acceptance work remains. The canonical spec and parent task 02 are resolved.
- Final experiment subset selection remains later work under the confirmed setup-only scope. The later implement-spec request authorized the completed Stage 00 work.
- Existing local fit/validation/test labels and record-0 survey selection are provisional, not agreed evaluation policies.


