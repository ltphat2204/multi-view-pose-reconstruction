import json
import cv2
import numpy as np
import pytest
from pose_reconstruction.dataset import Dataset


@pytest.fixture
def local_dataset(tmp_path):
    root = tmp_path / 'raw'
    root.mkdir()
    config = {'dataset': 'Ego-Exo4D', 'release': 'v2', 'purpose': 'setup', 'takes': [{'take_uid': 't1', 'take_name': 'demo', 'cameras': ['cam01'], 'frame_range': [0, 2], 'split': 'train'}]}
    take = {'take_uid': 't1', 'take_name': 'demo', 'root_dir': 'takes/demo', 'capture_uid': 'c1', 'capture': {'capture_uid': 'c1'}, 'frame_aligned_videos': {'cam01': {'0': {'cam_id': 'cam01', 'relative_path': 'cam01.avi'}}, 'cam02': {'0': {'relative_path': 'absent.avi'}}}}
    (root / 'takes.json').write_text(json.dumps([take]))
    return root, config


def test_selected_take_preserves_source_and_excludes_unselected_assets(local_dataset):
    root, config = local_dataset
    dataset = Dataset(root, config)
    assert dataset.list_takes() == ('demo',)
    take = dataset.take('t1')
    assert take['metadata']['capture'] == {'capture_uid': 'c1'}
    assert take['selection']['split'] == 'train'
    assert take['source'] == 'takes.json'
    assert take['videos']['cam01']['source'] == 'takes/demo/cam01.avi'
    assert list(take['videos']) == ['cam01']


def test_original_frame_access_includes_final_boundary_and_source(local_dataset):
    root, config = local_dataset
    directory = root / 'takes/demo'
    directory.mkdir(parents=True)
    writer = cv2.VideoWriter(str(directory / 'cam01.avi'), cv2.VideoWriter_fourcc(*'MJPG'), 30, (32, 24))
    for value in (0, 80, 160):
        writer.write(np.full((24, 32, 3), value, dtype=np.uint8))
    writer.release()
    dataset = Dataset(root, config)
    frame = dataset.read_frame('demo', 'cam01', 2)
    assert frame['image'].shape == (24, 32, 3)
    assert abs(int(frame['image'][0, 0, 0]) - 160) < 5
    assert frame['source'] == 'takes/demo/cam01.avi'
    assert frame['image_space'] == 'original_video'
    assert frame['frame_number'] == 2
    assert frame['video_relative_time_seconds'] == pytest.approx(2 / 30)
    with pytest.raises(ValueError, match='frame.*3'):
        dataset.read_frame('demo', 'cam01', 3)
    with pytest.raises(ValueError, match='cam02'):
        dataset.read_frame('demo', 'cam02', 0)
    with pytest.raises(ValueError, match='Unknown selected take'):
        dataset.take('other')
    (directory / 'cam01.avi').unlink()
    with pytest.raises(FileNotFoundError, match='cam01.avi'):
        dataset.read_frame('demo', 'cam01', 0)


def test_camera_metadata_preserves_original_fields_and_frame_reference(local_dataset):
    root, config = local_dataset
    path = root / 'annotations/ego_pose/train/camera_pose/t1.json'
    path.parent.mkdir(parents=True)
    original = {'camera_intrinsics': [[3]], 'camera_extrinsics': [[9]], 'unknown_source_field': 'retained'}
    path.write_text(json.dumps({'cam01': original}))
    result = Dataset(root, config).camera_metadata('demo', 'cam01', 2)
    assert result['metadata'] == original
    assert result['frame_number'] == 2
    assert result['source'] == 'annotations/ego_pose/train/camera_pose/t1.json'
    assert result['take_uid'] == 't1'
    path.unlink()
    with pytest.raises(FileNotFoundError, match='t1.json'):
        Dataset(root, config).camera_metadata('demo', 'cam01', 0)
