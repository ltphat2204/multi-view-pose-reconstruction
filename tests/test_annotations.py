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
    assert skeleton['joints'][0] == {'name': 'nose', 'available': True, 'coordinates': [1, 2], 'placement': 'manual', 'confidence': None, 'visibility': None, 'original_fields': raw['annotation2D']['cam03']['nose']}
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
