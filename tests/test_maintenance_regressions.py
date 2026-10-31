import json
import os
from pathlib import Path
import subprocess
import sys
import tempfile
import unittest

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / 'tools'))
from build_release import build
from install_skills import effective_fingerprints, fingerprints, install, validate_source
from sync_resources import sync


class MaintenanceRegressions(unittest.TestCase):
    def fixture(self, root, owner='alpha'):
        for directory in ('references', 'templates', 'tools'):
            (root / directory).mkdir(parents=True)
        for name in (owner, 'bravo'):
            skill = root / 'skills' / name
            (skill / 'scripts').mkdir(parents=True)
            metadata = '\nmetadata:\n  role: task\n  owner: ' + owner if name == 'bravo' else ''
            (skill / 'SKILL.md').write_text(
                f'---\nname: {name}\ndescription: Fixture{metadata}\n---\n', encoding='utf-8')
            (skill / 'scripts/runtime_evidence.py').write_bytes(b'canonical helper')
        (root / 'tools/runtime_evidence.py').write_bytes(b'canonical helper')
        catalog = {'format': 1, 'owners': [owner], 'tasks': [
            {'name': 'bravo', 'owner': owner, 'intent': 'validation', 'runtime_tool': True}]}
        (root / 'task-catalog.json').write_text(json.dumps(catalog), encoding='utf-8')

    def test_unicode_receipts_survive_gbk_stdout_and_keep_utf8_files(self):
        with tempfile.TemporaryDirectory() as directory:
            root = Path(directory)
            name = '角色🎮.gd'
            (root / name).write_text('source', encoding='utf-8')
            (root / 'proof.txt').write_text('proof', encoding='utf-8')
            env = dict(os.environ, PYTHONUTF8='0', PYTHONIOENCODING='gbk:strict')
            command = [sys.executable, '-B', str(ROOT / 'tools/runtime_evidence.py')]
            def cli(*args):
                result = subprocess.run([*command, *args], env=env, capture_output=True, timeout=15)
                self.assertEqual(result.returncode, 0, result.stderr.decode('gbk', errors='replace'))
                return json.loads(result.stdout.decode('gbk'))
            stamped = cli('stamp', '--project', str(root), '--source', name,
                          '--proof', 'proof.txt', '--out', 'receipt.json')
            self.assertIn(name, stamped['sources'])
            self.assertIn(name, (root / 'receipt.json').read_text(encoding='utf-8'))
            self.assertEqual(cli('check', '--project', str(root), '--receipt', 'receipt.json')['status'], 'CURRENT')
            run = cli('run', '--project', str(root), '--source', name, '--out', 'run',
                      '--', sys.executable, '-c',
                      'print(\'GAME_CHECK_RESULT {"total":1,"passed":1,"failed":0}\')')
            self.assertEqual(run['criterion_result'], 'PASS')

    def test_nested_owner_or_role_cannot_impersonate_direct_metadata(self):
        variants = [
            '  role: task\n  owner: wrong\n  history:\n    owner: alpha',
            '  owner: alpha\n  history:\n    role: task',
            '  role: task\n  history:\n    owner: alpha',
        ]
        for body in variants:
            with self.subTest(body=body), tempfile.TemporaryDirectory() as directory:
                root = Path(directory)
                self.fixture(root)
                path = root / 'skills/bravo/SKILL.md'
                path.write_text('---\nname: bravo\ndescription: Fixture\nmetadata:\n' + body + '\n---\n')
                with self.assertRaises(ValueError):
                    validate_source(root)

    def test_duplicate_metadata_keys_are_rejected(self):
        variants = [
            'metadata:\n  role: task\n  owner: wrong\n  owner: alpha',
            'metadata:\n  role: wrong\n  role: task\n  owner: alpha',
            'metadata:\n  role: wrong\nmetadata:\n  role: task\n  owner: alpha',
        ]
        for body in variants:
            with self.subTest(body=body), tempfile.TemporaryDirectory() as directory:
                root = Path(directory)
                self.fixture(root)
                (root / 'skills/bravo/SKILL.md').write_text(
                    '---\nname: bravo\ndescription: Fixture\n' + body + '\n---\n')
                with self.assertRaises(ValueError):
                    validate_source(root)

    def test_correct_direct_metadata_allows_unrelated_nested_history(self):
        with tempfile.TemporaryDirectory() as directory:
            root = Path(directory)
            self.fixture(root)
            path = root / 'skills/bravo/SKILL.md'
            path.write_text(path.read_text().replace('  owner: alpha',
                '  owner: alpha\n  history:\n    owner: wrong\n    role: archived'))
            self.assertEqual(len(validate_source(root)), 2)

    def test_stale_helper_blocks_release_before_zip_creation(self):
        for owner, changed in [('alpha', 'bravo'), ('game-qa', 'game-qa')]:
            with self.subTest(skill=changed), tempfile.TemporaryDirectory() as directory:
                base = Path(directory)
                source = base / 'source'
                self.fixture(source, owner)
                (source / 'skills' / changed / 'scripts/runtime_evidence.py').write_bytes(b'stale')
                archive = base / 'release.zip'
                with self.assertRaisesRegex(ValueError, 'runtime helper'):
                    build(source, archive)
                self.assertFalse(archive.exists())

    def test_stale_helper_blocks_install_before_target_mutation(self):
        with tempfile.TemporaryDirectory() as directory:
            base = Path(directory)
            source, target = base / 'source', base / 'target'
            self.fixture(source)
            (source / 'tools/runtime_evidence.py').write_bytes(b'new unsynchronized helper')
            (target / 'bravo').mkdir(parents=True)
            (target / 'bravo/keep.txt').write_text('existing')
            before = fingerprints(target)
            with self.assertRaisesRegex(ValueError, 'runtime helper'):
                install(source, target, replace=True)
            self.assertEqual(before, fingerprints(target))
            self.assertFalse(list(base.glob('.target-install-*')))

    def test_required_missing_and_undeclared_task_helpers_are_rejected(self):
        for mutation in ('missing-copy', 'missing-canonical', 'not-required'):
            with self.subTest(mutation=mutation), tempfile.TemporaryDirectory() as directory:
                root = Path(directory)
                self.fixture(root)
                if mutation == 'missing-copy':
                    (root / 'skills/bravo/scripts/runtime_evidence.py').unlink()
                elif mutation == 'missing-canonical':
                    (root / 'tools/runtime_evidence.py').unlink()
                else:
                    path = root / 'task-catalog.json'
                    data = json.loads(path.read_text())
                    data['tasks'][0]['runtime_tool'] = False
                    path.write_text(json.dumps(data))
                with self.assertRaisesRegex(ValueError, 'runtime helper'):
                    effective_fingerprints(root, root / 'skills/bravo')

    def test_sync_can_repair_stale_helpers_before_release(self):
        with tempfile.TemporaryDirectory() as directory:
            base = Path(directory)
            root = base / 'source'
            self.fixture(root)
            (root / 'skills/bravo/scripts/runtime_evidence.py').write_bytes(b'stale')
            sync(root)
            self.assertTrue(build(root, base / 'release.zip')['files'] > 0)


if __name__ == '__main__':
    unittest.main()
