import importlib.util
import json
import os
import shutil
from pathlib import Path
import subprocess
import tempfile
import unittest
from unittest.mock import patch

ROOT = Path(__file__).resolve().parents[1]
spec = importlib.util.spec_from_file_location('installer', ROOT / 'tools/install_skills.py')
installer = importlib.util.module_from_spec(spec)
spec.loader.exec_module(installer)


class InstallTests(unittest.TestCase):
    def setUp(self):
        self.temp = tempfile.TemporaryDirectory(prefix='game-skill-install-test-')
        self.addCleanup(self.temp.cleanup)
        self.base = Path(self.temp.name).resolve()
        self.source, self.target = self.base / 'package', self.base / 'installed'
        for name in ('alpha', 'beta'):
            skill = self.source / 'skills' / name
            skill.mkdir(parents=True)
            (skill / 'SKILL.md').write_text(f'---\nname: {name}\ndescription: Game test fixture\n---\n', encoding='utf-8')
            (skill / 'templates').mkdir()
            (skill / 'templates' / 'record.md').write_text('read-only template', encoding='utf-8')

    def existing(self):
        for name in ('alpha', 'beta'):
            dst = self.target / name
            dst.mkdir(parents=True)
            (dst / 'user.md').write_text('user changes: ' + name, encoding='utf-8')
        return installer.fingerprints(self.target)

    def records(self):
        return list(self.base.glob('.installed-install-*/transaction.jsonl'))

    def last_record(self, path):
        return json.loads(path.read_text().splitlines()[-1])

    def test_fresh_install_contains_resources_excludes_cache(self):
        cache = self.source / 'skills/alpha/__pycache__'
        cache.mkdir()
        (cache / 'stale.pyc').write_bytes(b'cache')
        transaction = installer.install(self.source, self.target)
        self.assertEqual((self.target / 'alpha/templates/record.md').read_text(), 'read-only template')
        self.assertFalse((self.target / 'alpha/__pycache__').exists())
        self.assertEqual(self.last_record(transaction / 'transaction.jsonl')['status'], 'COMPLETE')

    def test_all_conflicts_checked_before_any_target_change(self):
        dst = self.target / 'beta'
        dst.mkdir(parents=True)
        (dst / 'user.md').write_text('keep')
        before = installer.fingerprints(self.target)
        with self.assertRaises(FileExistsError):
            installer.install(self.source, self.target)
        self.assertEqual(before, installer.fingerprints(self.target))
        self.assertFalse((self.target / 'alpha').exists())
        self.assertEqual(self.records(), [])

    def test_authorized_replace_preserves_originals_outside_discovery(self):
        before = self.existing()
        transaction = installer.install(self.source, self.target, replace=True)
        self.assertEqual(before, installer.fingerprints(transaction / 'backup'))
        self.assertFalse(transaction.is_relative_to(self.target))
        self.assertTrue((self.target / 'beta/SKILL.md').exists())

    def test_copy_failure_leaves_existing_targets_intact(self):
        before = self.existing()
        real_copy = installer.shutil.copytree
        def broken(src, dst, *args, **kwargs):
            if Path(src).name == 'beta':
                raise OSError('disk full')
            return real_copy(src, dst, *args, **kwargs)
        with patch.object(installer.shutil, 'copytree', side_effect=broken):
            with self.assertRaisesRegex(RuntimeError, 'disk full'):
                installer.install(self.source, self.target, replace=True)
        self.assertEqual(before, installer.fingerprints(self.target))

    def test_staging_corruption_cannot_replace_existing_targets(self):
        before = self.existing()
        real_copy = installer.shutil.copytree
        def corrupt(src, dst, *args, **kwargs):
            result = real_copy(src, dst, *args, **kwargs)
            if Path(src).name == 'alpha':
                (Path(dst) / 'SKILL.md').write_text('corrupt')
            return result
        with patch.object(installer.shutil, 'copytree', side_effect=corrupt):
            with self.assertRaisesRegex(RuntimeError, 'mismatch'):
                installer.install(self.source, self.target, replace=True)
        self.assertEqual(before, installer.fingerprints(self.target))

    def test_commit_failure_restores_whole_batch(self):
        before = self.existing()
        real_rename = Path.rename
        def fail_second(path, dst):
            if path.parent.name == 'staged' and path.name == 'beta':
                raise OSError('commit blocked')
            return real_rename(path, dst)
        with patch.object(Path, 'rename', fail_second):
            with self.assertRaisesRegex(RuntimeError, 'ROLLED_BACK'):
                installer.install(self.source, self.target, replace=True)
        self.assertEqual(before, installer.fingerprints(self.target))
        self.assertEqual(self.last_record(self.records()[0])['status'], 'ROLLED_BACK')

    def test_rollback_failure_preserves_backup_and_reports_recovery(self):
        self.existing()
        real_rename = Path.rename
        def blocked(path, dst):
            if (path.parent.name == 'staged' and path.name == 'beta') or (path.parent.name == 'backup' and path.name == 'beta'):
                raise OSError('locked')
            return real_rename(path, dst)
        with patch.object(Path, 'rename', blocked):
            with self.assertRaisesRegex(RuntimeError, 'RECOVERY_REQUIRED'):
                installer.install(self.source, self.target, replace=True)
        record = self.records()[0]
        self.assertEqual((record.parent / 'backup/beta/user.md').read_text(), 'user changes: beta')
        self.assertEqual((self.target / 'alpha/user.md').read_text(), 'user changes: alpha')
        self.assertEqual(self.last_record(record)['status'], 'RECOVERY_REQUIRED')

    def test_overlapping_paths_rejected_before_changes(self):
        before = installer.fingerprints(self.source)
        for target in (self.source, self.source / 'skills', self.base):
            with self.subTest(target=target), self.assertRaises(ValueError):
                installer.install(self.source, target, replace=True)
        self.assertEqual(before, installer.fingerprints(self.source))

    def test_invalid_source_identity_rejected_before_changes(self):
        (self.source / 'skills/beta/SKILL.md').write_text('---\nname: wrong\ndescription: Bad\n---\n')
        with self.assertRaises(ValueError):
            installer.install(self.source, self.target)
        self.assertFalse(self.target.exists())

    def test_existing_file_is_not_replaced_as_skill(self):
        self.target.mkdir()
        (self.target / 'alpha').write_text('keep file')
        with self.assertRaises(ValueError):
            installer.install(self.source, self.target, replace=True)
        self.assertEqual((self.target / 'alpha').read_text(), 'keep file')

    def junction(self, path, destination):
        env = dict(os.environ, GAME_TEST_LINK=str(path), GAME_TEST_DEST=str(destination))
        subprocess.run(['powershell', '-NoProfile', '-NonInteractive', '-Command',
                        "$ErrorActionPreference='Stop'; New-Item -ItemType Junction -Path $env:GAME_TEST_LINK -Target $env:GAME_TEST_DEST | Out-Null"],
                       env=env, check=True, capture_output=True, timeout=30)
        # Remove only the link before TemporaryDirectory cleans the fixture tree.
        self.addCleanup(path.rmdir)

    @unittest.skipUnless(os.name == 'nt' and shutil.which('powershell'), 'Windows PowerShell junction support required')
    def test_junction_detected_without_python312_path_api(self):
        destination = self.base / 'outside-source'
        destination.mkdir()
        link = self.base / 'junction'
        self.junction(link, destination)

        class LegacyPathSurface:
            def is_symlink(self):
                return link.is_symlink()

            def lstat(self):
                return link.lstat()

        self.assertFalse(link.is_symlink())
        self.assertTrue(installer.is_link(LegacyPathSurface()))
        self.assertFalse(installer.is_link(destination))
        self.assertFalse(installer.is_link(self.base / 'missing'))

    @unittest.skipUnless(os.name == 'nt' and shutil.which('powershell'), 'Windows PowerShell junction support required')
    def test_source_junction_rejected_before_target_changes(self):
        before = self.existing()
        destination = self.base / 'outside-source'
        destination.mkdir()
        marker = destination / 'keep.txt'
        marker.write_text('external fixture stays intact')
        self.junction(self.source / 'skills/alpha/linked-assets', destination)
        with self.assertRaisesRegex(ValueError, 'Linked source'):
            installer.install(self.source, self.target, replace=True)
        self.assertEqual(before, installer.fingerprints(self.target))
        self.assertEqual(marker.read_text(), 'external fixture stays intact')
        self.assertEqual(self.records(), [])

    @unittest.skipUnless(os.name == 'nt' and shutil.which('powershell'), 'Windows PowerShell junction support required')
    def test_target_junction_rejected_before_batch_changes(self):
        self.existing()
        destination = self.base / 'outside-target'
        destination.mkdir()
        marker = destination / 'keep.txt'
        marker.write_text('external fixture stays intact')
        self.junction(self.target / 'gamma', destination)
        skill = self.source / 'skills/gamma'
        skill.mkdir()
        (skill / 'SKILL.md').write_text('---\nname: gamma\ndescription: Game test fixture\n---\n')
        with self.assertRaisesRegex(ValueError, 'regular directory'):
            installer.install(self.source, self.target, replace=True)
        for name in ('alpha', 'beta'):
            self.assertEqual((self.target / name / 'user.md').read_text(), 'user changes: ' + name)
        self.assertEqual(marker.read_text(), 'external fixture stays intact')
        self.assertEqual(self.records(), [])


if __name__ == '__main__':
    unittest.main()
