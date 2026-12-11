# Offline setup preparation and validation

From the repository root, after downloading the configured subset:

```powershell
uv run python -m pose_reconstruction.prepare
```

This reads `configs/stage00.json`, requires no network or credentials, and writes
`data/processed/stage00/setup-inventory.json`. Exit code 0 means complete success;
1 means structural errors remain. The console summary gives `valid`, inspected
asset count, take count, and source-specific errors. A failed report is partial
inspection evidence and must not be treated as a complete inventory.

`--repository`, `--config`, `--raw`, and `--output` support another checkout or
controlled fixtures. Config paths and raw/output references are relative to the
repository; output is restricted to `data/processed` and cannot resolve into raw
sources. The default configuration remains the canonical three takes, six original
3840×2160 videos, inclusive full selected ranges, release v2, and official train
annotation labels. This command does not download or expand that selection. The
20 GiB cap applies to the total local raw tree, including additional downloaded
files, rather than only the assets required by this selection.

```python
from pose_reconstruction.prepare import prepare
report = prepare('.', output='data/processed/stage00/setup-inventory.json')
assert report['valid'], report['errors']
for take in report['inventory']:
    print(take['selection']['take_name'], {
        kind: values['source_inventory']
        for kind, values in take['annotations'].items()
    })
```

The Python API returns the same dictionary without writing when `output=None`.
Sources are opened read only; the output directory is created only under processed
data. Licensed data and generated inventories are ignored by Git.

## Report schema version 1

`manifest` retains dataset/release/purpose, the complete configuration, official
split labels, cameras, inclusive frame ranges, and the unfiltered selection setting.
`configuration_identity` hashes canonical UTF-8 JSON (sorted keys and compact
separators). `source_version` is the complete released `metadata.json` object.
`assets` contains repository-relative paths, byte sizes, and SHA-256 checksums for
metadata, selected videos, both annotation files, camera metadata, and capture
synchronization sources. `local_raw_bytes` and `download_cap_bytes` describe the
cap check. Checksums include complete video files and are streamed in 1 MiB chunks.
No run date, absolute machine path, or random identifier enters successful output.
Identical configuration and source bytes produce identical sorted JSON bytes.

Each `inventory` entry retains original `source_metadata`, `source_capture`, and
its selection. `videos` retains source references and explicitly marks probed
frame counts, resolution, FPS, and decoded boundary frames as `derived`.

`annotations.body` and `annotations.hand` each contain:

- `inputs`: every source 2D annotation record, numeric frame order and original
  list position, including empty and multiple records. Original record/point
  fields and explicit named-joint availability are retained.
- `ground_truth`: every reference 3D record, separate from the 2D inputs. Together
  the two `original_fields` views preserve all source record fields.
- `source_inventory`: complete frame/record/empty-record counts and source frame
  window. An empty frame list contributes one frame and zero records. Empty means
  neither supplied 2D observations nor reference 3D joints in that record.
- `all_coverage` and `manual_coverage`: derived observation counts for the same
  complete source population, grouped by view and anatomical skeleton. Filtering
  changes retained observations, never source record counts. These count joint
  observations, not people or unique joints. No record-0 selection is made.

See [annotation access](annotation-access.md) for exact skeleton order, placement,
optional identity/confidence/visibility, missing-data and counting semantics.

`frames` contains context for every selected frame in every selected camera,
including video-relative time and capture timestamp availability, reasons, exact
source CSV column/row, clock, units, mapping and documentation evidence. The final
synchronization boundary remains present with unavailable capture time. Empty
capture timestamp cells are supported. CSV access reads through each selected
capture interval once and retains only mapped rows; file size/mtime changes
invalidate its per-Dataset cache. Capture catalogs are similarly cached.

`cameras` retains every source camera entry, including unselected views, original
matrices/distortion and frame-indexed extrinsics, provenance, and unknown units,
transform direction, coordinate frame and distortion model. No extra video is
required for an unselected view. See [frame context](frame-context.md).

## Failure and interpretation rules

Missing required assets, conflicting selected identifiers, unexpected joint names,
malformed JSON/annotation structures or coordinates, invalid camera matrix shape,
invalid synchronization records, incompatible video dimensions/FPS/ranges, and an
exceeded local cap prevent success. Errors carry source and reason. Independent
assets continue to be inspected where possible; absence from a failed report is
not zero coverage. Restore missing files with the official downloader or examine
the cited source location; the preparer does not silently repair data.

Incomplete skeletons, empty records/frame lists, absent optional source fields,
unknown camera conventions, missing indexed extrinsics, and unavailable capture
timestamps remain supported and explicit. Missing joints imply neither occlusion
nor confidence. Frame/list positions do not imply persistent identity. Video and
undistorted annotation pixels remain distinct, and calibration/overlay correctness
is unverified. Camera matrix checks establish structure only, not geometry.

Validation probes each selected video's metadata and decodes its first/last
selected frames. It does not establish integrity of every encoded frame. Body and
hand annotation windows remain independent. This is setup evidence; final
experiment roles, geometry, reconstruction, and ticket 08's complete notebook/smoke
acceptance remain later work.
