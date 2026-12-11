import json
import pytest
from pose_reconstruction.dataset import Dataset


def annotation_dataset(tmp_path, body, hand=None):
    (tmp_path / 'takes.json').write_text(json.dumps([{'take_uid': 't1', 'take_name': 'demo', 'root_dir': 'takes/demo', 'frame_aligned_videos': {}}]))
    config = {'takes': [{'take_uid': 't1', 'take_name': 'demo', 'cameras': [], 'frame_range': [0, 1000], 'split': 'train'}]}
    for kind, records in [('body', body), ('hand', hand or {})]:
        path = tmp_path / f'annotations/ego_pose/train/{kind}/annotation/t1.json'
        path.parent.mkdir(parents=True)
        path.write_text(json.dumps(records))
    return Dataset(tmp_path, config)


def test_all_records_name_order_and_separate_reference(tmp_path):
    raw = {'annotation2D': {'cam03': {'right-wrist': {'x': 8, 'y': 9, 'placement': 'auto'}, 'nose': {'x': 1, 'y': 2, 'placement': 'manual'}}}, 'annotation3D': {'nose': {'x': 3, 'y': 4, 'z': 5, 'num_views_for_3d': 2}}, 'source_note': 'retained'}
    dataset = annotation_dataset(tmp_path, {'624': [{}, raw]})
    records = dataset.annotation_inputs('demo', 'body')
    assert len(records) == 2
    assert records[0]['views'] == {}
    record = records[1]
    assert record['provenance'] == {'source': 'annotations/ego_pose/train/body/annotation/t1.json', 'frame_key': '624', 'frame_number': 624, 'record_position': 1, 'take_uid': 't1', 'split': 'train'}
    assert record['original_fields']['source_note'] == 'retained'
    assert 'annotation3D' not in record['original_fields']
    assert record['person_id'] is None and record['track_id'] is None
    skeleton = record['views']['cam03']['body']
    assert len(skeleton['joints']) == 17
    assert skeleton['joints'][0] == {'name': 'nose', 'available': True, 'coordinates': [1, 2], 'placement': 'manual', 'retained': True, 'confidence': None, 'visibility': None, 'original_fields': raw['annotation2D']['cam03']['nose']}
    assert skeleton['joints'][1]['name'] == 'left-eye'
    assert skeleton['joints'][1]['available'] is False
    assert skeleton['joints'][1]['coordinates'] is None
    reference = dataset.ground_truth('demo', 'body')[1]
    assert reference['skeletons']['body']['joints'][0]['coordinates'] == [3, 4, 5]
    assert 'annotation2D' not in reference['original_fields']
    assert dataset.annotation_inventory('demo', 'body') == {'kind': 'body', 'frame_count': 1, 'record_count': 2, 'empty_record_count': 1, 'frame_range': [624, 624]}


def test_hands_keep_anatomical_sides_and_independent_windows(tmp_path):
    dataset = annotation_dataset(tmp_path, {'624': []}, {'64': [{'annotation2D': {'aria02': {'right_wrist': {'x': 20, 'y': 30, 'placement': 'auto'}, 'left_thumb_1': {'x': 4, 'y': 5}}}, 'annotation3D': {}}]})
    record = dataset.annotation_inputs('t1', 'hand')[0]
    assert record['provenance']['frame_number'] == 64
    assert record['views']['aria02']['left_hand']['side'] == 'left'
    assert len(record['views']['aria02']['left_hand']['joints']) == 21
    assert len(record['views']['aria02']['right_hand']['joints']) == 21
    assert record['views']['aria02']['right_hand']['joints'][0]['coordinates'] == [20, 30]
    assert record['views']['aria02']['left_hand']['joints'][0]['available'] is False
    assert dataset.annotation_inventory('demo', 'body')['frame_count'] == 1


@pytest.mark.parametrize('records, reason', [
    ({'1': [None]}, 'record'),
    ({'1': [{'annotation2D': {'cam01': {'mystery': {'x': 1, 'y': 2}}}}]}, 'mystery'),
    ({'1': [{'annotation2D': {'cam01': {'nose': {'x': 1}}}}]}, 'y'),
    ({'1': [{'take_uid': 'other'}]}, 'take_uid'),
    ({'1': [{'frame_number': 2}]}, 'frame_number'),
    ({'1': [{'annotation3D': {'nose': {'x': 1, 'y': 2, 'z': float('nan')}}}]}, 'finite'),
])
def test_invalid_annotations_report_source_frame_and_position(tmp_path, records, reason):
    dataset = annotation_dataset(tmp_path, records)
    with pytest.raises(ValueError) as caught:
        dataset.annotation_inputs('demo', 'body')
    message = str(caught.value)
    assert 'body/annotation/t1.json' in message
    assert 'frame 1' in message and 'record 0' in message
    assert reason in message


def test_annotation_command_reports_full_population_and_keeps_raw_unchanged(tmp_path):
    import os
    import subprocess
    import sys
    dataset = annotation_dataset(tmp_path, {'1': [{}, {'annotation2D': {'cam01': {'nose': {'x': 1, 'y': 2}}}}]})
    config = tmp_path / 'selection.json'
    config.write_text(json.dumps(dataset.config))
    before = {p: p.read_bytes() for p in tmp_path.rglob('*.json')}
    result = subprocess.run([sys.executable, '-m', 'pose_reconstruction.inspect_annotations', '--root', str(tmp_path), '--config', str(config)], capture_output=True, text=True, check=True, env=os.environ.copy())
    report = json.loads(result.stdout)
    assert report[0]['inventory']['record_count'] == 2
    assert len(report[0]['sample']) == 1
    assert report[1]['inventory']['record_count'] == 0
    assert {p: p.read_bytes() for p in before} == before


def test_invalid_json_reports_annotation_source(tmp_path):
    dataset = annotation_dataset(tmp_path, {})
    path = tmp_path / 'annotations/ego_pose/train/body/annotation/t1.json'
    path.write_text('{broken')
    with pytest.raises(ValueError, match='body/annotation/t1.json'):
        dataset.annotation_inputs('demo', 'body')


def test_manual_inspection_preserves_source_positions_and_raw_observations(tmp_path):
    dataset = annotation_dataset(tmp_path, {'1': [{}, {'annotation2D': {'cam01': {'nose': {'x': 1, 'y': 2, 'placement': 'auto'}}}}, {'annotation2D': {'cam01': {'nose': {'x': 3, 'y': 4, 'placement': 'manual'}, 'left-eye': {'x': 5, 'y': 6}}}}]})
    original = dataset.annotation_inputs('demo', 'body')
    filtered = dataset.annotation_inputs('demo', 'body', manual_only=True)
    assert [r['provenance'] for r in filtered] == [r['provenance'] for r in original]
    assert filtered[0]['views'] == {}
    auto = filtered[1]['views']['cam01']['body']['joints'][0]
    assert auto['available'] is True and auto['retained'] is False and auto['coordinates'] is None
    assert filtered[1]['views']['cam01']['body']['joints'][1]['available'] is False
    assert filtered[1]['views']['cam01']['body']['joints'][1]['retained'] is False
    assert auto['placement'] == 'auto' and auto['confidence'] is None
    assert auto['original_fields'] == {'x': 1, 'y': 2, 'placement': 'auto'}
    assert filtered[2]['views']['cam01']['body']['joints'][0]['coordinates'] == [3, 4]
    assert filtered[2]['views']['cam01']['body']['joints'][1]['available'] is True
    assert filtered[2]['views']['cam01']['body']['joints'][1]['retained'] is False
    assert dataset.annotation_inputs('demo', 'body') == original
    assert dataset.annotation_inputs('demo', 'body', manual_only=True) == filtered


def test_placement_coverage_counts_observations_without_redefining_records(tmp_path):
    dataset = annotation_dataset(tmp_path, {'1': [{}, {'annotation2D': {'cam01': {'nose': {'x': 1, 'y': 2, 'placement': 'auto'}}}}, {'annotation2D': {'cam01': {'nose': {'x': 3, 'y': 4, 'placement': 'manual'}, 'left-eye': {'x': 5, 'y': 6}}, 'cam02': {'nose': {'x': 7, 'y': 8, 'placement': 'manual'}}}}], '2': []}, {'4': [{'annotation2D': {'cam01': {'left_wrist': {'x': 1, 'y': 2, 'placement': 'auto'}, 'right_wrist': {'x': 3, 'y': 4, 'placement': 'manual'}}}}]})
    full = dataset.placement_coverage('demo', 'body')
    manual = dataset.placement_coverage('demo', 'body', manual_only=True)
    assert full['source_inventory'] == manual['source_inventory'] == {'kind': 'body', 'frame_count': 2, 'record_count': 3, 'empty_record_count': 1, 'frame_range': [1, 2]}
    assert full['totals'] == {'source_observations': 4, 'manual': 2, 'auto': 1, 'other_or_unlabelled': 1, 'retained_observations': 4}
    assert manual['totals'] == {'source_observations': 4, 'manual': 2, 'auto': 1, 'other_or_unlabelled': 1, 'retained_observations': 2}
    assert manual['views']['cam01']['body'] == {'source_observations': 3, 'manual': 1, 'auto': 1, 'other_or_unlabelled': 1, 'retained_observations': 1}
    hands = dataset.placement_coverage('demo', 'hand', manual_only=True)
    assert hands['views']['cam01']['left_hand']['retained_observations'] == 0
    assert hands['views']['cam01']['right_hand']['retained_observations'] == 1
    assert dataset.placement_coverage('demo', 'body') == full


def test_manual_command_keeps_source_population_and_reports_filtered_coverage(tmp_path):
    import subprocess
    import sys
    dataset = annotation_dataset(tmp_path, {'1': [{'annotation2D': {'cam01': {'nose': {'x': 1, 'y': 2, 'placement': 'auto'}}}}, {}]})
    config = tmp_path / 'selection.json'
    config.write_text(json.dumps(dataset.config))
    before = {p: p.read_bytes() for p in tmp_path.rglob('*.json')}
    result = subprocess.run([sys.executable, '-m', 'pose_reconstruction.inspect_annotations', '--root', str(tmp_path), '--config', str(config), '--manual-only'], capture_output=True, text=True, check=True)
    body = json.loads(result.stdout)[0]
    assert body['inventory']['record_count'] == 2
    assert body['coverage']['totals']['source_observations'] == 1
    assert body['coverage']['totals']['retained_observations'] == 0
    assert body['sample'][0]['provenance']['record_position'] == 0
    assert body['sample'][0]['views']['cam01']['body']['joints'][0]['available'] is True
    assert body['sample'][0]['views']['cam01']['body']['joints'][0]['retained'] is False
    assert {p: p.read_bytes() for p in before} == before
