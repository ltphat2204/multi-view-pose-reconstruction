"""Read-only access to the local Ego-Exo4D setup subset."""
import copy
import json
from pathlib import Path


class Dataset:
    """Open local sources. ``root`` is the directory containing takes.json."""

    def __init__(self, root, config=None):
        self.root = Path(root)
        if config is None:
            config = Path(__file__).resolve().parents[2] / 'configs' / 'stage00.json'
        self.config = copy.deepcopy(config) if isinstance(config, dict) else json.loads(Path(config).read_text())
        self._takes = json.loads((self.root / 'takes.json').read_text())

    def list_takes(self):
        return tuple(t['take_name'] for t in self.config['takes'])

    def take(self, take):
        selection = next((t for t in self.config['takes'] if take in (t['take_uid'], t['take_name'])), None)
        if selection is None:
            raise ValueError(f'Unknown selected take: {take}')
        matches = [t for t in self._takes if t['take_uid'] == selection['take_uid']]
        if len(matches) != 1 or matches[0]['take_name'] != selection['take_name']:
            raise ValueError(f'takes.json: missing or conflicting take {take}')
        metadata = matches[0]
        videos = {}
        for camera in selection['cameras']:
            try:
                video = metadata['frame_aligned_videos'][camera]['0']
                source = (Path(metadata['root_dir']) / video['relative_path']).as_posix()
            except (KeyError, TypeError) as error:
                raise ValueError(f'takes.json: missing selected video {take}/{camera}') from error
            videos[camera] = {'source': source, 'metadata': copy.deepcopy(video)}
        return {'selection': copy.deepcopy(selection), 'metadata': copy.deepcopy(metadata), 'source': 'takes.json', 'videos': videos}

    def _selected_frame(self, take, camera, frame):
        selected = self.take(take)
        if camera not in selected['videos']:
            raise ValueError(f'Unknown selected camera: {take}/{camera}')
        start, end = selected['selection']['frame_range']
        if isinstance(frame, bool) or not isinstance(frame, int) or not start <= frame <= end:
            raise ValueError(f'Out-of-range frame {frame}: {take}/{camera}, expected {start}..{end}')
        return selected

    def read_frame(self, take, camera, frame):
        """Return one native-size RGB uint8 H×W×3 image; seek without retaining a sequence."""
        import cv2
        selected = self._selected_frame(take, camera, frame)
        source = selected['videos'][camera]['source']
        path = self.root / source
        if not path.is_file():
            raise FileNotFoundError(f'Missing selected video: {source}')
        capture = cv2.VideoCapture(str(path))
        try:
            capture.set(cv2.CAP_PROP_POS_FRAMES, frame)
            ok, image = capture.read()
            if not ok:
                raise ValueError(f'Cannot decode frame {frame}: {source}')
            fps = capture.get(cv2.CAP_PROP_FPS)
            return {'image': cv2.cvtColor(image, cv2.COLOR_BGR2RGB), 'image_space': 'original_video', 'source': source, 'take_uid': selected['selection']['take_uid'], 'camera': camera, 'frame_number': frame, 'video_relative_time_seconds': frame / fps if fps > 0 else None}
        finally:
            capture.release()

    def camera_metadata(self, take, camera, frame):
        """Return source camera fields, without asserting numerical geometry conventions."""
        selected = self._selected_frame(take, camera, frame)
        selection = selected['selection']
        source = f"annotations/ego_pose/{selection['split']}/camera_pose/{selection['take_uid']}.json"
        metadata = json.loads((self.root / source).read_text())
        if camera not in metadata:
            raise ValueError(f'{source}: missing camera {camera}')
        return {'metadata': metadata[camera], 'source': source, 'take_uid': selection['take_uid'], 'camera': camera, 'frame_number': frame}

    def annotation_inputs(self, take, kind, *, manual_only=False):
        """Every 2D annotation record; no 3D reference fields are returned."""
        from .annotations import load_records
        records = load_records(self, take, kind)
        if manual_only:
            for record in records:
                for view in record['views'].values():
                    for skeleton in view.values():
                        for joint in skeleton['joints']:
                            if joint['placement'] != 'manual':
                                joint['available'] = False
                                joint['coordinates'] = None
        return records

    def ground_truth(self, take, kind):
        """Every reference record, exposed independently of annotation input."""
        from .annotations import load_records
        return load_records(self, take, kind, reference=True)

    def annotation_inventory(self, take, kind):
        """Full unfiltered record population, including empty records."""
        from .annotations import inventory
        return inventory(self, take, kind)

    def placement_coverage(self, take, kind, *, manual_only=False):
        """Count 2D observations by source placement, view and anatomical skeleton."""
        from .annotations import placement_coverage
        return placement_coverage(self, take, kind, manual_only=manual_only)
