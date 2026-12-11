"""Source camera entries, preserving uncertainty rather than inferring geometry."""
import json


def camera_metadata(dataset, take, camera, frame):
    selected = dataset.take(take)
    # Metadata-only access permits source Aria/unselected views; no extra video required.
    dataset._selected_frame(take, next(iter(selected['videos'])), frame)
    selection = selected['selection']
    source = f"annotations/ego_pose/{selection['split']}/camera_pose/{selection['take_uid']}.json"
    try:
        metadata = json.loads((dataset.root / source).read_text())
    except json.JSONDecodeError as error:
        raise ValueError(f'{source}: malformed camera JSON: {error}') from error
    if not isinstance(metadata, dict):
        raise ValueError(f'{source}: camera metadata must be an object')
    identity = metadata.get('metadata', {})
    if not isinstance(identity, dict) or any(key in identity and identity[key] != selection[key] for key in ('take_uid', 'take_name')):
        raise ValueError(f'{source}: conflicting take identifiers')
    if camera not in metadata or not isinstance(metadata[camera], dict):
        raise ValueError(f'{source}: missing or malformed camera {camera}')
    entry = metadata[camera]
    value = entry.get('camera_extrinsics')
    indexed = isinstance(value, dict)
    key = f'{camera}.camera_extrinsics' + (f'.{frame}' if indexed else '')
    if indexed:
        value = value.get(str(frame))
    if value is not None and not isinstance(value, list):
        raise ValueError(f'{source}: {key}: expected matrix array')
    return {'metadata': entry, 'source': source, 'take_uid': selection['take_uid'], 'camera': camera, 'frame_number': frame,
            'extrinsics': {'available': value is not None, 'value': value, 'organization': 'frame_indexed' if indexed else 'static',
                           'source_key': key, 'reason': None if value is not None else f'No source extrinsics at {key}'},
            'conventions': dict.fromkeys(('coordinate_frame', 'translation_units', 'transform_direction', 'distortion_model'), 'unknown'),
            'convention_source': {'source': source, 'reason': 'Released fields do not explicitly establish these conventions; numerical geometry is deferred to Stage 01'}}
