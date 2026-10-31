#!/usr/bin/env python3
"""Stage a complete skill batch, retain replaced folders, and roll back failures."""
from pathlib import Path
import shutil
import argparse
import hashlib
import json
import os
import re
import stat
import subprocess
import tempfile

ROOT = Path(__file__).resolve().parents[1]
RUNTIME_OWNERS = {'godot-game-production', 'game-implementation', 'game-qa', 'game-build-delivery'}

# Never ship compiled artifacts or VCS/editor metadata into the target.
IGNORE = shutil.ignore_patterns(
    '__pycache__', '*.py[cod]', '*$py.class',
    '.venv', 'venv', 'env',
    '.git', '.gitignore',
    '.idea', '.vscode', '*.swp', '*~',
    'build', 'dist', '*.egg-info',
    '.DS_Store', 'Thumbs.db', 'desktop.ini',
)


def is_link(path):
    if path.is_symlink():
        return True
    if os.name != 'nt':
        return False
    try:
        # lstat exposes junction tags on supported Python versions before 3.12.
        return path.lstat().st_reparse_tag == stat.IO_REPARSE_TAG_MOUNT_POINT
    except FileNotFoundError:
        return False


def validate_source(source):
    skills = sorted(p for p in (source / 'skills').iterdir() if p.is_dir())
    if not skills:
        raise ValueError('No skill directories found')
    for skill in skills:
        if not re.fullmatch(r'[a-z0-9]+(?:-[a-z0-9]+)*', skill.name):
            raise ValueError(f'Invalid skill folder: {skill}')
        if any(is_link(p) for p in [skill, *skill.rglob('*')]):
            raise ValueError(f'Linked source files/directories are not supported: {skill}')
        text = (skill / 'SKILL.md').read_text(encoding='utf-8-sig')
        header = re.match(r'\A---\n(.*?)\n---(?:\n|$)', text, re.S)
        if not header or not re.search(rf'^name: {re.escape(skill.name)}\s*$', header[1], re.M) or not re.search(r'^description: \S', header[1], re.M):
            raise ValueError(f'Invalid skill identity/description: {skill}')
    validate_catalog(source, skills)
    return skills


def task_metadata(header):
    """Read this package's restricted metadata block, not arbitrary YAML."""
    values, active, seen, keys = {}, False, False, set()
    for line in header.splitlines():
        if not line.strip() or line.lstrip().startswith('#'):
            continue
        if '\t' in line[:len(line) - len(line.lstrip())]:
            raise ValueError('Task metadata requires spaces for indentation')
        if not line.startswith(' '):
            active = False
            if re.match(r'^metadata\s*:', line):
                if seen or not re.fullmatch(r'metadata:\s*(?:#.*)?', line):
                    raise ValueError('Task metadata requires one block mapping')
                active, seen = True, True
            continue
        if not active:
            continue
        indent = len(line) - len(line.lstrip(' '))
        if indent > 2:
            continue  # Nested history is not a direct metadata field.
        match = re.fullmatch(r'  ([a-z][a-z0-9_-]*):\s*(.*?)\s*', line)
        if indent != 2 or not match:
            raise ValueError('Task metadata requires plain direct keys with two-space indentation')
        key, scalar = match.groups()
        if key in keys:
            raise ValueError('Duplicate task metadata field: ' + key)
        keys.add(key)
        if key in ('role', 'owner'):
            value = re.fullmatch(r'''(?:([a-z0-9-]+)|'([a-z0-9-]+)'|"([a-z0-9-]+)")(?:\s+#.*)?''', scalar)
            if not value:
                raise ValueError('Duplicate or unsupported task metadata field: ' + key)
            values[key] = next(v for v in value.groups() if v is not None)
    return values


def validate_catalog(source, skills):
    """Validate the optional owner/task registry before any installation mutation."""
    path = Path(source) / 'task-catalog.json'
    if not path.exists():
        return None  # Standalone skills and older packages remain usable.
    if is_link(path):
        raise ValueError('Linked task catalog is not supported')
    data = json.loads(path.read_text(encoding='utf-8-sig'))
    if not isinstance(data, dict) or type(data.get('format')) is not int or data['format'] != 1:
        raise ValueError('Unsupported task catalog format')
    owners, tasks = data.get('owners'), data.get('tasks')
    if not isinstance(owners, list) or not all(isinstance(n, str) for n in owners) or len(set(owners)) != len(owners):
        raise ValueError('Invalid or duplicate catalog owners')
    if not isinstance(tasks, list):
        raise ValueError('Invalid task catalog entries')
    names = []
    for task in tasks:
        if not isinstance(task, dict) or set(task) != {'name', 'owner', 'intent', 'runtime_tool'}:
            raise ValueError('Invalid task catalog fields')
        if not isinstance(task['name'], str) or task['owner'] not in owners:
            raise ValueError('Task has an unknown owner')
        if task['intent'] not in ('production', 'validation', 'validation-plan') or type(task['runtime_tool']) is not bool:
            raise ValueError('Invalid task intent/tool requirement')
        if task['owner'] == 'game-qa' and task['intent'] == 'production':
            raise ValueError('QA task cannot claim production intent')
        if task['owner'] == 'godot-game-production' and task['intent'] != 'production':
            raise ValueError('Godot production task cannot claim independent validation intent')
        names.append(task['name'])
    if len(names) != len(set(names)) or set(names) & set(owners):
        raise ValueError('Duplicate task or task/owner collision')
    if set(owners) | set(names) != {skill.name for skill in skills}:
        raise ValueError('Task catalog does not match actual skill directories')
    by_name = {task['name']: task for task in tasks}
    for skill in skills:
        header = re.match(r'\A---\n(.*?)\n---', (skill / 'SKILL.md').read_text(encoding='utf-8-sig'), re.S)[1]
        metadata = task_metadata(header)
        is_task = metadata.get('role') == 'task'
        if skill.name in by_name:
            task = by_name[skill.name]
            if not is_task or metadata.get('owner') != task['owner']:
                raise ValueError(f'Task metadata disagrees with catalog: {skill.name}')
        elif is_task:
            raise ValueError(f'Owner mislabeled as a task: {skill.name}')
    return data


def fingerprints(root):
    """Hash exactly the files copytree includes, respecting ignored directories."""
    result = {}
    def walk(folder):
        children = list(folder.iterdir())
        ignored = set(IGNORE(str(folder), [p.name for p in children]))
        for path in children:
            if path.name in ignored:
                continue
            if path.is_dir():
                walk(path)
            elif path.is_file():
                result[path.relative_to(root).as_posix()] = hashlib.sha256(path.read_bytes()).hexdigest()
    walk(root)
    return result


def effective_fingerprints(source, skill):
    """Resolve compact shared sources or an already self-contained skill."""
    expected = fingerprints(skill)
    helper = source / 'tools/runtime_evidence.py'
    catalog_path = source / 'task-catalog.json'
    catalog = json.loads(catalog_path.read_text(encoding='utf-8-sig')) if catalog_path.exists() else None
    task = next((item for item in catalog['tasks'] if item['name'] == skill.name), None) if catalog else None
    key = 'scripts/runtime_evidence.py'
    required = task['runtime_tool'] if task else skill.name in RUNTIME_OWNERS and (catalog is not None or helper.exists())
    if task and not required and key in expected:
        raise ValueError(f'Undeclared runtime helper: {skill.name}')
    if required and (not helper.is_file() or key not in expected):
        raise ValueError(f'Missing runtime helper: {skill.name}')
    if helper.is_file() and key in expected:
        if is_link(helper) or hashlib.sha256(helper.read_bytes()).hexdigest() != expected[key]:
            raise ValueError(f'Stale or linked runtime helper: {skill.name}')
    for group in ('references', 'templates'):
        folder = source / group
        if not folder.exists():
            continue
        if any(is_link(p) for p in [folder, *folder.rglob('*')]):
            raise ValueError(f'Linked shared resources are not supported: {folder}')
        for relative, digest in fingerprints(folder).items():
            key = f'{group}/{relative}'
            if key in expected and expected[key] != digest:
                raise ValueError(f'Stale bundled resource: {skill.name}/{key}')
            expected[key] = digest
    text = (skill / 'SKILL.md').read_text(encoding='utf-8-sig')
    for relative in re.findall(r'`((?:references|templates|scripts)/[\w./-]+\.(?:md|yaml|json|py|gd))`', text):
        if relative not in expected:
            raise ValueError(f'Missing skill resource: {skill.name}/{relative}')
    return expected


def inherit_target_permissions(path):
    """Do not carry a private Windows staging DACL into a discoverable skill."""
    if os.name == 'nt':
        subprocess.run(['icacls.exe', str(path), '/reset', '/T', '/Q'],
                       check=True, capture_output=True)


def install(source, target, replace=False, only=None):
    source, target = Path(source).resolve(), Path(target).expanduser().resolve()
    if source == target or source.is_relative_to(target) or target.is_relative_to(source):
        raise ValueError('Source package and target must not overlap')
    skills = validate_source(source)
    if only is not None:
        names = {s.name for s in skills}
        if only not in names:
            raise ValueError(f'Unknown skill: {only}')
        skills = [s for s in skills if s.name == only]
    expected = {s.name: effective_fingerprints(source, s) for s in skills}
    if target.exists() and not target.is_dir():
        raise ValueError(f'Target is not a directory: {target}')
    conflicts = []
    for skill in skills:
        dst = target / skill.name
        if is_link(dst) or (dst.exists() and not dst.is_dir()):
            raise ValueError(f'Target skill must be a regular directory: {dst}')
        if dst.exists():
            conflicts.append(skill.name)
    if conflicts and not replace:
        raise FileExistsError('Existing skills (unchanged): ' + ', '.join(conflicts) + '; use --replace only to authorize replacement')

    target.parent.mkdir(parents=True, exist_ok=True)
    transaction = Path(tempfile.mkdtemp(prefix=f'.{target.name}-install-', dir=target.parent)).resolve()
    stage, backup, failed = (transaction / n for n in ('staged', 'backup', 'failed'))
    for folder in (stage, backup, failed):
        folder.mkdir()
    journal = {'target': str(target), 'source': str(source), 'skills': [s.name for s in skills],
               'conflicts': conflicts, 'installed': [], 'backed_up': [], 'status': 'STAGING'}

    def save():
        # Append snapshots: preserve earlier records without repeatedly replacing
        # a file that a Windows indexer/antivirus may still have open.
        with (transaction / 'transaction.jsonl').open('a', encoding='utf-8') as handle:
            handle.write(json.dumps(journal) + '\n')

    def move(src, dst):
        # Both resolved endpoints must remain in the named target or this transaction.
        for path in (src, dst):
            resolved = path.resolve()
            if not (resolved.is_relative_to(target) or resolved.is_relative_to(transaction)):
                raise ValueError(f'Move outside installation boundary: {path}')
        if dst.exists() or is_link(dst):
            raise FileExistsError(f'Refusing to overwrite during move: {dst}')
        src.rename(dst)

    save()
    print(f'Transaction and recovery record: {transaction}', flush=True)
    try:
        for skill in skills:
            shutil.copytree(skill, stage / skill.name, ignore=IGNORE)
            for group in ('references', 'templates'):
                shared = source / group
                if shared.exists():
                    for relative in fingerprints(shared):
                        dst = stage / skill.name / group / relative
                        if not dst.exists():
                            dst.parent.mkdir(parents=True, exist_ok=True)
                            shutil.copy2(shared / relative, dst)
            if expected[skill.name] != fingerprints(stage / skill.name):
                raise OSError(f'Staged content mismatch: {skill.name}')
        journal['status'] = 'COMMITTING'
        save()
        target.mkdir(parents=True, exist_ok=True)
        for skill in skills:
            dst = target / skill.name
            if is_link(dst):
                raise ValueError(f'Target changed to a link: {dst}')
            if dst.exists():
                if skill.name not in conflicts:
                    raise FileExistsError(f'Target appeared during staging: {dst}')
                move(dst, backup / skill.name)
                journal['backed_up'].append(skill.name)
                save()
            move(stage / skill.name, dst)
            journal['installed'].append(skill.name)
            save()
        for skill in skills:
            # Only newly committed folders: preserve target-root/unrelated ACLs.
            # Journal already lists them, so failure follows ordinary rollback.
            inherit_target_permissions(target / skill.name)
            if fingerprints(target / skill.name) != expected[skill.name]:
                raise OSError(f'Installed content mismatch: {skill.name}')
        (transaction / 'install-manifest.json').write_text(json.dumps({
            'target': str(target), 'source': str(source),
            'file_hashes': expected,
        }, indent=2), encoding='utf-8')
        journal['status'] = 'COMPLETE'
        save()
    except Exception as error:
        recovery_errors = []
        for name in reversed(journal['installed']):
            try:
                move(target / name, failed / name)
            except Exception as failure:
                recovery_errors.append(str(failure))
        for name in reversed(journal['backed_up']):
            try:
                move(backup / name, target / name)
            except Exception as failure:
                recovery_errors.append(str(failure))
        journal['status'] = 'RECOVERY_REQUIRED' if recovery_errors else 'ROLLED_BACK'
        journal['error'] = str(error)
        journal['recovery_errors'] = recovery_errors
        try:
            save()
        except OSError as failure:
            recovery_errors.append(f'Cannot update recovery record: {failure}')
        raise RuntimeError(f'Installation failed; {journal["status"]}. Retained recovery directory: {transaction}. {error}. {recovery_errors}') from error
    return transaction


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--target', type=Path, required=True)
    parser.add_argument('--replace', action='store_true', help='Authorize replacement of existing names, retaining backups')
    parser.add_argument('--skill', help='Install one named skill with its self-contained resources')
    args = parser.parse_args()
    try:
        recovery = install(ROOT, args.target, args.replace, args.skill)
    except (OSError, ValueError, RuntimeError) as error:
        parser.exit(1, f'{error}\n')
    print(f'Installed skills to {args.target.expanduser().resolve()}; backups/record: {recovery}')


if __name__ == '__main__':
    main()
