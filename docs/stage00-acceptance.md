# Stage 00 acceptance evidence

Checked 2026-12-11 against the fixed `configs/stage00.json` setup selection. This
is local setup evidence, not an experiment split or geometry validation.

## Locked environment and fixture boundary

A fresh PowerShell invocation of `C:\Users\phat\.local\bin\uv.exe sync --locked`
created the ticket checkout's `.venv` with Python 3.12.16 and installed the locked
package. The final combined fixture suite passed: **33 tests**. The new inspection
contract was first red (`prepare` rejected `smoke=True`), then green with native
shape/byte count and full-versus-sampled record accounting. The command fixture
also verifies `--smoke` succeeds and exits 1 with the missing video source named
after a selected video is removed. No licensed files are required for these tests.

## Complete real-source preparation and smoke

The package from `codex/stage00-08` was run with the original checkout explicitly
selected as source repository (no copied or linked raw data):

```powershell
.venv\Scripts\python.exe -m pose_reconstruction.prepare --repository D:\learning\multi-view-pose-reconstruction --config C:\Users\phat\.codex\worktrees\stage00-08\multi-view-pose-reconstruction\configs\stage00.json --smoke --output data/processed/stage00/smoke-inventory.json
.venv\Scripts\python.exe scripts/execute_stage00.py --repository D:\learning\multi-view-pose-reconstruction
```

Preparation exited 0: **valid, 21 required assets, three takes, zero structural
errors**. Local raw size was **418,356,367 bytes**, below 20 GiB. All six selected
videos yielded RGB arrays of shape **2160×3840×3**, **24,883,200 bytes** each:
cmu_bike02_4 cam01/cam03, cmu_bike08_5 cam01/cam02, and
georgiatech_covid_14_7 cam03/cam04. Preparation also decoded each final selected
frame. Reads seek and return one frame, release the decoder, and discard each
image before the next. The notebook renders one scaled preview at a time without
overlays. Codec/plot buffers add working memory; no whole sequence is retained,
and no maximum RSS measurement is claimed.

| Take | Body frames / records / window | Hand frames / records / window | Empty records |
| --- | --- | --- | --- |
| cmu_bike02_4 | 34 / 34 / 0–105 | 28 / 30 / 0–90 | 0 |
| cmu_bike08_5 | 97 / 101 / 124–424 | 88 / 95 / 109–409 | 4 hand |
| georgiatech_covid_14_7 | 100 / 106 / 624–924 | 90 / 92 / 64–361 | 0 |

The six displayed annotation samples are one record per kind/take, distinct from
**241 body** and **217 hand** source records. GeorgiaTech windows remain disjoint.
Body placement totals are **17,320 observations: 10,644 manual, 6,676 auto**;
hand totals are **27,440: 17,061 manual, 10,379 auto**. No unknown placement labels
were observed. Manual-only retained totals equal the manual counts, while source
record counts remain unchanged. Counts are observations/records, not people.

## Clean kernel, offline guard and immutable raw sources

The execution runner launches a fresh kernel with its own `.venv\Scripts\python.exe`;
the notebook asserts the kernel prefix matches the imported package checkout.
All five code cells completed from a clean kernel. Six explicit PNG preview
outputs make native-video sampling reviewable in the executed notebook. The
committed notebook has no execution counts or outputs.

The runner supplies a minimal environment allowlist, without download credential
variables. Notebook/preparation code does not read external downloader settings.
The notebook denies Python socket connect/connect_ex/create_connection/getaddrinfo
after startup and asserts a connection probe is rejected before making a request.
Jupyter's ZMQ kernel communication remains available. This is an application guard,
not an OS network sandbox or a statement that user credential files were removed.

Streaming SHA-256 of **all 29 raw files** before and after preparation, smoke and
notebook execution matched. Generated evidence is ignored under the source
checkout's `data/processed/stage00`: `execution-evidence.json` contains those
hashes and kernel evidence, `research-inspection.json` the full report,
`smoke-inventory.json` the command report, and `research-executed.ipynb` the clean
execution with previews. Licensed raw data and these generated files are not
committed.

## Supported limitations remain visible

Final frames 109, 478 and 1036 remain readable with capture timestamps explicitly
unavailable at the documented synchronization boundary. Playback time is separate;
no capture time is extrapolated. Name-based 17/21/21 skeletons retain every source
record and location, incomplete/empty cases, optional identity/confidence/visibility
as unavailable, separate 2D inputs and 3D reference data, and manual/auto placement
provenance. Original video pixels and undistorted annotation pixels remain distinct.
Camera matrices are preserved with unknown conventions; no overlays or numerical
calibration claims are made. Validation inspects selected video boundaries, not
every encoded frame. Final split design, detectors, association and reconstruction
remain later work.

## Review fix acceptance rerun

On 2026-12-11, `codex/stage00-review` installed its own locked Python 3.12.16 environment and passed **42 fixtures**. The availability and duplicate-key regressions were first observed failing, then passed after implementation. Source `available` now remains true for supplied filtered observations, while the separate 2D `retained` flag selects inspection coordinates. All file-based JSON inputs reject duplicate keys with source/key diagnostics. See [review resolution](stage00-review-resolution.md).

The same preparation/smoke and exact notebook runner commands above were repeated with the review checkout and its own interpreter/configuration. Smoke again passed with **21 assets, three takes and no errors**. All **five code cells** completed without errors and produced **six PNG previews**; the notebook now displays `retained` beside source availability. `smoke-inventory.json` and `research-inspection.json` are identical. All **29 raw hashes** match both the prior acceptance baseline and the final execution evidence. The runner again reported its offline guard and credential allowlist. Refreshed generated reports, executed notebook and execution evidence remain ignored in the original source repository's processed area.
