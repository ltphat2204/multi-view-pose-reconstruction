# 03: Inspect a selected take

Type: task
Parent: 02 — Stage 00 — Reproducible Environment and Dataset Access
Spec: [Stage 00 — Environment and Dataset Setup](../spec.md)
User stories: 1–5, 7–9, 35, 38, 41–42.

**What to build:** A researcher can install the locked environment, use the fixed setup subset configuration to list takes and inspect their metadata, and read an original-resolution frame with its source camera metadata through the public dataset-access boundary and a command/notebook demonstration.

**Blocked by:** None (can start immediately).

**Status:** ready-for-agent

- [ ] Installation from a fresh shell uses the existing uv/scientific Python toolchain, imports the package, and makes the same project environment available to the notebook kernel.
- [ ] Repository-relative configuration freezes the three take IDs, selected camera pairs, full video frame ranges, release, and setup purpose specified in the canonical spec. Preserve official train labels without creating final experiment roles.
- [ ] The public dataset-access boundary lists selected takes and exposes their take/capture metadata and selected camera/video references. Do not require unselected videos merely because other views appear in source metadata.
- [ ] A researcher can request an individual frame from a selected video, including a valid boundary frame, without decoding an entire video into RAM. Preserve the original resolution and document the returned image representation.
- [ ] Source camera metadata remains accessible with its take/camera/frame references. Preserve original fields without treating matrix shape as verified geometry or inventing a capture timestamp.
- [ ] The command/notebook demonstration uses package behavior to inspect at least one selected real take, its selected views, metadata, and an original frame without an annotation overlay.
- [ ] Public-boundary fixtures verify metadata selection, frame retrieval, source references, and useful errors for unknown selections, missing selected assets, and out-of-range frames. Do not test private helper-call order.
- [ ] Data access and the demonstration work locally without network access or download credentials and do not modify raw inputs.
- [ ] User-facing setup instructions explain the environment and official Lab22 download prerequisite, original-resolution selection, 20 GiB cap, and external credential storage. Do not introduce a custom downloader.
