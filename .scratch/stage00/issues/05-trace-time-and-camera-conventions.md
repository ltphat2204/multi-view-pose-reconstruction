# 05: Trace frames to capture time and camera conventions

Type: task
Parent: 02 — Stage 00 — Reproducible Environment and Dataset Access
Spec: [Stage 00 — Environment and Dataset Setup](../spec.md)
User stories: 24–30, 43, 46.

**What to build:** A researcher can inspect the capture timestamp and camera convention evidence associated with a selected frame, distinguish unavailable capture time from video-relative time, and understand image-space limitations through public access, command output, and a notebook example.

**Blocked by:** 03 — Inspect a selected take.

**Status:** resolved

- [x] Public frame context keeps frame number, video-relative time, and capture timestamp distinct, with timestamp units, reference clock, mapping convention, availability, and an unavailable reason where applicable.
- [x] Apply the canonical spec's documented mapping from the row after the take's synchronization start to before its synchronization end boundary. Preserve source capture-row references and do not extend that mapping without evidence.
- [x] The final valid video boundary frame remains readable with capture time explicitly unavailable. Do not fabricate physical capture time from frame/FPS or substitute another clock without provenance.
- [x] Camera access preserves source intrinsics, extrinsics, distortion parameters, coordinate conventions, and source references. Represent unknown units or transform direction as unknown rather than inferring them from matrix shape.
- [x] Handle the released camera-organized metadata, including static exocentric parameters and frame-indexed Aria extrinsics when such source entries are exposed. Do not require downloading additional unselected camera videos.
- [x] Command/notebook inspection explains original video image space and the separate undistorted annotation image space. Do not claim geometric alignment or provide unvalidated overlays as correctness evidence.
- [x] Public-boundary fixtures exercise mapped timestamps, unavailable capture time, the final boundary, camera source references, static/frame-indexed metadata, and explicit unknown conventions. Structural source errors have actionable diagnostics.
- [x] A selected real frame demonstrates time and camera provenance without depending on annotation normalization or placement filtering; tickets 04 and 06 are not blockers.
- [x] Document timestamp and camera limitations and the Stage 01 handoff. Keep execution offline and raw inputs unchanged; numerical geometry, undistortion, and reprojection validation are out of scope.


## Answer

Implemented Dataset.frame_context with exact tutorial rows [timesync_start_idx + 1:timesync_end_idx], integral Aria RGB capture nanoseconds, source CSV data-row/column references, clock/mapping evidence and explicit unavailable reasons. Playback time and original-video/undistorted-annotation image spaces remain separate. Camera access preserves source fields and exposes static/frame-indexed extrinsics with source keys and unknown geometry conventions; metadata-only Aria access requires no Aria video.

Evidence (2026-12-11): integration 4f7cf0a confirmed ancestor before claim. Public-boundary frame-context and camera red/green cycles; final fixture suite: 7 passed. Cases include mapped/final/empty timestamps, malformed/truncated synchronization, conflicting camera identities, static/indexed entries and prior native frame access. Tests used this checkout's src on PYTHONPATH with the existing locked Python 3.12 environment; dependency files unchanged.

Real offline inspect_take frame 0 read both cmu_bike02_4 views at [2160,3840,3], mapping CSV data row 16901 to 1571624561362 ns on aria01 capture clock. Frame 109 decoded at native size with unavailable capture time. Aria source key aria01.camera_extrinsics.0 was available without its video. Streaming SHA256 before/after matched five raw assets (takes/captures metadata, timesync, camera JSON and cam01 video). No annotations, network or credentials needed.

[Schema/limitations and commands](../../../docs/frame-context.md) and [public-method notebook example](../../../notebooks/02_frame_context.ipynb) document image-space uncertainty and Stage 01 handoff. Full clean-kernel all-take workflow remains ticket 08.
