"""Deterministic offline preparation at the public dataset-access boundary."""
import argparse
import hashlib
import json
import math
from pathlib import Path

from .dataset import Dataset

LIMITATIONS = [
    'Setup subset only; no final experiment roles or evaluation split assigned.',
    'Record positions do not establish person or track identity.',
    'Missing joints do not establish occlusion or confidence.',
    'Original video and undistorted annotation pixels are distinct; alignment is unvalidated.',
    'Camera units, transform direction and distortion model remain unknown; geometry is deferred.',
    'Video validation inspects metadata and boundary frames, not every encoded frame.',
]


def prepare(repository, *, config=None, raw='data/raw/egoexo4d', output=None, smoke=False):
    """Return a complete report; any structural failure sets valid=False.

    References are relative to repository. Optional output must be within data/processed.
    Sources are read only. No network or credentials are used.
    smoke=True adds compact single-frame and annotation display summaries;
    full source inventories remain unfiltered and no pixel arrays are retained.
    """
    repo = Path(repository).resolve()
    root = (repo / raw).resolve()
    root.relative_to(repo)
    if output is not None:
        destination = (repo / output).resolve()
        destination.relative_to(repo / 'data/processed')
        if destination.is_relative_to(root):
            raise ValueError('Output must be separate from raw sources')
    else:
        destination = None
    report = {'schema_version': 1, 'valid': False, 'errors': [], 'limitations': LIMITATIONS,
              'manifest': {'assets': [], 'selection_filter': {'manual_only': False}, 'source_version': None}, 'inventory': []}
    if smoke:
        report['inspection'] = {'video_samples': [], 'annotation_samples': []}
    assets = set()

    def asset(source):
        path = (root / source).resolve()
        if not path.is_relative_to(root):
            raise ValueError(f'{source}: source path escapes raw dataset root')
        if not path.is_file():
            raise ValueError(f'{source}: missing required selected asset; restore with official downloader')
        assets.add(path)
        return path

    def load(source):
        path = asset(source)
        try:
            return json.loads(path.read_text())
        except (ValueError, UnicodeError) as error:
            raise ValueError(f'{source}: malformed JSON: {error}') from error

    def attempt(label, action):
        try:
            return action()
        except (ValueError, KeyError, TypeError, IndexError, OSError) as error:
            report['errors'].append({'source': label, 'reason': str(error)})
            return None

    def inspect():
        dataset = Dataset(root, config)
        selection = dataset.config
        report['manifest']['configuration_identity'] = {
            'encoding': 'canonical JSON; sorted keys; compact separators; UTF-8',
            'sha256': hashlib.sha256(json.dumps(selection, sort_keys=True, separators=(',', ':'), ensure_ascii=False).encode('utf-8')).hexdigest(),
        }
        report['manifest'].update(configuration=selection, dataset=selection['dataset'], release=selection['release'], purpose=selection['purpose'], raw_root=root.relative_to(repo).as_posix())
        if selection['purpose'] != 'setup':
            raise ValueError('configuration: purpose must be setup')
        takes = selection['takes']
        if not isinstance(takes, list) or not takes:
            raise ValueError('configuration: takes must be a nonempty list')
        for field in ('take_uid', 'take_name'):
            values = [t[field] for t in takes]
            if len(values) != len(set(values)):
                raise ValueError(f'configuration: conflicting duplicate {field}')
        version = load('metadata.json')
        if not isinstance(version, dict) or version.get('version') != selection['release']:
            raise ValueError('metadata.json: missing or conflicting release version')
        report['manifest']['source_version'] = version
        source_takes = load('takes.json')
        captures = load('captures.json')
        if not isinstance(source_takes, list) or not all(isinstance(t, dict) for t in source_takes):
            raise ValueError('takes.json: expected list of take objects')
        if not isinstance(captures, list) or not all(isinstance(c, dict) for c in captures):
            raise ValueError('captures.json: expected list of capture objects')
        for item in takes:
            if len([t for t in source_takes if t.get('take_name') == item['take_name']]) != 1:
                raise ValueError(f"takes.json: conflicting take_name {item['take_name']}")
        for item in takes:
            attempt(f"take {item['take_uid']}", lambda item=item: inspect_take(dataset, item, captures))

    def inspect_take(dataset, item, captures):
        name = item['take_name']
        cameras = item['cameras']
        interval = item['frame_range']
        if not cameras or len(cameras) != len(set(cameras)):
            raise ValueError(f'configuration/{name}: empty or duplicate cameras')
        if len(interval) != 2 or any(isinstance(f, bool) or not isinstance(f, int) for f in interval) or not 0 <= interval[0] <= interval[1]:
            raise ValueError(f'configuration/{name}: invalid frame_range')
        selected = dataset.take(name)
        paths = [(root / video['source']).resolve() for video in selected['videos'].values()]
        if len(paths) != len(set(paths)):
            raise ValueError(f'takes.json: {name}: conflicting selected video sources for different cameras')
        metadata = selected['metadata']
        matches = [c for c in captures if c.get('capture_uid') == metadata.get('capture_uid')]
        if len(matches) != 1 or not metadata.get('capture_uid'):
            raise ValueError(f'captures.json: {name}: missing or conflicting capture_uid')
        capture = matches[0]
        if 'capture' in metadata and isinstance(metadata['capture'], dict) and metadata['capture'].get('capture_uid', capture['capture_uid']) != capture['capture_uid']:
            raise ValueError(f'takes.json: {name}: conflicting embedded capture_uid')
        start, end = metadata.get('timesync_start_idx'), metadata.get('timesync_end_idx')
        if any(isinstance(v, bool) or not isinstance(v, int) for v in (start, end)) or start < 0 or end - start != interval[1] + 1:
            raise ValueError(f'takes.json: {name}: synchronization indices conflict with full selected frame range')
        asset(str(Path(capture['root_dir']) / 'timesync.csv'))
        result = {'source_metadata': metadata, 'source_capture': capture, 'selection': item, 'annotations': {}, 'frames': {}, 'cameras': {}, 'videos': {}}
        report['inventory'].append(result)
        camera_source = f"annotations/ego_pose/{item['split']}/camera_pose/{item['take_uid']}.json"
        camera_data = load(camera_source)
        if not isinstance(camera_data, dict):
            raise ValueError(f'{camera_source}: expected camera object')
        for camera in cameras:
            def video(camera=camera):
                source = selected['videos'][camera]['source']
                asset(source)
                fields = selected['videos'][camera]['metadata']
                if fields.get('cam_id', camera) != camera:
                    raise ValueError(f'takes.json: {name}/{camera}: conflicting cam_id')
                import cv2
                reader = cv2.VideoCapture(str(root / source))
                try:
                    count = int(reader.get(cv2.CAP_PROP_FRAME_COUNT))
                    size = [int(reader.get(cv2.CAP_PROP_FRAME_WIDTH)), int(reader.get(cv2.CAP_PROP_FRAME_HEIGHT))]
                    fps = reader.get(cv2.CAP_PROP_FPS)
                finally:
                    reader.release()
                if count <= interval[1]:
                    raise ValueError(f'{source}: {count} frames cannot cover selected range {interval}')
                if 'resolution' in dataset.config and size != dataset.config['resolution']:
                    raise ValueError(f'{source}: resolution {size} conflicts with configuration')
                if 'fps' in dataset.config and abs(fps - dataset.config['fps']) > 0.01:
                    raise ValueError(f'{source}: fps {fps} conflicts with configuration')
                for frame in set(interval):
                    decoded = dataset.read_frame(name, camera, frame)
                    if smoke and frame == interval[0]:
                        report['inspection']['video_samples'].append({
                            'take': name, 'camera': camera, 'frame_number': frame,
                            'source': decoded['source'], 'image_space': decoded['image_space'],
                            'shape': list(decoded['image'].shape),
                            'image_bytes': decoded['image'].nbytes,
                            'context': dataset.frame_context(name, camera, frame),
                        })
                    del decoded
                result['videos'][camera] = {'source': source, 'derived': {'frame_count': count, 'resolution': size, 'fps': fps, 'decoded_boundary_frames': sorted(set(interval))}}
                result['frames'][camera] = [dataset.frame_context(name, camera, f) for f in range(interval[0], interval[1] + 1)]
            attempt(selected['videos'][camera]['source'], video)
        # Include all supplied camera entries, even views whose videos are unselected.
        for camera in camera_data:
            if camera == 'metadata':
                continue
            def inspect_camera(camera=camera):
                entry = camera_data[camera]
                if not isinstance(entry, dict):
                    raise ValueError(f'{camera_source}/{camera}: expected camera object')
                def matrix(value, rows, columns, field):
                    if not isinstance(value, list) or len(value) != rows or any(not isinstance(row, list) or len(row) != columns or any(isinstance(n, bool) or not isinstance(n, (int, float)) or not math.isfinite(n) for n in row) for row in value):
                        raise ValueError(f'{camera_source}/{camera}/{field}: expected finite {rows}x{columns} matrix')
                matrix(entry.get('camera_intrinsics'), 3, 3, 'camera_intrinsics')
                extrinsics = entry.get('camera_extrinsics')
                values = extrinsics.items() if isinstance(extrinsics, dict) else [(None, extrinsics)]
                for key, value in values:
                    if key is not None and (not key.isdecimal() or str(int(key)) != key):
                        raise ValueError(f'{camera_source}/{camera}/camera_extrinsics: invalid frame key {key}')
                    matrix(value, 3, 4, f'camera_extrinsics/{key}')
                distortion = entry.get('distortion_coeffs')
                if distortion is not None and (not isinstance(distortion, list) or any(isinstance(n, bool) or not isinstance(n, (int, float)) or not math.isfinite(n) for n in distortion)):
                    raise ValueError(f'{camera_source}/{camera}/distortion_coeffs: expected finite numeric array')
                result['cameras'][camera] = dataset.camera_metadata(name, camera, interval[0])
            attempt(f'{camera_source}/{camera}', inspect_camera)
        for camera in cameras:
            if camera not in camera_data:
                report['errors'].append({'source': camera_source, 'reason': f'missing selected camera {camera}'})
        for kind in ('body', 'hand'):
            source = f"annotations/ego_pose/{item['split']}/{kind}/annotation/{item['take_uid']}.json"
            def annotations(kind=kind, source=source):
                asset(source)
                inputs = dataset.annotation_inputs(name, kind)
                for record in inputs:
                    frame = record['provenance']['frame_number']
                    if not interval[0] <= frame <= interval[1]:
                        raise ValueError(f'{source}: frame {frame} outside selected range {interval}')
                result['annotations'][kind] = {'inputs': inputs, 'ground_truth': dataset.ground_truth(name, kind), 'source_inventory': dataset.annotation_inventory(name, kind), 'all_coverage': dataset.placement_coverage(name, kind), 'manual_coverage': dataset.placement_coverage(name, kind, manual_only=True)}
            attempt(source, annotations)
            if smoke and kind in result['annotations']:
                annotation = result['annotations'][kind]
                records = annotation['inputs']
                report['inspection']['annotation_samples'].append({
                    'take': name, 'kind': kind,
                    'source_record_count': annotation['source_inventory']['record_count'],
                    'sampled_record_count': min(1, len(records)),
                    'sample': records[0] if records else None,
                })

    attempt('configuration/sources', inspect)
    total = sum(p.stat().st_size for p in root.rglob('*') if p.is_file()) if root.is_dir() else 0
    report['manifest']['local_raw_bytes'] = total
    report['manifest']['download_cap_bytes'] = 20 * 1024 ** 3
    if total > report['manifest']['download_cap_bytes']:
        report['errors'].append({'source': raw, 'reason': f'local raw assets exceed approved 20 GiB cap: {total} bytes'})
    for path in sorted(assets):
        digest = hashlib.sha256()
        with path.open('rb') as stream:
            for chunk in iter(lambda: stream.read(1024 * 1024), b''):
                digest.update(chunk)
        report['manifest']['assets'].append({'path': path.relative_to(repo).as_posix(), 'size_bytes': path.stat().st_size, 'sha256': digest.hexdigest()})
    report['valid'] = not report['errors']
    if destination is not None:
        destination.parent.mkdir(parents=True, exist_ok=True)
        destination.write_text(json.dumps(report, sort_keys=True, indent=2, allow_nan=False) + '\n')
    return report


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--repository', default='.')
    parser.add_argument('--config', default=None)
    parser.add_argument('--raw', default='data/raw/egoexo4d')
    parser.add_argument('--output', default='data/processed/stage00/setup-inventory.json')
    parser.add_argument('--smoke', action='store_true', help='Include bounded video and annotation inspection samples')
    args = parser.parse_args()
    config = Path(args.repository) / args.config if args.config else None
    report = prepare(args.repository, config=config, raw=args.raw, output=args.output, smoke=args.smoke)
    print(json.dumps({'valid': report['valid'], 'inspected_assets': len(report['manifest']['assets']), 'takes': len(report['inventory']), 'errors': report['errors'], 'output': args.output}, indent=2))
    return 0 if report['valid'] else 1


if __name__ == '__main__':
    raise SystemExit(main())
