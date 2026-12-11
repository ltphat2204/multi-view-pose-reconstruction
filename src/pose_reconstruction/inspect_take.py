"""Offline selected-take inspection: python -m pose_reconstruction.inspect_take."""
import argparse
import json
from .dataset import Dataset


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--root', default='data/raw/egoexo4d')
    parser.add_argument('--config', default=None)
    parser.add_argument('--take', default='cmu_bike02_4')
    parser.add_argument('--frame', type=int, default=0)
    args = parser.parse_args()
    dataset = Dataset(args.root, args.config)
    selected = dataset.take(args.take)
    views = {}
    for camera in selected['videos']:
        frame = dataset.read_frame(args.take, camera, args.frame)
        views[camera] = {key: value for key, value in frame.items() if key != 'image'}
        views[camera]['image_shape'] = list(frame['image'].shape)
        views[camera]['frame_context'] = dataset.frame_context(args.take, camera, args.frame)
        views[camera]['camera_metadata'] = dataset.camera_metadata(args.take, camera, args.frame)
    print(json.dumps({'selected_takes': dataset.list_takes(), 'take': selected, 'frames': views}, indent=2))


if __name__ == '__main__':
    main()
