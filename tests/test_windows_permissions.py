import importlib.util
import os
import shutil
from pathlib import Path
import subprocess
import tempfile
import unittest
from unittest.mock import patch

ROOT = Path(__file__).resolve().parents[1]
spec = importlib.util.spec_from_file_location('permission_installer', ROOT / 'tools/install_skills.py')
installer = importlib.util.module_from_spec(spec)
spec.loader.exec_module(installer)


class PermissionTests(unittest.TestCase):
    def setUp(self):
        self.temp = tempfile.TemporaryDirectory()
        self.addCleanup(self.temp.cleanup)
        self.base = Path(self.temp.name)
        self.source, self.target = self.base / 'source', self.base / 'target'
        skill = self.source / 'skills/alpha'
        skill.mkdir(parents=True)
        (skill / 'SKILL.md').write_text('---\nname: alpha\ndescription: Fixture\n---\n')
        (skill / 'nested').mkdir()
        (skill / 'nested/content.txt').write_text('new')

    def test_permission_failure_restores_old_folder(self):
        old = self.target / 'alpha'
        old.mkdir(parents=True)
        (old / 'old.txt').write_text('original')
        with patch.object(installer, 'inherit_target_permissions', side_effect=OSError('permission fixture')):
            with self.assertRaisesRegex(RuntimeError, 'ROLLED_BACK'):
                installer.install(self.source, self.target, replace=True)
        self.assertEqual([p.name for p in old.iterdir()], ['old.txt'])
        self.assertEqual((old / 'old.txt').read_text(), 'original')

    @unittest.skipUnless(os.name == 'nt' and shutil.which('powershell.exe'), 'Windows PowerShell DACL support required')
    def test_installed_tree_inherits_destination_permissions(self):
        self.target.mkdir()
        installer.install(self.source, self.target)
        installed = self.target / 'alpha'
        # Pass the path as environment data, not interpolated PowerShell code.
        env = dict(os.environ, GAME_SKILL_ACL_TEST=str(installed))
        script = '''$items = @((Get-Item -LiteralPath $env:GAME_SKILL_ACL_TEST)) + @(Get-ChildItem -LiteralPath $env:GAME_SKILL_ACL_TEST -Recurse -Force)
foreach ($item in $items) {
    $acl = $item.GetAccessControl()
    if ($acl.AreAccessRulesProtected) { throw 'Private staging DACL retained' }
    if (@($acl.Access | Where-Object { $_.IsInherited }).Count -eq 0) { throw 'No inherited access rules' }
}'''
        result = subprocess.run(['powershell.exe', '-NoProfile', '-NonInteractive', '-Command', script],
                                env=env, capture_output=True)
        self.assertEqual(result.returncode, 0, result.stderr.decode(errors='replace'))
