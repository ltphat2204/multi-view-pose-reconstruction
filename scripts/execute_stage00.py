"""Execute the Stage 00 notebook in a fresh current-environment kernel.

Run from the checkout: python scripts/execute_stage00.py [--repository SOURCE_REPO]
Writes only ignored processed outputs. Hashes the full raw tree before/after.
"""
import argparse
import hashlib
import json
import os
from pathlib import Path
import sys

import nbformat
from nbclient import NotebookClient
from jupyter_client import KernelManager


def hashes(root):
    result = {}
    for path in sorted(root.rglob('*')):
        if path.is_file():
            digest = hashlib.sha256()
            with path.open('rb') as stream:
                for chunk in iter(lambda: stream.read(1024 * 1024), b''):
                    digest.update(chunk)
            result[path.relative_to(root).as_posix()] = digest.hexdigest()
    return result


def main():
    checkout = Path(__file__).resolve().parents[1]
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--repository', type=Path, default=checkout)
    args = parser.parse_args()
    repository = args.repository.resolve()
    root = repository / 'data/raw/egoexo4d'
    if not root.is_dir():
        parser.error(f'Missing {root}; download the fixed subset with the official CLI first')
    before = hashes(root)
    # A minimal environment prevents inherited download tokens/config paths entering the kernel.
    env = {k: v for k, v in os.environ.items() if k.upper() in {
        'SYSTEMROOT', 'WINDIR', 'PATH', 'TEMP', 'TMP', 'USERPROFILE', 'APPDATA',
        'LOCALAPPDATA', 'HOMEDRIVE', 'HOMEPATH', 'COMSPEC', 'PATHEXT',
    }}
    env.update(STAGE00_REPOSITORY=str(repository), MPLBACKEND='Agg')
    manager = KernelManager(kernel_name='python3')
    manager.kernel_spec.argv = [sys.executable, '-m', 'ipykernel_launcher', '-f', '{connection_file}']
    notebook = nbformat.read(checkout / 'notebooks/research.ipynb', as_version=4)
    client = NotebookClient(notebook, km=manager, timeout=900, resources={'metadata': {'path': str(checkout)}})
    destination = repository / 'data/processed/stage00'
    destination.mkdir(parents=True, exist_ok=True)
    completed = False
    try:
        client.execute(env=env)
        nbformat.write(notebook, destination / 'research-executed.ipynb')
        completed = True
    finally:
        if manager.has_kernel:
            manager.shutdown_kernel(now=True)
        after = hashes(root)
        unchanged = before == after
        evidence = {'notebook_completed': completed, 'python': sys.executable, 'raw_file_count': len(before), 'raw_unchanged': unchanged, 'raw_sha256': before, 'kernel_credentials_environment': 'allowlist; no download credential variables', 'network_guard': 'Python socket connect/connect_ex/create_connection/getaddrinfo denied in kernel; guard probe asserted'}
        (destination / 'execution-evidence.json').write_text(json.dumps(evidence, indent=2) + '\n')
        if not unchanged:
            raise RuntimeError('Raw source tree changed during workflow; inspect execution-evidence.json')
    print(json.dumps({k: v for k, v in evidence.items() if k != 'raw_sha256'}, indent=2))


if __name__ == '__main__':
    main()
