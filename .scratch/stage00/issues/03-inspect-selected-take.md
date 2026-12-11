# 03: Inspect a selected take

Type: task
Parent: 02 — Stage 00 — Reproducible Environment and Dataset Access
Spec: [Stage 00 — Environment and Dataset Setup](../spec.md)
User stories: 1–5, 7–9, 35, 38, 41–42.

**What to build:** A researcher can install the locked environment, use the fixed setup subset configuration to list takes and inspect their metadata, and read an original-resolution frame with its source camera metadata through the public dataset-access boundary and a command/notebook demonstration.

**Blocked by:** None (can start immediately).

**Status:** resolved

- [x] Installation from a fresh shell uses the existing uv/scientific Python toolchain, imports the package, and makes the same project environment available to the notebook kernel.
- [x] Repository-relative configuration freezes the three take IDs, selected camera pairs, full video frame ranges, release, and setup purpose specified in the canonical spec. Preserve official train labels without creating final experiment roles.
- [x] The public dataset-access boundary lists selected takes and exposes their take/capture metadata and selected camera/video references. Do not require unselected videos merely because other views appear in source metadata.
- [x] A researcher can request an individual frame from a selected video, including a valid boundary frame, without decoding an entire video into RAM. Preserve the original resolution and document the returned image representation.
- [x] Source camera metadata remains accessible with its take/camera/frame references. Preserve original fields without treating matrix shape as verified geometry or inventing a capture timestamp.
- [x] The command/notebook demonstration uses package behavior to inspect at least one selected real take, its selected views, metadata, and an original frame without an annotation overlay.
- [x] Public-boundary fixtures verify metadata selection, frame retrieval, source references, and useful errors for unknown selections, missing selected assets, and out-of-range frames. Do not test private helper-call order.
- [x] Data access and the demonstration work locally without network access or download credentials and do not modify raw inputs.
- [x] User-facing setup instructions explain the environment and official Lab22 download prerequisite, original-resolution selection, 20 GiB cap, and external credential storage. Do not introduce a custom downloader.



## Answer

Implemented `pose_reconstruction.dataset.Dataset` with the fixed `configs/stage00.json` setup selection, selected take/capture metadata and source video references, bounded native-size single-frame RGB access, and unchanged source camera fields with take/camera/frame provenance. Unselected video assets are not required. `python -m pose_reconstruction.inspect_take` demonstrates the public boundary offline; README documents environment/kernel setup and the official download prerequisite, external credentials and 20 GiB/native-resolution selection.

Evidence (2026-12-11, Windows/Python 3.12.16):

- Confirmed branch based on integration `1fa6a1a`; merged current integration tip before completion (already up to date).
- Fresh worktree `uv sync --locked` installed successfully; dependency declaration and lockfile unchanged. Fresh shell package import resolved this checkout's source using its `.venv`. `ipykernel install` to a temporary test prefix succeeded with the same interpreter; README gives user-kernel registration command.
- Public-boundary red→green cycles: selected take metadata initially failed for missing module, frame access initially failed for missing public method, camera source access initially failed for missing public method. Final `python -m pytest -q`: **3 passed**. Fixtures exercise real local JSON and a three-frame MJPG video, final boundary access, unknown take/camera, out-of-range frame, missing selected video/camera asset, and source preservation.
- Real command with `--take cmu_bike02_4 --frame 109` read cam01 and cam03 and reported RGB shapes `[2160, 3840, 3]`; camera source fields remained accessible. No overlay or capture timestamp was invented.
- Streaming SHA256 before/after public access matched for `takes.json`, both selected real videos and camera JSON (four assets). No raw writes, network or credentials are used by the boundary/command.

The command demonstration completes this slice; the all-view clean-kernel notebook and full inventory remain tickets 07–08. Timestamp and camera convention interpretation remain ticket 05.
