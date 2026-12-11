# Multi-view Pose Reconstruction

Reconstruct body and hand joints from observations of the same subject in synchronized camera views.

## Language

**Capture**:
A continuous Ego-Exo4D recording session containing one or more **Takes**.
_Avoid_: Take, clip

**Take**:
A temporally trimmed activity within a **Capture**, with frame-aligned camera videos.
_Avoid_: Capture, recording session

**Observation**:
A joint's image coordinates in a particular camera at a particular time, associated with a subject and skeleton when that information is available.
_Avoid_: Ground truth, reconstruction

**Annotation input**:
Dataset-provided 2D **Observations** used to evaluate reconstruction independently of detector errors.
_Avoid_: Detector prediction, end-to-end result

**Ground truth**:
Dataset-provided reference joint positions reserved for evaluating reconstructed positions.
_Avoid_: Reconstruction input

**Frame alignment**:
The correspondence between camera frames representing the same physical instant. Equal frame numbers establish this only when the data source guarantees alignment.
_Avoid_: Equal frame rate

**Skeleton convention**:
The joint names, ordering, anatomical sides, and connectivity defining a body or hand representation.
_Avoid_: Joint count

**Annotation record**:
A source grouping of 2D **Observations** and reference 3D joints for one annotated frame. Multiple records at one frame do not, by themselves, establish distinct people or persistent identities.
_Avoid_: Person, track, detection

**Joint availability**:
Whether a named joint is supplied in an **Annotation record**. Absence does not establish occlusion or low detector confidence.
_Avoid_: Visibility, confidence

**Setup subset**:
A small, fixed selection of **Takes** used to inspect dataset structure and verify data access. It does not establish the final experiment's coverage or evaluation split.
_Avoid_: Benchmark, final test set

**Placement provenance**:
The source label indicating whether a 2D **Observation** was manually placed or automatically generated. It does not quantify confidence or occlusion.
_Avoid_: Confidence, visibility

**Capture timestamp**:
A time value tied to a **Capture** clock and supported by the dataset's synchronization information. It is distinct from a frame number or elapsed time within a trimmed **Take**.
_Avoid_: Frame index, video-relative time

**Video-relative time**:
Elapsed playback time within a **Take** video. It does not by itself establish a **Capture timestamp**.
_Avoid_: Capture timestamp

**Image space**:
The pixel coordinate system of an image, including whether lens distortion has been removed. Original video pixels and undistorted annotation pixels belong to different image spaces unless their correspondence is established.
_Avoid_: Camera coordinate frame
