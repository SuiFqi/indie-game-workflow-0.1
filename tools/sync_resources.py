#!/usr/bin/env python3
"""Refresh bundled resources from this package's root, never from installed skills."""
from pathlib import Path
import re
import shutil
from install_skills import RUNTIME_OWNERS, validate_source, validate_catalog

ROOT = Path(__file__).resolve().parents[1]


def sync(root=ROOT):
    root = Path(root).resolve()
    skills = validate_source(root)
    catalog = validate_catalog(root, skills)
    if catalog is not None:
        shutil.copyfile(root / 'task-catalog.json', root / 'references/task-catalog.json')
    # Generate the standalone identity from the package's single version source.
    manifest = root / 'workflow-manifest.yaml'
    if manifest.is_file():
        match = re.search(r'''(?m)^version:\s*['"]?([0-9]+(?:\.[0-9]+)+)['"]?\s*$''',
                          manifest.read_text(encoding='utf-8-sig'))
        if not match:
            raise ValueError('Missing numeric package version in workflow-manifest.yaml')
        shutil.copyfile(manifest, root / 'references/workflow-manifest.yaml')
    runtime_tasks = {task['name'] for task in catalog['tasks'] if task['runtime_tool']} if catalog else set()
    for skill in skills:
        for name in ('references', 'templates'):
            destination = skill / name
            if destination.is_symlink() or not destination.resolve().is_relative_to(root):
                raise ValueError(f'Resource destination escapes package: {destination}')
            destination.mkdir(exist_ok=True)
            source_files = {p.name for p in (root / name).iterdir() if p.is_file()}
            # The domain method is maintained per skill, not a shared resource.
            private = {'applied-methods.md'} if name == 'references' else set()
            extras = {p.name for p in destination.iterdir()} - source_files - private
            if extras:
                raise ValueError(f'Review stale bundled resources before synchronization: {destination}: {sorted(extras)}')
            for source in (root / name).iterdir():
                if source.is_file():
                    target = destination / source.name
                    if target.is_symlink() or not target.resolve().is_relative_to(root):
                        raise ValueError(f'Resource target escapes package: {target}')
                    shutil.copyfile(source, target)
        helper = root / 'tools/runtime_evidence.py'
        if helper.is_file() and (skill.name in runtime_tasks or skill.name in RUNTIME_OWNERS):
            destination = skill / 'scripts'
            if destination.is_symlink() or not destination.resolve().is_relative_to(root):
                raise ValueError(f'Script destination escapes package: {destination}')
            destination.mkdir(exist_ok=True)
            target = destination / helper.name
            if target.is_symlink() or not target.resolve().is_relative_to(root):
                raise ValueError(f'Script target escapes package: {target}')
            shutil.copyfile(helper, target)


if __name__ == '__main__':
    sync()
    print('Refreshed skill-local references and templates from package root.')
