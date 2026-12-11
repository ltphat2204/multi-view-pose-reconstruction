import json
import hashlib
import cv2
import numpy as np
import pytest
from pose_reconstruction.prepare import prepare

@pytest.fixture
def setup_source(tmp_path):
    root=tmp_path/'data/raw/egoexo4d'; root.mkdir(parents=True)
    config={'dataset':'Ego-Exo4D','release':'v2','purpose':'setup','fps':30,'resolution':[32,24],'takes':[{'take_uid':'t','take_name':'demo','cameras':['cam01'],'frame_range':[0,2],'split':'train'}]}
    take={'take_uid':'t','take_name':'demo','root_dir':'takes/demo','capture_uid':'c','timesync_start_idx':0,'timesync_end_idx':3,'frame_aligned_videos':{'cam01':{'0':{'cam_id':'cam01','relative_path':'cam01.avi'}},'cam02':{'0':{'relative_path':'missing.avi'}}}}
    for name,data in [('takes.json',[take]),('captures.json',[{'capture_uid':'c','root_dir':'captures/demo'}]),('metadata.json',{'version':'v2','date':'240325'})]:
        (root/name).write_text(json.dumps(data))
    folder=root/'captures/demo'; folder.mkdir(parents=True)
    (folder/'timesync.csv').write_text('global_time,aria01_214-1_capture_timestamp_ns\n0,100\n1,200\n2,\n')
    folder=root/'takes/demo'; folder.mkdir(parents=True)
    writer=cv2.VideoWriter(str(folder/'cam01.avi'),cv2.VideoWriter_fourcc(*'MJPG'),30,(32,24))
    for value in (0,80,160): writer.write(np.full((24,32,3),value,dtype=np.uint8))
    writer.release()
    for kind in ('body','hand'):
        path=root/f'annotations/ego_pose/train/{kind}/annotation/t.json'; path.parent.mkdir(parents=True)
        record={'annotation2D':{'cam01':{'nose':{'x':1,'y':2,'placement':'manual'}}}} if kind=='body' else {}
        path.write_text(json.dumps({'0':[record,{}],'2':[]}))
    path=root/'annotations/ego_pose/train/camera_pose/t.json'; path.parent.mkdir(parents=True)
    path.write_text(json.dumps({'metadata':{'take_uid':'t'},'cam01':{'camera_intrinsics':[[1,0,0],[0,1,0],[0,0,1]],'camera_extrinsics':[[1,0,0,0],[0,1,0,0],[0,0,1,0]]}}))
    return tmp_path,root,config

def test_preparation_is_complete_deterministic_and_preserves_sources(setup_source):
    repo,root,config=setup_source
    before={p:hashlib.sha256(p.read_bytes()).hexdigest() for p in root.rglob('*') if p.is_file()}
    report=prepare(repo,config=config)
    assert report==prepare(repo,config=config)
    assert report['valid'] is True
    assert report['manifest']['source_version']=={'version':'v2','date':'240325'}
    assert len(report['manifest']['assets'])==8
    assert all(not a['path'].startswith(str(repo)) and len(a['sha256'])==64 for a in report['manifest']['assets'])
    body=report['inventory'][0]['annotations']['body']
    assert body['source_inventory']=={'kind':'body','frame_count':2,'record_count':2,'empty_record_count':1,'frame_range':[0,2]}
    assert len(body['inputs'])==len(body['ground_truth'])==2
    assert body['inputs'][1]['provenance']['record_position']==1
    assert body['manual_coverage']['totals']['retained_observations']==1
    times=report['inventory'][0]['frames']['cam01']
    assert times[0]['capture_timestamp']['value']==200
    assert times[1]['capture_timestamp']['reason']=='Capture timestamp cell is empty'
    assert 'boundary' in times[2]['capture_timestamp']['reason']
    assert before=={p:hashlib.sha256(p.read_bytes()).hexdigest() for p in before}


@pytest.mark.parametrize('problem,location',[
    ('missing_video','cam01.avi'),('unexpected_joint','unexpected joint'),
    ('capture_conflict','capture_uid'),('video_identity','cam_id'),
    ('camera_structure','camera_intrinsics'),('sync_range','synchronization'),
    ('duplicate_selection','duplicate take_uid'),('malformed_annotation','frame-keyed'),
])
def test_preparation_fails_with_actionable_source_errors(setup_source,problem,location):
    repo,root,config=setup_source
    if problem=='missing_video': (root/'takes/demo/cam01.avi').unlink()
    elif problem=='unexpected_joint':
        (root/'annotations/ego_pose/train/body/annotation/t.json').write_text('{"0":[{"annotation3D":{"alien":{"x":1,"y":2,"z":3}}}]}')
    elif problem=='capture_conflict':
        (root/'captures.json').write_text('[{"capture_uid":"c","root_dir":"a"},{"capture_uid":"c","root_dir":"b"}]')
    elif problem=='video_identity':
        path=root/'takes.json'; data=json.loads(path.read_text()); data[0]['frame_aligned_videos']['cam01']['0']['cam_id']='cam02'; path.write_text(json.dumps(data))
    elif problem=='camera_structure':
        (root/'annotations/ego_pose/train/camera_pose/t.json').write_text('{"cam01":{"camera_intrinsics":"broken"}}')
    elif problem=='sync_range':
        path=root/'takes.json'; data=json.loads(path.read_text()); data[0]['timesync_end_idx']=2; path.write_text(json.dumps(data))
    elif problem=='duplicate_selection': config['takes'].append(dict(config['takes'][0]))
    elif problem=='malformed_annotation': (root/'annotations/ego_pose/train/hand/annotation/t.json').write_text('[]')
    report=prepare(repo,config=config)
    assert report['valid'] is False
    assert any(location in e['reason'] for e in report['errors']), report['errors']
    assert all(e['source'] and e['reason'] for e in report['errors'])

def test_preparation_command_writes_processed_report_and_failure_exit(setup_source):
    import os
    import subprocess
    import sys
    repo,root,config=setup_source
    (repo/'selection.json').write_text(json.dumps(config))
    env=dict(os.environ, PYTHONPATH=str(__import__('pathlib').Path(__file__).resolve().parents[1]/'src'))
    command=[sys.executable,'-m','pose_reconstruction.prepare','--repository',str(repo),'--config','selection.json','--smoke']
    result=subprocess.run(command,env=env,capture_output=True,text=True)
    assert result.returncode==0, result.stderr
    path=repo/'data/processed/stage00/setup-inventory.json'
    first=path.read_bytes()
    assert json.loads(first)['valid'] is True
    result=subprocess.run(command,env=env,capture_output=True,text=True)
    assert result.returncode==0 and path.read_bytes()==first
    (root/'takes/demo/cam01.avi').unlink()
    result=subprocess.run(command,env=env,capture_output=True,text=True)
    assert result.returncode==1
    assert json.loads(path.read_text())['valid'] is False
    assert 'cam01.avi' in result.stdout
    with pytest.raises(ValueError): prepare(repo,config=config,output='data/raw/report.json')

def test_preparation_rejects_conflicting_take_names(setup_source):
    repo,root,config=setup_source
    path=root/'takes.json'; takes=json.loads(path.read_text())
    takes.append(dict(takes[0],take_uid='other'))
    path.write_text(json.dumps(takes))
    report=prepare(repo,config=config)
    assert report['valid'] is False
    assert 'conflicting take_name' in str(report['errors'])

def test_preparation_rejects_two_selected_camera_ids_for_one_video(setup_source):
    repo,root,config=setup_source
    config['takes'][0]['cameras'].append('cam02')
    path=root/'takes.json'; takes=json.loads(path.read_text())
    takes[0]['frame_aligned_videos']['cam02']['0']={'cam_id':'cam02','relative_path':'cam01.avi'}
    path.write_text(json.dumps(takes))
    camera=root/'annotations/ego_pose/train/camera_pose/t.json'
    camera_data=json.loads(camera.read_text()); camera_data['cam02']=camera_data['cam01']; camera.write_text(json.dumps(camera_data))
    report=prepare(repo,config=config)
    assert report['valid'] is False
    assert 'conflicting selected video sources' in str(report['errors'])

def test_research_inspection_reports_sample_counts_separately_from_inventory(setup_source):
    repo, root, config = setup_source
    report = prepare(repo, config=config, smoke=True)
    assert report['valid'] is True
    inspection = report['inspection']
    assert inspection['video_samples'][0]['shape'] == [24, 32, 3]
    assert inspection['video_samples'][0]['image_bytes'] == 2304
    body = inspection['annotation_samples'][0]
    assert body['kind'] == 'body'
    assert body['source_record_count'] == 2
    assert body['sampled_record_count'] == 1
    assert body['sample']['provenance']['record_position'] == 0
    assert inspection['annotation_samples'][1]['source_record_count'] == 2


@pytest.mark.parametrize('source,text,key', [
    ('annotations/ego_pose/train/body/annotation/t.json', '{"0":[{}],"0":[]}', '0'),
    ('annotations/ego_pose/train/body/annotation/t.json', '{"0":[{"annotation2D":{},"annotation2D":{}}]}', 'annotation2D'),
    ('annotations/ego_pose/train/body/annotation/t.json', '{"0":[{"annotation2D":{"cam01":{"nose":{},"nose":{}}}}]}', 'nose'),
    ('annotations/ego_pose/train/body/annotation/t.json', '{"0":[{"take_uid":"t","take_uid":"t"}]}', 'take_uid'),
    ('annotations/ego_pose/train/camera_pose/t.json', '{"cam01":{},"cam01":{}}', 'cam01'),
    ('metadata.json', '{"version":"wrong","version":"v2"}', 'version'),
    ('takes.json', '[{"take_uid":"lost","take_uid":"t"}]', 'take_uid'),
    ('captures.json', '[{"capture_uid":"lost","capture_uid":"c"}]', 'capture_uid'),
])
def test_duplicate_source_keys_fail_instead_of_losing_data(setup_source, source, text, key):
    from pose_reconstruction.dataset import Dataset
    repo, root, config = setup_source
    (root/source).write_text(text)
    report = prepare(repo, config=config)
    assert report['valid'] is False
    assert any(source in e['reason'] and 'duplicate' in e['reason'] and repr(key) in e['reason'] for e in report['errors']), report['errors']
    if '/body/' in source:
        with pytest.raises(ValueError, match='duplicate'):
            Dataset(root, config).annotation_inputs('demo', 'body')
    elif '/camera_pose/' in source:
        with pytest.raises(ValueError, match='duplicate'):
            Dataset(root, config).camera_metadata('demo', 'cam01', 0)
    elif source == 'takes.json':
        with pytest.raises(ValueError, match='duplicate'):
            Dataset(root, config)
    elif source == 'captures.json':
        with pytest.raises(ValueError, match='duplicate'):
            Dataset(root, config).frame_context('demo', 'cam01', 0)


def test_duplicate_configuration_keys_fail_with_source(setup_source):
    repo, root, config = setup_source
    path = repo/'selection.json'
    path.write_text('{"purpose":"lost","purpose":"setup"}')
    report = prepare(repo, config=path)
    assert report['valid'] is False
    assert 'selection.json' in str(report['errors']) and "duplicate object key 'purpose'" in str(report['errors'])
