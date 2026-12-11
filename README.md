# Multi-view 3D Hand & Body Pose Reconstruction

Reconstruct 3D body and hand joints from synchronized camera views using 2D keypoints, calibrated cameras, and multi-view triangulation. The initial dataset is Ego-Exo4D/EgoPose.

Based on the [implementation guide](https://app.notion.com/p/42fa52b215138197af3df16a1fb76b14).

## Progress

- [x] Minimal package layout, local environment, and research notebook.
- [ ] Dataset subset and camera geometry validation.
- [ ] 2D keypoints and multi-view association.
- [ ] DLT baseline and robust reconstruction.
- [ ] Evaluation, visualization, and pipeline integration.

## Techniques

No reconstruction algorithms are implemented yet. Planned techniques include camera projection and distortion handling, timestamp/identity association, multi-view DLT, confidence weighting and outlier rejection, and MPJPE/reprojection evaluation. Pretrained body/hand detectors follow an annotation-input baseline. MANO is a later extension.

## Layout

```text
.
├── data/                          # Local data; contents ignored by Git
├── notebooks/research.ipynb        # Experiments and analysis
├── src/pose_reconstruction/
│   └── __init__.py
├── docs/agents/                    # Agent conventions
├── AGENTS.md
├── .gitignore
├── .python-version
├── pyproject.toml
├── uv.lock
└── README.md
```

Add modules, configs, scripts, tests, and output folders when the corresponding stage needs them.

## Run locally

Use Python 3.12 and [uv](https://docs.astral.sh/uv/getting-started/installation/). From the repository root:

```powershell
# For a standalone uv install on Windows:
$env:Path = "$env:USERPROFILE\.local\bin;$env:Path"
uv sync --locked
uv run python -c "import pose_reconstruction"
uv run jupyter lab notebooks/research.ipynb
```

Select the project's `.venv` kernel in VS Code. The environment includes the guide's scientific Python and Jupyter tools. Detector frameworks and checkpoints will be selected later. There is no reconstruction command yet.

Start with a small [EgoPose subset](https://docs.ego-exo4d-data.org/annotations/ego_pose/). Confirm camera metadata, timestamps, joint ordering, units, and coordinate frames before processing; keep annotation-input separate from detector predictions and reserve 3D ground truth for evaluation.

Specs and tickets are tracked locally under `.scratch/<feature>/`; see [issue conventions](docs/agents/issue-tracker.md).

## Stage 00 selected-take inspection

Stage 00 uses the fixed original-resolution setup subset in [configs/stage00.json](configs/stage00.json): three takes, two exocentric cameras per take, inclusive full video ranges, Ego-Exo4D v2 and official train annotation labels. This selection establishes setup access; final experiment splits remain undecided.

Download licensed data first with the [official Lab22 CLI](https://pypi.org/project/lab22/) and its [dataset instructions](https://docs.ego-exo4d-data.org/). Use its installed help for download syntax and authentication. Store credentials in the CLI's external user configuration, outside the repository. Select original 3840×2160 videos for only the configured camera pairs, metadata (`takes.json`, capture metadata), corresponding train body/hand/camera annotations and capture synchronization files. Place sources under `data/raw/egoexo4d`; retain the official relative directory layout. Keep the complete selection within the approved 20 GiB cap; do not expand it automatically. This project does not download data.

From a fresh PowerShell at the repository root:

```powershell
uv sync --locked
uv run python -c "import pose_reconstruction; print(pose_reconstruction.__file__)"
uv run python -m ipykernel install --user --name pose-reconstruction --display-name "Pose reconstruction (.venv)"
uv run jupyter lab notebooks/research.ipynb
```

Select **Pose reconstruction (.venv)** in Jupyter. Re-register the kernel after moving a checkout. Command inspection exercises the same package in that environment:

```powershell
uv run python -m pose_reconstruction.inspect_take --take cmu_bike02_4 --frame 109
uv run pytest
```

The command reports take/capture source metadata, selected video references, frame dimensions and camera source fields; it reads one original frame per selected view without an annotation overlay. `--root` accepts another local data root and `--config` accepts a selection JSON for controlled fixtures. After downloading, inspection requires neither network access nor credentials and writes no raw files.

```python
from pose_reconstruction.dataset import Dataset

dataset = Dataset("data/raw/egoexo4d", "configs/stage00.json")
dataset.list_takes()
take = dataset.take("cmu_bike02_4")  # name or take UID
frame = dataset.read_frame("cmu_bike02_4", "cam01", 109)
camera = dataset.camera_metadata("cmu_bike02_4", "cam01", 109)
```

`frame["image"]` is an original-size NumPy `uint8` RGB array, height × width × 3. OpenCV seeks to the requested frame and decodes one result; codecs may internally decode preceding keyframe data, but no full sequence is retained in RAM. `source` paths are relative to the data root. `video_relative_time_seconds` is video playback time, not capture time. A valid final frame remains readable. Camera `metadata` preserves original fields, including unknown fields; the requested frame reference does not certify matrix direction, units, distortion model or geometric correctness. Unselected videos are not opened or required. Original video pixels and undistorted annotation pixels must not be overlaid without later geometry validation.

## Stage 00 offline validation

Run `uv run python -m pose_reconstruction.prepare` after downloading. The command
writes a deterministic full manifest/inventory to
`data/processed/stage00/setup-inventory.json`, returns a failing exit code for
structural errors or missing selected assets, and leaves raw data unchanged.
See [preparation schema and validation rules](docs/setup-preparation.md).

Run the complete clean-kernel research inspection with
`uv run python scripts/execute_stage00.py` and the six-view smoke check with
`uv run python -m pose_reconstruction.prepare --smoke`. See the
[complete workflow and evidence outputs](docs/setup-preparation.md#complete-research-notebook-and-real-subset-smoke-check).
