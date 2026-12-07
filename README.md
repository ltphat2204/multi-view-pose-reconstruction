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
