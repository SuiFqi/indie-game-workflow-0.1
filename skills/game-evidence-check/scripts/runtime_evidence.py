#!/usr/bin/env python3
"""Run bounded checks, capture Godot frames, and detect changed evidence inputs."""
import argparse
from datetime import datetime, timezone
import hashlib
import json
import math
import os
from pathlib import Path
import re
import signal
import struct
import subprocess
import sys

EXIT = {'PASS': 0, 'CURRENT': 0, 'FAIL': 1, 'STALE': 1, 'NOT_RUN': 2, 'INCONCLUSIVE': 3}
MARKER = 'GAME_CHECK_RESULT '
ENGINE_ERROR = re.compile(r"(?m)^(?:SCRIPT ERROR:|ERROR:.*(?:Failed to load|Can't run project))")


def inside(root, name):
    path = (root / name).resolve()
    if not path.is_relative_to(root):
        raise ValueError(f'Path leaves project: {name}')
    return path


def digest(path):
    with path.open('rb') as stream:
        value = hashlib.sha256()
        for chunk in iter(lambda: stream.read(1024 * 1024), b''):
            value.update(chunk)
        return value.hexdigest()


def identities(root, names):
    result = {}
    for name in names:
        path = inside(root, name)
        relative = path.relative_to(root).as_posix()
        if relative in result or not path.is_file():
            raise ValueError(f'Duplicate or missing file: {name}')
        result[relative] = digest(path)
    if not result:
        raise ValueError('At least one file is required')
    return result


def write_new(path, data):
    path.parent.mkdir(parents=True, exist_ok=True)
    with path.open('x', encoding='utf-8') as stream:
        json.dump(data, stream, ensure_ascii=False, indent=2)
        stream.write('\n')


def check(root, record):
    try:
        if type(record.get('format')) is not int or record['format'] != 1:
            raise ValueError('Unknown evidence format')
        changes = []
        for group in ('sources', 'proof'):
            entries = record.get(group)
            if not isinstance(entries, dict) or not entries:
                raise ValueError(f'Missing {group} inventory')
            for relative, expected in entries.items():
                if not isinstance(expected, str) or not re.fullmatch('[0-9a-f]{64}', expected):
                    raise ValueError('Invalid SHA-256')
                path = inside(root, relative)
                if not path.is_file() or digest(path) != expected:
                    changes.append(f'{group}:{relative}')
        status = 'STALE' if changes else 'CURRENT'
        return {'status': status, 'freshness': status, 'changed': changes,
                'limit': 'Content identity only; no correctness, environment or approval verdict.'}
    except (ValueError, OSError, TypeError, AttributeError) as error:
        return {'status': 'INCONCLUSIVE', 'reason': str(error)}


def execute(command, root, log, timeout):
    process = None
    timed_out = False
    try:
        with log.open('xb') as stream:
            options = {'creationflags': subprocess.CREATE_NEW_PROCESS_GROUP} if os.name == 'nt' else {'start_new_session': True}
            process = subprocess.Popen(command, cwd=root, stdout=stream, stderr=subprocess.STDOUT, **options)
            try:
                return {'exit_code': process.wait(timeout=timeout), 'timed_out': False, 'started': True}
            except subprocess.TimeoutExpired:
                timed_out = True
                if os.name == 'nt':
                    subprocess.run(['taskkill', '/PID', str(process.pid), '/T', '/F'],
                                   stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL, timeout=10)
                else:
                    os.killpg(process.pid, signal.SIGKILL)
                process.wait(timeout=10)
                return {'exit_code': process.returncode, 'timed_out': True, 'started': True}
    except (OSError, subprocess.SubprocessError) as error:
        if process is not None and process.poll() is None:
            process.kill()
            process.wait(timeout=10)
        return {'exit_code': None, 'timed_out': timed_out, 'started': process is not None,
                'launch_or_cleanup_error': str(error)}


def judge(run, text, mode):
    if run.get('timed_out'):
        return 'FAIL', 'Process exceeded the declared timeout'
    if run.get('launch_or_cleanup_error'):
        return ('INCONCLUSIVE' if run.get('started') else 'NOT_RUN'), run['launch_or_cleanup_error']
    if run['exit_code'] != 0 or ENGINE_ERROR.search(text):
        return 'FAIL', 'Nonzero exit or reported engine script/load error'
    if mode == 'process':
        return 'PASS', 'Process completed; this does not establish gameplay correctness'
    markers = [line[len(MARKER):] for line in text.splitlines() if line.startswith(MARKER)]
    try:
        results = [json.loads(line) for line in markers]
        for counts in results:
            values = [counts[key] for key in ('total', 'passed', 'failed')]
            if any(type(value) is not int or value < 0 for value in values) or values[0] != values[1] + values[2]:
                raise ValueError('Inconsistent executed-case counts')
        if any(counts['failed'] for counts in results):
            return 'FAIL', 'Executed cases include failures'
        if len(results) != 1:
            return 'INCONCLUSIVE', 'Exactly one executed-case summary is required'
        if results[0]['total'] == 0:
            return 'NOT_RUN', 'Zero test cases executed'
        return 'PASS', f"Executed {results[0]['total']} cases; all passed"
    except (ValueError, KeyError, TypeError):
        return 'INCONCLUSIVE', 'Malformed executed-case summary'


def png_size(path):
    with path.open('rb') as stream:
        header = stream.read(24)
    if len(header) != 24 or header[:8] != b'\x89PNG\r\n\x1a\n' or header[12:16] != b'IHDR':
        raise ValueError(f'Invalid PNG header: {path.name}')
    width, height = struct.unpack('>II', header[16:24])
    if not width or not height:
        raise ValueError('Empty image')
    return [width, height]


def run_check(args, root):
    before = identities(root, args.source)
    out = inside(root, args.out)
    if out.exists():
        raise FileExistsError(f'Refusing to reuse evidence directory: {out}')
    if args.action == 'capture':
        if not (root / 'project.godot').is_file():
            raise ValueError('Godot project.godot is missing')
        scene = inside(root, args.scene)
        if not scene.is_file() or scene.suffix != '.tscn':
            raise ValueError('Capture requires an existing project .tscn scene')
        command = [args.godot, '--path', str(root), '--windowed', '--audio-driver', 'Dummy',
                   '--write-movie', str(out / 'frame.png'), '--quit-after', str(args.frames),
                   'res://' + scene.relative_to(root).as_posix()]
        mode = 'process'
    else:
        command = args.command[1:] if args.command[:1] == ['--'] else args.command
        if not command:
            raise ValueError('An explicit command argument list is required')
        mode = args.mode
    out.mkdir(parents=True, exist_ok=False)
    log = out / 'process.log'
    execution = execute(command, root, log, args.timeout)
    text = log.read_text(encoding='utf-8', errors='replace') if log.is_file() else ''
    result, reason = judge(execution, text, mode)
    media = []
    if args.action == 'capture':
        try:
            for path in sorted(out.glob('frame*.png')):
                media.append({'path': path.relative_to(root).as_posix(), 'size': png_size(path)})
            if result == 'PASS' and not media:
                result, reason = 'FAIL', 'No frame was produced'
        except ValueError as error:
            result, reason = 'FAIL', str(error)
    proof_files = [p.relative_to(root).as_posix() for p in sorted(out.iterdir()) if p.is_file()]
    record = {'format': 1, 'created_utc': datetime.now(timezone.utc).isoformat(),
              'kind': args.action, 'mode': mode, 'command': command, 'timeout_seconds': args.timeout,
              'criterion_result': result, 'reason': reason, 'execution': execution,
              'sources': before, 'proof': identities(root, proof_files),
              'visual_validation': 'NOT_RUN', 'media': media}
    record['tool_sha256'] = digest(Path(__file__))
    record['python_version'] = sys.version
    record['diagnostics'] = [line for line in text.splitlines() if 'ERROR:' in line or 'WARNING:' in line]
    freshness = check(root, record)
    record['identity_check_status'] = freshness['status']
    if 'freshness' in freshness:
        record['freshness'] = freshness['freshness']
    record['changed'] = freshness.get('changed', [])
    if freshness['status'] != 'CURRENT' and result == 'PASS':
        record['criterion_result'] = 'INCONCLUSIVE'
        record['reason'] = 'Inputs changed or could not be verified during the run'
    write_new(out / 'record.json', record)
    return record, EXIT[record['criterion_result']]


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    actions = parser.add_subparsers(dest='action', required=True)
    for action in ('run', 'capture', 'stamp', 'check'):
        sub = actions.add_parser(action)
        sub.add_argument('--project', required=True, type=Path)
        if action == 'check':
            sub.add_argument('--receipt', required=True)
        else:
            sub.add_argument('--source', action='append', required=True)
            sub.add_argument('--out', required=True)
        if action == 'stamp':
            sub.add_argument('--proof', action='append', required=True)
        if action in ('run', 'capture'):
            sub.add_argument('--timeout', type=float, default=60)
        if action == 'run':
            sub.add_argument('--mode', choices=('tests', 'process'), default='tests')
            sub.add_argument('command', nargs=argparse.REMAINDER)
        if action == 'capture':
            sub.add_argument('--godot', required=True)
            sub.add_argument('--scene', required=True)
            sub.add_argument('--frames', type=int, default=2)
    args = parser.parse_args()
    root = args.project.resolve()
    try:
        if not root.is_dir():
            raise ValueError('Project directory is missing')
        if args.action in ('run', 'capture') and (not math.isfinite(args.timeout) or args.timeout <= 0):
            raise ValueError('Timeout must be finite and positive')
        if args.action == 'capture' and args.frames <= 0:
            raise ValueError('Frames must be positive')
        if args.action == 'check':
            receipt = inside(root, args.receipt)
            if not receipt.is_file():
                result = {'status': 'NOT_RUN', 'reason': 'Receipt does not exist'}
            else:
                result = check(root, json.loads(receipt.read_text(encoding='utf-8')))
            code = EXIT[result['status']]
        elif args.action == 'stamp':
            result = {'format': 1, 'created_utc': datetime.now(timezone.utc).isoformat(),
                      'kind': 'identity-only', 'validation': 'NOT_RUN',
                      'sources': identities(root, args.source), 'proof': identities(root, args.proof)}
            output = inside(root, args.out)
            if output.relative_to(root).as_posix() in {*result['sources'], *result['proof']}:
                raise ValueError('Receipt cannot overwrite a stamped input')
            write_new(output, result)
            code = 0
        else:
            result, code = run_check(args, root)
    except (ValueError, OSError, TypeError) as error:
        field = 'status' if args.action == 'check' else 'criterion_result'
        result, code = {field: 'INCONCLUSIVE', 'reason': str(error)}, 3
    # ASCII escapes keep JSON lossless even on legacy Windows stdout encodings.
    print(json.dumps(result, ensure_ascii=True, indent=2))
    return code


if __name__ == '__main__':
    sys.exit(main())

