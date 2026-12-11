import json
from pathlib import Path
import pytest
from pose_reconstruction.dataset import Dataset

@pytest.fixture
def context_dataset(tmp_path):
    config = {'fps':30,'takes':[{'take_uid':'t','take_name':'demo','cameras':['cam01'],'frame_range':[0,2],'split':'train'}]}
    take={'take_uid':'t','take_name':'demo','root_dir':'takes/demo','capture_uid':'c','timesync_start_idx':0,'timesync_end_idx':3,'frame_aligned_videos':{'cam01':{'0':{'relative_path':'cam01.mp4'}}}}
    (tmp_path/'takes.json').write_text(json.dumps([take]))
    (tmp_path/'captures.json').write_text(json.dumps([{'capture_uid':'c','root_dir':'captures/demo'}]))
    directory=tmp_path/'captures/demo'; directory.mkdir(parents=True)
    (directory/'timesync.csv').write_text('global_time,aria01_214-1_capture_timestamp_ns\n10,100\n11,200\n12,300\n13,400\n')
    return tmp_path, config

def test_frame_context_keeps_capture_clock_and_final_boundary_distinct(context_dataset):
    root, config=context_dataset
    dataset=Dataset(root,config)
    first=dataset.frame_context('demo','cam01',0)
    assert first['capture_timestamp']['value']==200
    assert first['capture_timestamp']['units']=='nanoseconds'
    assert first['capture_timestamp']['reference_clock']=='aria01 capture clock'
    assert first['capture_timestamp']['source_row']==1
    assert first['capture_timestamp']['source_column']=='aria01_214-1_capture_timestamp_ns'
    assert first['capture_timestamp']['source']=='captures/demo/timesync.csv'
    assert first['video_relative_time_seconds']==0
    assert dataset.frame_context('demo','cam01',1)['capture_timestamp']['value']==300
    boundary=dataset.frame_context('demo','cam01',2)
    assert boundary['capture_timestamp']['available'] is False
    assert boundary['capture_timestamp']['value'] is None
    assert 'boundary' in boundary['capture_timestamp']['reason']
    assert boundary['video_relative_time_seconds']==pytest.approx(2/30)
    assert boundary['image_spaces']=={'video':'original_video','annotation':'undistorted_annotation','alignment_validated':False}

def test_camera_conventions_preserve_static_and_frame_indexed_sources(context_dataset):
    root, config=context_dataset
    path=root/'annotations/ego_pose/train/camera_pose/t.json'; path.parent.mkdir(parents=True)
    static={'camera_intrinsics':[[3]],'camera_extrinsics':[[9]],'distortion_coeffs':[0.2]}
    aria={'camera_intrinsics':[[4]],'camera_extrinsics':{'0':[[1]],'1':[[2]]}}
    path.write_text(json.dumps({'metadata':{'take_uid':'t','take_name':'demo'},'cam01':static,'aria01':aria}))
    dataset=Dataset(root,config)
    result=dataset.camera_metadata('demo','cam01',1)
    assert result['metadata']==static
    assert result['extrinsics']=={'available':True,'value':[[9]],'organization':'static','source_key':'cam01.camera_extrinsics','reason':None}
    assert result['conventions']=={'coordinate_frame':'unknown','translation_units':'unknown','transform_direction':'unknown','distortion_model':'unknown'}
    assert result['convention_source']=={'source':result['source'],'reason':'Released fields do not explicitly establish these conventions; numerical geometry is deferred to Stage 01'}
    moving=dataset.camera_metadata('demo','aria01',1)
    assert moving['metadata']==aria
    assert moving['extrinsics']['value']==[[2]]
    assert moving['extrinsics']['source_key']=='aria01.camera_extrinsics.1'
    missing=dataset.camera_metadata('demo','aria01',2)
    assert missing['extrinsics']['available'] is False
    assert '2' in missing['extrinsics']['reason']

def test_unavailable_timestamp_and_structural_errors_identify_source(context_dataset):
    root, config=context_dataset
    path=root/'captures/demo/timesync.csv'
    path.write_text('global_time,aria01_214-1_capture_timestamp_ns\n10,100\n11,\n12,300\n')
    dataset=Dataset(root,config)
    missing=dataset.frame_context('demo','cam01',0)['capture_timestamp']
    assert missing['available'] is False
    assert missing['reason']=='Capture timestamp cell is empty'
    assert missing['source_row']==1
    path.write_text('global_time,aria01_214-1_capture_timestamp_ns\n10,100\n11,nan\n')
    with pytest.raises(ValueError,match='timesync.csv: data row 1.*invalid timestamp'):
        dataset.frame_context('demo','cam01',0)
    with pytest.raises(ValueError,match='timesync.csv: missing synchronization data row 2'):
        dataset.frame_context('demo','cam01',1)
    path.write_text('global_time\n10\n11\n')
    with pytest.raises(ValueError,match='timesync.csv: expected one Aria RGB'):
        dataset.frame_context('demo','cam01',0)


def test_camera_structural_errors_keep_source_location(context_dataset):
    root, config=context_dataset
    path=root/'annotations/ego_pose/train/camera_pose/t.json'; path.parent.mkdir(parents=True)
    path.write_text(json.dumps({'metadata':{'take_uid':'wrong'},'cam01':{}}))
    with pytest.raises(ValueError,match='t.json: conflicting take identifiers'):
        Dataset(root,config).camera_metadata('demo','cam01',0)
    path.write_text(json.dumps({'cam01':{'camera_extrinsics':'invalid'}}))
    with pytest.raises(ValueError,match='t.json: cam01.camera_extrinsics'):
        Dataset(root,config).camera_metadata('demo','cam01',0)
