# 05: Trace frames to capture time and camera conventions

Type: task
Parent: 02 — Stage 00 — Reproducible Environment and Dataset Access
Spec: [Stage 00 — Environment and Dataset Setup](../spec.md)
User stories: 24–30, 43, 46.

**What to build:** A researcher can inspect the capture timestamp and camera convention evidence associated with a selected frame, distinguish unavailable capture time from video-relative time, and understand image-space limitations through public access, command output, and a notebook example.

**Blocked by:** 03 — Inspect a selected take.

**Status:** ready-for-agent

- [ ] Public frame context keeps frame number, video-relative time, and capture timestamp distinct, with timestamp units, reference clock, mapping convention, availability, and an unavailable reason where applicable.
- [ ] Apply the canonical spec's documented mapping from the row after the take's synchronization start to before its synchronization end boundary. Preserve source capture-row references and do not extend that mapping without evidence.
- [ ] The final valid video boundary frame remains readable with capture time explicitly unavailable. Do not fabricate physical capture time from frame/FPS or substitute another clock without provenance.
- [ ] Camera access preserves source intrinsics, extrinsics, distortion parameters, coordinate conventions, and source references. Represent unknown units or transform direction as unknown rather than inferring them from matrix shape.
- [ ] Handle the released camera-organized metadata, including static exocentric parameters and frame-indexed Aria extrinsics when such source entries are exposed. Do not require downloading additional unselected camera videos.
- [ ] Command/notebook inspection explains original video image space and the separate undistorted annotation image space. Do not claim geometric alignment or provide unvalidated overlays as correctness evidence.
- [ ] Public-boundary fixtures exercise mapped timestamps, unavailable capture time, the final boundary, camera source references, static/frame-indexed metadata, and explicit unknown conventions. Structural source errors have actionable diagnostics.
- [ ] A selected real frame demonstrates time and camera provenance without depending on annotation normalization or placement filtering; tickets 04 and 06 are not blockers.
- [ ] Document timestamp and camera limitations and the Stage 01 handoff. Keep execution offline and raw inputs unchanged; numerical geometry, undistortion, and reprojection validation are out of scope.
