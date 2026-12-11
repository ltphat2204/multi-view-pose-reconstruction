"""Name-based released EgoPose annotations and placement coverage."""
import copy
import json

BODY_JOINTS = ('nose', 'left-eye', 'right-eye', 'left-ear', 'right-ear', 'left-shoulder', 'right-shoulder', 'left-elbow', 'right-elbow', 'left-wrist', 'right-wrist', 'left-hip', 'right-hip', 'left-knee', 'right-knee', 'left-ankle', 'right-ankle')
HAND_JOINTS = {side: (f'{side}_wrist',) + tuple(f'{side}_{finger}_{i}' for finger in ('thumb', 'index', 'middle', 'ring', 'pinky') for i in range(1, 5)) for side in ('left', 'right')}


def skeletons(points, kind, dimensions):
    conventions = {'body': BODY_JOINTS} if kind == 'body' else {f'{side}_hand': names for side, names in HAND_JOINTS.items()}
    result = {}
    for name, names in conventions.items():
        joints = []
        for joint in names:
            point = points.get(joint)
            value = {'name': joint, 'available': point is not None, 'coordinates': [point[axis] for axis in dimensions] if point is not None else None, 'confidence': point.get('confidence') if point else None, 'visibility': point.get('visibility') if point else None, 'original_fields': copy.deepcopy(point)}
            if dimensions == 'xy':
                value['placement'] = point.get('placement') if point else None
            joints.append(value)
        result[name] = {'side': None if name == 'body' else name.split('_')[0], 'joints': joints}
    return result


def load_records(dataset, take, kind, reference=False):
    if kind not in ('body', 'hand'):
        raise ValueError('Annotation kind must be body or hand')
    selection = dataset.take(take)['selection']
    source = f"annotations/ego_pose/{selection['split']}/{kind}/annotation/{selection['take_uid']}.json"
    try:
        data = json.loads((dataset.root / source).read_text())
    except json.JSONDecodeError as error:
        raise ValueError(f'{source}: malformed JSON: {error}') from error
    output = []
    if not isinstance(data, dict):
        raise ValueError(f'{source}: annotations must be a frame-keyed object')
    for key, records in data.items():
        if not key.isdecimal() or str(int(key)) != key:
            raise ValueError(f'{source}: invalid frame key {key!r}')
        if not isinstance(records, list):
            raise ValueError(f'{source}: frame {key}: records must be a list')
    for frame in sorted(data, key=int):
        for position, raw in enumerate(data[frame]):
            allowed = BODY_JOINTS if kind == 'body' else HAND_JOINTS['left'] + HAND_JOINTS['right']
            validate_record(raw, allowed, selection, frame, f'{source}: frame {frame}, record {position}')
            provenance = {'source': source, 'frame_key': frame, 'frame_number': int(frame), 'record_position': position, 'take_uid': selection['take_uid'], 'split': selection['split']}
            excluded = 'annotation2D' if reference else 'annotation3D'
            record = {'provenance': provenance, 'person_id': raw.get('person_id'), 'track_id': raw.get('track_id'), 'original_fields': copy.deepcopy({k: v for k, v in raw.items() if k != excluded})}
            if reference:
                record['skeletons'] = skeletons(raw.get('annotation3D', {}), kind, 'xyz')
            else:
                record['image_space'] = 'undistorted_annotation'
                record['views'] = {view: skeletons(points, kind, 'xy') for view, points in raw.get('annotation2D', {}).items()}
            output.append(record)
    return output


def inventory(dataset, take, kind):
    inputs = load_records(dataset, take, kind)
    references = load_records(dataset, take, kind, reference=True)
    selection = dataset.take(take)['selection']
    source = f"annotations/ego_pose/{selection['split']}/{kind}/annotation/{selection['take_uid']}.json"
    frames = {int(frame) for frame in json.loads((dataset.root / source).read_text())}
    empty = sum(not any(j['available'] for view in r['views'].values() for skeleton in view.values() for j in skeleton['joints']) and not any(j['available'] for skeleton in ref['skeletons'].values() for j in skeleton['joints']) for r, ref in zip(inputs, references))
    return {'kind': kind, 'frame_count': len(frames), 'record_count': len(inputs), 'empty_record_count': empty, 'frame_range': [min(frames), max(frames)] if frames else None}


def validate_record(raw, allowed, selection, frame, location):
    import math
    def fail(reason):
        raise ValueError(f'{location}: {reason}')
    if not isinstance(raw, dict):
        fail('annotation record must be an object')
    for key, expected in [('take_uid', selection['take_uid']), ('take_name', selection['take_name']), ('frame_number', int(frame))]:
        if key in raw and raw[key] != expected:
            fail(f'conflicting {key}: {raw[key]!r}, expected {expected!r}')
    for field, axes in [('annotation2D', 'xy'), ('annotation3D', 'xyz')]:
        value = raw.get(field, {})
        if not isinstance(value, dict):
            fail(f'{field} must be an object')
        groups = value.items() if field == 'annotation2D' else [(None, value)]
        for view, points in groups:
            if not isinstance(points, dict):
                fail(f'{field}/{view}: joints must be an object')
            for joint, point in points.items():
                prefix = f'{field}/{view}/{joint}'
                if joint not in allowed:
                    fail(f'{prefix}: unexpected joint name')
                if not isinstance(point, dict):
                    fail(f'{prefix}: point must be an object')
                for axis in axes:
                    number = point.get(axis)
                    if isinstance(number, bool) or not isinstance(number, (int, float)) or not math.isfinite(number):
                        fail(f'{prefix}/{axis}: expected finite numeric coordinate')


def placement_coverage(dataset, take, kind, *, manual_only=False):
    def counts():
        return dict(source_observations=0, manual=0, auto=0, other_or_unlabelled=0, retained_observations=0)

    totals = counts()
    views = {}
    for record in dataset.annotation_inputs(take, kind):
        for view, skeletons in record['views'].items():
            groups = views.setdefault(view, {})
            for name, skeleton in skeletons.items():
                group = groups.setdefault(name, counts())
                for joint in skeleton['joints']:
                    if not joint['available']:
                        continue
                    placement = joint['placement']
                    label = placement if placement in ('manual', 'auto') else 'other_or_unlabelled'
                    for bucket in (totals, group):
                        bucket['source_observations'] += 1
                        bucket[label] += 1
                        if not manual_only or placement == 'manual':
                            bucket['retained_observations'] += 1
    return {'manual_only': manual_only, 'source_inventory': dataset.annotation_inventory(take, kind), 'totals': totals, 'views': views}
