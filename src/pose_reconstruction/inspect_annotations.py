"""Offline full-population inventory with a sampled annotation display."""
import argparse
import json
from .dataset import Dataset


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--root', default='data/raw/egoexo4d')
    parser.add_argument('--config')
    args = parser.parse_args()
    dataset = Dataset(args.root, args.config)
    output = []
    for take in dataset.list_takes():
        for kind in ('body', 'hand'):
            records = dataset.annotation_inputs(take, kind)
            output.append({'take': take, 'inventory': dataset.annotation_inventory(take, kind), 'sample': records[:1]})
    print(json.dumps(output, indent=2, allow_nan=False))


if __name__ == '__main__':
    main()
