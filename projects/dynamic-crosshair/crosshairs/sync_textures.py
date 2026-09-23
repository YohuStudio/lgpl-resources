"""Rebuild or verify the unchanged Bedrock textures from the pinned source images."""
import argparse
import hashlib
import json
from pathlib import Path


def run():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--check', action='store_true')
    args = parser.parse_args()
    root = Path(__file__).resolve().parent
    manifest = json.loads((root / 'styles.json').read_text(encoding='utf-8'))
    for entry in manifest['textures']:
        source = (root / 'upstream' / entry['upstream_path']).resolve()
        target = (root / 'src' / entry['path']).resolve()
        if not source.is_relative_to(root / 'upstream') or not target.is_relative_to(root / 'src'):
            raise ValueError('Texture path leaves its component directory')
        data = source.read_bytes()
        if hashlib.sha256(data).hexdigest() != entry['sha256']:
            raise ValueError('Source hash mismatch: ' + entry['id'])
        if args.check:
            if target.read_bytes() != data:
                raise ValueError('Output mismatch: ' + entry['id'])
        else:
            target.parent.mkdir(parents=True, exist_ok=True)
            target.write_bytes(data)
    print('OK: %d unchanged textures' % len(manifest['textures']))


if __name__ == '__main__':
    run()
