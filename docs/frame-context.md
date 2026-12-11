# Frame context and camera source provenance

Run offline after the official download:

```powershell
python -m pose_reconstruction.inspect_take --take cmu_bike02_4 --frame 0
python -m pose_reconstruction.inspect_take --take cmu_bike02_4 --frame 109
```

The command reads native RGB frames and reports `Dataset.frame_context(take, camera, frame)` separately from `Dataset.camera_metadata(take, camera, frame)`. The [notebook example](../notebooks/02_frame_context.ipynb) uses these same public methods without requiring annotation normalization.

Capture time uses the Aria RGB `*_214-1_capture_timestamp_ns` column, in nanoseconds on that Aria device capture clock. It is not UNIX time or a selected exocentric camera's exposure timestamp. The [official pose tutorial](https://docs.ego-exo4d-data.org/tutorials/pose/) maps zero-based CSV data rows `[timesync_start_idx + 1:timesync_end_idx]` sequentially to take frames starting at zero. Source file, data-row position, exact column, mapping and evidence accompany each mapped value. Decimal source cells are parsed exactly, without float rounding. Empty cells remain unavailable; malformed values or truncated mapped rows raise source-located errors. An absent/ambiguous Aria RGB column is structural, rather than permission to substitute `global_time` or another stream.

The excluded final video frame remains readable; capture time is unavailable with a boundary reason. Frame number and configuration-FPS playback time remain separate. Missing FPS leaves playback time unavailable. No timestamp is extrapolated from FPS. Unknown source row/column/clock at an excluded boundary is represented by null; units describe the timestamp representation, not a supplied value.

Camera metadata is camera-organized: static exocentric matrices and frame-indexed Aria extrinsics. Metadata-only access to source views does not require their videos. `metadata` preserves intrinsics, distortion coefficients, all indexed extrinsics and additional source fields; `extrinsics` identifies the chosen source key and availability. A missing indexed frame is unavailable rather than silently using another frame. Source take identifiers are checked when supplied. Coordinate frame, translation units, transform direction and distortion model remain explicitly unknown for these released fields; shape and plausible values establish none of them.

Original video pixels and undistorted annotation pixels are separate image spaces, as described by the pose tutorial. No overlay or geometric alignment is claimed. Stage 01 must establish calibration conventions and image mapping before numerical geometry, undistortion or reprojection validation. Local access makes no network requests or raw writes.
