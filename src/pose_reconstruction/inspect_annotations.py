"""Offline full-population inventory with a sampled annotation display."""
import argparse
import json
from .dataset import Dataset


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--root', default='data/raw/egoexo4d')
    parser.add_argument('--config')
    parser.add_argument('--manual-only', action='store_true', help='Retain only manual observations; preserve all source records')
    args = parser.parse_args()
    dataset = Dataset(args.root, args.config)
    output = []
    for take in dataset.list_takes():
        for kind in ('body', 'hand'):
            records = dataset.annotation_inputs(take, kind, manual_only=args.manual_only)
            output.append({'take': take, 'inventory': dataset.annotation_inventory(take, kind), 'coverage': dataset.placement_coverage(take, kind, manual_only=args.manual_only), 'sample': records[:1]})
    print(json.dumps(output, indent=2, allow_nan=False))


if __name__ == '__main__':
    main()
