# Annotation access

Run offline from the repository root:

```powershell
uv run python -m pose_reconstruction.inspect_annotations --root data/raw/egoexo4d
```

The command reports full body and hand populations separately for every selected take; its displayed record is a sample. By default it retains all placement labels. Add `--manual-only` for manual-only inspection. It does not select a person. Raw sources are read only. Generated output can be redirected to the processed-data area.

`Dataset.annotation_inputs(take, kind)` and `Dataset.ground_truth(take, kind)` return all records in numeric frame order and original list position. `kind` is `body` or `hand`; the hand source contains both anatomical sides. Frames containing zero records remain counted by `annotation_inventory`. Body and hand frame windows are independent. Every returned record has relative source path, original frame key, numeric frame number, source record position, take UID and official split. Positions are not identities; absent `person_id` and `track_id` are `None`.

Released JSON maps decimal frame keys to lists of records. Each record may contain `annotation2D` (view → joint → point), `annotation3D` (joint → reference point), and additional fields. Input access retains original fields except `annotation3D`; reference access retains original fields except `annotation2D`. This prevents reference coordinates entering the reconstruction input. Together these two accesses preserve the full original record. Unknown source fields remain available. There is no person association, interpolation or automatic record choice.

2D `views` maps each source view (including unselected views) to skeletons. These references do not require extra videos. Reference `skeletons` are exposed separately. Each skeleton contains an ordered `joints` list. Each joint has its name, availability, coordinates or `None`, original point fields, and optional confidence/visibility (`None` when absent). Absence establishes neither occlusion nor low confidence. 2D placement is the unmodified manual/auto source label; it does not establish confidence. `num_views_for_3d` remains in reference original fields. Empty records and missing skeletons retain explicit unavailable joints where the view/skeleton exists; an absent 2D view remains absent rather than inventing a camera observation.

Body ordering (17): nose, left-eye, right-eye, left-ear, right-ear, left-shoulder, right-shoulder, left-elbow, right-elbow, left-wrist, right-wrist, left-hip, right-hip, left-knee, right-knee, left-ankle, right-ankle.

Each anatomical hand ordering (21): side_wrist; then side_thumb_1…4, side_index_1…4, side_middle_1…4, side_ring_1…4, side_pinky_1…4. `side` is left or right. This is an explicit name convention, independent of JSON key order; body left-wrist and hand left_wrist remain distinct names.

Annotation pixels are labelled `undistorted_annotation`; original video pixels are a different image space. Geometry and overlay correctness remain deferred. Source documentation: [EgoPose annotation reference](https://docs.ego-exo4d-data.org/annotations/ego_pose/) and [undistortion tutorial](https://docs.ego-exo4d-data.org/tutorials/undistort/). No numeric reference units or camera conventions are inferred here.

All JSON sources and file-based configuration reject duplicate object keys before normalization, including frame, record field, joint, camera and identifier keys. Diagnostics name the source and duplicate key; identical repeated values are also malformed. Malformed records, nonfinite/missing coordinates, unexpected joint names and conflicting supplied take/frame identifiers raise `ValueError` with source/frame/record context. Optional missing fields, empty dictionaries, empty frame lists and incomplete joints are accepted. Access validates both source annotation groups even when returning only one. Full setup asset validation is available through the [preparation command](setup-preparation.md).


`Dataset.annotation_inputs(take, kind, manual_only=True)` retains every source record, view and named skeleton position. Automatic or unlabelled joints have `retained=False` and `coordinates=None` in this view; `available` still reports whether the source supplied the joint. Unfiltered 2D joints have `retained` equal to `available`; their original fields and placement label remain inspectable. Consumers select inspection coordinates using `retained`; availability always means source supply, never visibility. Missing joints remain missing. `original_fields` is source evidence, not a filtered reconstruction input. Reference ground truth is unaffected. No placement label is converted into confidence or visibility.

`Dataset.placement_coverage(take, kind, manual_only=False)` returns `source_inventory`, `totals`, and `views` grouped by camera/view and body or anatomical hand. Source inventory always includes empty records, empty frame lists, incomplete records and multiple records. Counts measure 2D joint observations: the same joint in two views or two records counts twice. They are not counts of unique joints, people, tracks, visible joints or video frames. Each group reports `source_observations`, `manual`, `auto`, `other_or_unlabelled`, and `retained_observations`. The first four do not change under filtering; retained counts include only exact `manual` labels when requested. Missing joints contribute zero observations. Original record provenance remains available even if no observation survives. No denominator is inferred for absent views or annotations outside their source windows.

The command includes this complete coverage report even though its displayed records are sampled. Compare default output with `--manual-only`, or run the example in `notebooks/annotation-records.ipynb`. Both run offline against unchanged local source files.
