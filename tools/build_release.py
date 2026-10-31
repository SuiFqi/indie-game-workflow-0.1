#!/usr/bin/env python3
"""Build a compact ZIP with relative hashes; retain private skill resources."""
from pathlib import Path
import argparse
import hashlib
import json
import zipfile
from install_skills import ROOT, fingerprints, effective_fingerprints, validate_source


def verify(archive_path):
    archive_path = Path(archive_path)
    with zipfile.ZipFile(archive_path) as archive:
        names = archive.namelist()
        manifests = [name for name in names if name.endswith('/package-manifest.json')]
        if len(manifests) != 1 or len(names) != len(set(names)):
            raise ValueError('Expected one package manifest and unique archive entries')
        entry = manifests[0]
        prefix = entry.removesuffix('package-manifest.json')
        manifest = json.loads(archive.read(entry))
        expected = {prefix + name for name in manifest['file_hashes']} | {entry}
        if set(names) != expected:
            raise ValueError('Release file inventory differs from package-manifest.json')
        for name, digest in manifest['file_hashes'].items():
            if hashlib.sha256(archive.read(prefix + name)).hexdigest() != digest:
                raise ValueError(f'Release content hash mismatch: {name}')
    return {'files': len(names), 'verified_files': len(manifest['file_hashes']),
            'sha256': hashlib.sha256(archive_path.read_bytes()).hexdigest()}


def build(source, destination):
    source, destination = Path(source).resolve(), Path(destination).resolve()
    if destination.is_relative_to(source):
        raise ValueError('Release output must be outside the source directory')
    skills = validate_source(source)
    for skill in skills:
        effective_fingerprints(source, skill)
    files = fingerprints(source)
    payload = {}
    omitted = 0
    for relative in sorted(files):
        if relative == 'package-manifest.json':
            continue
        parts = Path(relative).parts
        if len(parts) >= 4 and parts[0] == 'skills' and parts[2] in ('references', 'templates'):
            shared = Path(*parts[2:]).as_posix()
            if shared in files and files[shared] == files[relative]:
                omitted += 1
                continue
        payload[relative] = (source / relative).read_bytes()
    manifest = {'format': 1, 'layout': 'compact-shared-resources',
                'skills': [s.name for s in skills],
                'file_hashes': {p: hashlib.sha256(data).hexdigest() for p, data in payload.items()}}
    payload['package-manifest.json'] = json.dumps(manifest, indent=2, ensure_ascii=False).encode('utf-8')
    destination.parent.mkdir(parents=True, exist_ok=True)
    with zipfile.ZipFile(destination, 'x', zipfile.ZIP_DEFLATED, compresslevel=9) as archive:
        for relative, data in payload.items():
            archive.writestr(f'{source.name}/{relative}', data)
    verify(destination)
    return {'files': len(payload), 'omitted_identical_copies': omitted,
            'bytes': destination.stat().st_size,
            'sha256': hashlib.sha256(destination.read_bytes()).hexdigest()}


if __name__ == '__main__':
    parser = argparse.ArgumentParser(description=__doc__)
    action = parser.add_mutually_exclusive_group(required=True)
    action.add_argument('--output', type=Path, help='Build a new compact ZIP; existing paths are refused')
    action.add_argument('--verify', type=Path, help='Verify an existing compact ZIP without changing it')
    args = parser.parse_args()
    result = verify(args.verify) if args.verify is not None else build(ROOT, args.output)
    print(json.dumps(result, indent=2))
