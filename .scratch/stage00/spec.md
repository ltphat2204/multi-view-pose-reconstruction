# Stage 00 — Environment and Dataset Setup

Type: spec
Status: resolved

## Problem Statement

As a researcher beginning multi-view body and hand pose reconstruction, I need trustworthy, reproducible access to real Ego-Exo4D/EgoPose data before working on geometry or detectors. The repository currently provides a Python package scaffold, a scientific/Jupyter environment, and an initial notebook, but no dataset loader or validation workflow.

The downloaded data contains incomplete skeletons, empty and multiple annotation records, absent identity/confidence/visibility fields, different video and annotation image spaces, and a timestamp boundary that cannot be treated as an ordinary mapped frame. An implementation that silently selects the first record, equates missing joints with occlusion, or overlays incompatible pixel coordinates could appear to work while misrepresenting the observations.

I need Stage 00 to make those distinctions explicit and demonstrate correct data access. The small downloaded subset must not be mistaken for a final benchmark or experiment split.

## Solution

Build a read-only dataset-access and local preparation/validation workflow around a fixed, original-resolution setup subset: three takes, two synchronized exocentric videos per take, and the relevant body/hand annotations, camera metadata, and synchronization files. Keep all data inside the repository's designated local data area, under the approved 20 GiB download cap. The official Lab22 CLI remains responsible for downloading.

Expose every annotation record through a documented, name-based skeleton representation with traceable source references and explicit availability. Keep annotation input separate from 3D ground truth, manual/auto placement provenance separate from confidence, capture timestamps separate from video-relative time, and original video image space separate from undistorted annotation image space.

Provide a reproducible offline inventory and setup manifest, schema documentation, a clean-kernel exploration notebook, fixture tests at the public dataset-access/preparation boundary, and a smoke check using the downloaded subset. Numerical camera geometry and reconstruction remain later-stage work.

## User Stories

1. As a researcher, I want to install the locked project environment from a fresh shell, so that I can reproduce data inspection without relying on a previously configured session.
2. As a researcher, I want the notebook kernel to use the project environment and import the package, so that notebook results exercise the same data-access behavior as command-line work.
3. As a researcher, I want a fixed setup subset with explicit take, camera, and frame selections, so that repeated inspections use the same source population.
4. As a researcher, I want original dataset release and split labels preserved, so that a setup selection is not presented as a newly established evaluation split.
5. As a researcher, I want to list selected takes and inspect their capture metadata, so that I can identify which recordings produced the observations.
6. As a researcher, I want source versions and checksums available in the setup manifest, so that I can establish which source files an inventory describes.
7. As a researcher, I want at least two synchronized exocentric videos for each selected take, so that the setup remains suitable for later multi-view work.
8. As a researcher, I want to read an individual original-resolution video frame without loading an entire video into RAM, so that local exploration remains practical.
9. As a researcher, I want access to the camera metadata associated with a selected take and frame, so that later geometry work can use the correct source calibration.
10. As a researcher, I want to inspect body annotations for every selected take, so that I can understand body-joint availability before choosing reconstruction methods.
11. As a researcher, I want to inspect left- and right-hand annotations separately, so that anatomical sides remain explicit throughout later processing.
12. As a researcher, I want documented name-based representations of 17 body joints and 21 joints per hand, so that source JSON insertion order cannot change the meaning of an array index.
13. As a researcher, I want every annotation record preserved, so that additional source records are not silently lost when a frame contains several entries.
14. As a researcher, I want original record fields and source file/frame/record-position references retained, so that I can trace normalized values back to the source.
15. As a researcher, I want unresolved person and track identity labelled as unavailable, so that source record positions are not mistaken for persistent identities.
16. As a researcher, I want incomplete skeletons and absent joints preserved with explicit joint availability, so that supported missing data is not silently filled or dropped.
17. As a researcher, I want empty annotation records represented in the inventory, so that coverage statistics account for the full source population.
18. As a researcher, I want missing observations distinguished from visibility and confidence, so that an absent joint is not automatically called occluded or low-confidence.
19. As a researcher, I want manual and automatic placement labels retained, so that I can inspect their provenance without inventing confidence values.
20. As a researcher, I want an explicit manual-only inspection option, so that I can compare manual coverage with the full annotation inventory.
21. As a researcher, I want filtered and unfiltered population counts reported separately, so that filtering cannot make data coverage appear better than it is.
22. As a researcher, I want 2D annotation input and reference 3D ground truth exposed separately, so that later reconstruction inputs do not accidentally include evaluation references.
23. As a researcher, I want body and hand inspection to support different annotation windows, so that a take remains useful when those windows do not overlap.
24. As a researcher, I want frame numbers, video-relative times, and capture timestamps kept distinct, so that equal indices or frame rates do not become unsupported synchronization claims.
25. As a researcher, I want capture timestamps documented with units, reference clock, mapping convention, and source evidence, so that later association can interpret them correctly.
26. As a researcher, I want frames with unavailable capture timestamps to remain accessible with an explicit reason, so that a mapping boundary does not silently remove a valid video frame.
27. As a researcher, I want the documented final timestamp boundary handled explicitly, so that a physical timestamp is not fabricated by extending a mapping or dividing a frame number by FPS.
28. As a researcher, I want original video pixels and undistorted annotation pixels labelled as distinct image spaces, so that inspection does not imply an unvalidated geometric alignment.
29. As a researcher, I want source camera matrices, distortion parameters, coordinate conventions, and their provenance preserved, so that later geometry validation can investigate uncertainty without losing source information.
30. As a researcher, I want unknown units or transform conventions documented as unknown, so that matrix dimensions or plausible-looking values are not treated as proof.
31. As a researcher, I want missing required selected assets to prevent setup validation from passing, so that a partially downloaded subset is not reported as complete.
32. As a researcher, I want malformed annotations, conflicting identifiers, and unexpected joint names reported with source locations, so that I can diagnose structural problems without silent repairs.
33. As a researcher, I want legitimate missing joints, empty records, absent optional fields, and unavailable capture timestamps accepted with explicit status, so that ordinary source limitations are not confused with structural corruption.
34. As a researcher, I want validation to report inspected assets, record counts, limitations, and structural errors, so that partial inspection cannot be mistaken for complete success.
35. As a researcher, I want unselected camera videos excluded from required-asset checks, so that annotation references to additional views do not force unnecessary downloads.
36. As a researcher, I want raw files to remain unchanged during preparation, testing, and notebook execution, so that later results can be traced to the original dataset.
37. As a researcher, I want generated inventories separated from raw data, so that source files and derived results have clear roles.
38. As a researcher, I want repository-relative configuration and manifest references, so that another checkout can use the workflow without editing machine-specific paths in project logic.
39. As a researcher, I want one documented local preparation command to reproduce the same inventory from the same inputs, so that data preparation is repeatable.
40. As a researcher, I want local preparation and notebook inspection to work without network access or credentials after downloading, so that access-token availability does not control ordinary research work.
41. As a researcher, I want official Lab22 download instructions and credentials kept outside project logic and source control, so that downloading stays understandable without introducing a custom download manager or exposing secrets.
42. As a researcher, I want the native-resolution download selection to stay within the approved 20 GiB cap, so that setup remains bounded and practical on my machine.
43. As a researcher, I want schema documentation covering skeleton convention, provenance, missing data, timestamps, image spaces, and limitations, so that later-stage code can consume data intentionally.
44. As a researcher, I want a notebook that executes from a clean kernel and samples all six selected videos plus body and hand data for every take, so that Stage 00 has reviewable real-data evidence.
45. As a researcher, I want full inventory counts even when notebook displays are sampled, so that a few displayed frames do not misrepresent the source population.
46. As a maintainer, I want small fixture tests against observable dataset-access and preparation behavior, so that malformed data and edge cases can be checked without downloading licensed videos in routine tests.
47. As a maintainer, I want a separate smoke check against the downloaded setup subset, so that fixture success is supported by evidence that real assets can be read.
48. As a researcher, I want Stage 00 to stop at data access and inspection, so that detector errors, geometry assumptions, reconstruction methods, and final benchmark design do not obscure setup correctness.

## Implementation Decisions

- Extend the existing Python package scaffold with a read-only dataset-access component and a public preparation/validation entry point. The notebook imports package behavior instead of carrying a parallel loader implementation.
- Use the existing scientific Python, uv, Jupyter, and pytest toolchain. Keep the project dependency declaration and lockfile authoritative and use the same environment for package imports and notebook execution.
- Freeze the setup subset described in Further Notes: exact take IDs, selected cameras, full selected video frame ranges, native resolution, dataset release, and official source split labels. Its purpose is setup; final experiment roles and split design remain deferred.
- Retain relevant take/capture metadata, selected videos, body/hand annotation records, camera-pose metadata, and capture synchronization information. Additional views mentioned in annotations do not require additional videos unless selected explicitly.
- Provide take listing and metadata retrieval, single-frame access, camera metadata access, annotation-record access, and synchronization availability through the public dataset-access boundary. Read frames without decoding an entire video into memory.
- Normalize skeleton representation by joint name into a documented ordering of 17 body, 21 left-hand, and 21 right-hand joints. Preserve anatomical side, camera/view references, original fields, and source record provenance. Do not assume source ordering matches a detector convention.
- Preserve every annotation record and its source position. Do not default to the first or most complete record, and do not interpret the position or number of records as person or track identity.
- Preserve incomplete samples, empty records, and absent joints with explicit joint availability. Do not interpolate, silently omit records from inventory counts, or infer occlusion/confidence from absence.
- Retain manual and automatic placement provenance and provide explicit manual-only inspection. Report filtered coverage separately from the full source inventory. Do not manufacture confidence values from placement labels.
- Keep 2D annotation input separate from 3D reference access. Ground truth remains available for inspection and later evaluation, not reconstruction input for the same sample.
- Treat frame number, video-relative time, and capture timestamp as distinct data. Capture time carries availability, reason when unavailable, units, reference clock, mapping convention, and source evidence.
- Follow the documented pose tutorial's take-to-capture mapping starting one row after the take's synchronization start index and stopping before its synchronization end boundary. Do not extend it without evidence. The excluded final boundary frame remains accessible with unavailable capture time; do not infer physical capture time from frame/FPS.
- Preserve camera matrices, distortion parameters, coordinate frame, units, and transform conventions with provenance and explicit uncertainty. Shape alone does not establish matrix direction or distortion model.
- Label original video image space separately from undistorted annotation image space. No unvalidated overlay becomes setup correctness evidence. Numerical calibration, undistortion, and reprojection checks remain Stage 01 work.
- Validation fails for missing required selected assets, malformed annotations, conflicting identifiers, and unexpected joint names. Diagnostics identify affected sources and reasons; partial inspection is not complete success. Supported missing joints, empty records, absent optional fields, and unavailable capture timestamps remain explicit supported cases.
- Keep raw source files unchanged and generated inventories in the repository's processed-data area. Use repository-relative configuration and references, without hard-coded machine-specific paths. Keep licensed source data, generated outputs, and credentials out of commits.
- Produce a deterministic setup manifest and inventory from the same local sources and configuration. Include dataset/release identity, setup purpose, original split labels, relative asset references, source versions/checksums, selected cameras, frame ranges, selection/filter settings, record provenance, and clear distinctions between source and derived fields.
- Keep local preparation, real-subset inspection, and notebook execution offline and credential-free once data is present. Downloading remains a separate official Lab22 CLI operation, with original-resolution data inside the repository and the approved 20 GiB cap. Do not add custom download scheduling, automatic subset expansion, or experiment selection.
- Document setup, official downloading, the local preparation command, the source schema, provenance, and limitations. The exploration notebook samples each selected video and both skeleton types per take while reporting full record inventories and manual/auto coverage.

## Testing Decisions

- The user explicitly confirmed one primary dataset-access/preparation boundary. Exercise its public loader behavior and preparation/validation command; avoid tests tied to private parsers, helper-call order, class structure, or implementation-specific mocking seams.
- A good test supplies a small controlled local dataset and checks externally visible returned records, source provenance, generated manifests/inventories, diagnostics, pass/fail behavior, and unchanged raw inputs. Expected results must represent domain behavior, not mirror the implementation's algorithm.
- Test the dataset-access and preparation/validation components together through that boundary. Prefer the highest observable boundary that proves each requirement instead of creating separate test suites for every helper.
- Fixtures cover name-based joint ordering despite reordered source keys; body and anatomical left/right hand separation; incomplete skeletons; empty and multiple records; unavailable optional fields; and separate annotation-input/reference access.
- Fixtures also cover manual/auto provenance, explicit manual-only filtering, and filtered counts that leave unfiltered record accounting intact. No source record may disappear because it is empty, incomplete, or inconvenient for display.
- Fixtures cover known and unavailable capture timestamps, especially the final boundary; distinguish frame number and video-relative time from capture time; and verify that image-space and convention provenance remain explicit without asserting geometric correctness.
- Negative fixtures cover missing required selected assets, malformed annotations, conflicting identifiers, and unexpected joint names. Check actionable source references and a failing validation result, without silently repairing the inputs. Unselected videos are not required assets.
- Check that the same local inputs/configuration reproduce the same inventory and source identities, that preparation does not require network access or credentials, and that preparation/tests do not modify raw inputs.
- A separate real-subset smoke check exercises the same boundary against the three downloaded takes, reads a sample from each of six videos, accesses body and hand annotations for every take, and verifies full record accounting. Keep licensed assets outside routine fixture requirements.
- Execute the research notebook from a clean project kernel as end-to-end acceptance evidence. It must import the package, inspect the selected data, distinguish sampled displays from full populations, and report metadata, availability, placement coverage, and synchronization limitations.
- Completion also requires installing the locked environment and importing the package from a fresh shell. Verify bounded single-frame access without loading complete video sequences into RAM, and unchanged raw files after the workflow.
- Prior art: the repository currently has only the package scaffold, dependency configuration including pytest, and an initial import notebook. There is no existing dataset loader, validator, dataset test suite, or richer test boundary to reuse. Use the existing pytest toolchain; do not claim a nonexistent precedent or introduce a new test framework.
- Historical publication note: these were future acceptance requirements when the spec was published. Implementation and passing acceptance evidence are now recorded in Answer below.

## Out of Scope

- A custom dataset downloader, automatic download manager, automatic experiment-subset selection, or expansion of the setup subset.
- Final fit/validation/test assignments, broader benchmark construction, or claims of participant-disjoint generalization from the current setup subset. A broader experiment subset and leakage controls must be designed before later tuning/evaluation; capture separation remains a minimum constraint for that later design.
- Detector installation/inference or training, cross-view/person/hand association, triangulation, robust reconstruction, temporal interpolation/smoothing, reconstruction metrics, or MANO/mesh work.
- Numerical camera geometry, undistortion, correct annotation overlays, and reprojection validation; these belong to Stage 01 and later stages as appropriate.
- Fabricated confidence/visibility/person identities, automatic record selection, filling absent joints, changing raw sources, or treating setup coverage as final evaluation evidence.
- Performing implementation in this chat as part of the to-spec request. A ready-for-agent label publishes a sufficiently specified task; it is not permission to start it.

## Further Notes

The user confirmed all twelve design questions, the final shared understanding, and the testing boundary. This spec is published to the repository's local issue tracker as ready-for-agent. The earlier grilling task is complete. Implementation requires a separate explicit request.

The source guide is [Implementation Guide — Multi-view 3D Hand & Body Pose Reconstruction](https://app.notion.com/p/42fa52b215138197af3df16a1fb76b14). Its Stage 00 fixed-split deliverable is deliberately narrowed here to a fixed setup subset; final experiment split design is deferred.

The fixed setup subset uses Ego-Exo4D v2. All three annotation sources retain their official train split. Every selected video is 3840×2160 at 30 fps; the selected captures are distinct.

| Take | Take UID | Selected cameras | Inclusive video frame range |
| --- | --- | --- | --- |
| cmu_bike02_4 | 80ad3fed-5d6d-4d0a-b160-b0ce4d06ab81 | cam01, cam03 | 0–109 |
| cmu_bike08_5 | 7dbdb2ef-939a-44a8-a0ee-92f36cc7428b | cam01, cam02 | 0–478 |
| georgiatech_covid_14_7 | b19462f1-e7fa-4b90-83da-931b1e9d50e2 | cam03, cam04 | 0–1036 |

| Take | Duration | Body / hand annotated frames | Inclusive body / hand annotation ranges |
| --- | --- | --- | --- |
| cmu_bike02_4 | 3.667 s | 34 / 28 | 0–105 / 0–90 |
| cmu_bike08_5 | 15.967 s | 97 / 88 | 124–424 / 109–409 |
| georgiatech_covid_14_7 | 34.567 s | 100 / 90 | 624–924 / 64–361 |

Read-only inspection found these limitations:

- GeorgiaTech body and hand annotation windows do not overlap. Its body annotations omit both knees and ankles. Sparse annotations are mostly spaced three video frames apart.
- One take lacks participant identity, so participant-disjoint splitting cannot be proven.
- Some frames contain two or three annotation records without identity fields; some first records are empty. The earlier exploratory survey selected the first record and used provisional local experiment labels. That survey is not the accepted all-record inventory or an experiment split.
- Inspected 2D point fields are x, y, and placement; inspected 3D fields are x, y, z, and the number of views used for the 3D reference. Confidence, occlusion visibility, and persistent person/track IDs are absent.
- Released camera metadata uses top-level camera entries, static exocentric matrices, and frame-indexed Aria extrinsics, differing from the annotation reference page's illustrative frame-keyed layout.
- Source tutorials describe annotation pixels as undistorted while downloaded videos remain in original image space. The documented timestamp mapping excludes the final video boundary frame.

The dataset and exploratory evidence are already downloaded locally. The premature implementation was removed and dependency files restored before the interview resumed. This publication changes specification/tracker documents only; it does not restore that code. Keep the glossary's shared vocabulary; no existing ADR conflicts were found.

Primary references for later schema documentation:

- [EgoPose annotation reference](https://docs.ego-exo4d-data.org/annotations/ego_pose/)
- [Takes and frame alignment](https://docs.ego-exo4d-data.org/data/takes/)
- [Pose tutorial and timestamp mapping](https://docs.ego-exo4d-data.org/tutorials/pose/)
- [Undistortion tutorial](https://docs.ego-exo4d-data.org/tutorials/undistort/)
- [Official EgoPose preparation utilities](https://github.com/EGO4D/ego-exo4d-egopose/blob/main/handpose/data_preparation/utils/utils.py)
- [Project Aria calibration format](https://facebookresearch.github.io/projectaria_tools/docs/open_datasets/ego-exo4d/ego-exo4d_data_format)
- [Official Lab22 CLI package](https://pypi.org/project/lab22/)


## Answer

Resolved on `codex/stage00-integration` after tickets 03–08 and the review fixes were integrated. The read-only public dataset-access/preparation workflow now preserves all annotation records, name-based 17/21/21 skeletons, source availability and separate inspection retention, placement provenance, separate 2D/reference access, explicit synchronization boundaries, camera/image-space provenance, and deterministic offline validation/inventories. Duplicate JSON keys fail with source diagnostics.

Acceptance passed: 42 public-boundary fixtures; locked fresh environment; real smoke with 21 required assets, three takes and zero structural errors; five clean-kernel notebook cells and six native-resolution video previews; all 29 raw-file hashes unchanged. The fixed setup subset remains below the 20 GiB cap. Geometry and final experiment split design remain later work. See [acceptance evidence](../../docs/stage00-acceptance.md) and [review resolution](../../docs/stage00-review-resolution.md). Original approved requirements and historical comments remain preserved above.
