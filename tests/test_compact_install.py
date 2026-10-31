import importlib.util
import json
from pathlib import Path
import shutil
import tempfile
import unittest

ROOT = Path(__file__).resolve().parents[1]
spec = importlib.util.spec_from_file_location('compact_installer', ROOT / 'tools/install_skills.py')
installer = importlib.util.module_from_spec(spec)
spec.loader.exec_module(installer)


class CompactInstallTests(unittest.TestCase):
    def setUp(self):
        self.temp = tempfile.TemporaryDirectory(prefix='compact-skill-test-')
        self.addCleanup(self.temp.cleanup)
        self.base = Path(self.temp.name).resolve()
        self.source, self.target = self.base / 'source', self.base / 'target'
        (self.source / 'references').mkdir(parents=True)
        (self.source / 'templates').mkdir()
        (self.source / 'references/protocol.md').write_text('canonical source', encoding='utf-8')
        (self.source / 'templates/record.md').write_text('record template', encoding='utf-8')
        for name in ('alpha', 'beta'):
            skill = self.source / 'skills' / name
            skill.mkdir(parents=True)
            (skill / 'SKILL.md').write_text(f'---\nname: {name}\ndescription: Compact fixture\n---\nRead `references/protocol.md` and `templates/record.md`.\n', encoding='utf-8')

    def test_compact_and_expanded_produce_identical_installations(self):
        installer.install(self.source, self.target)
        expected = installer.fingerprints(self.target)
        for skill in (self.source / 'skills').iterdir():
            for group in ('references', 'templates'):
                shutil.copytree(self.source / group, skill / group)
        other = self.base / 'expanded-target'
        installer.install(self.source, other)
        self.assertEqual(expected, installer.fingerprints(other))

    def test_single_install_is_independent_of_package_location(self):
        transaction = installer.install(self.source, self.target, only='alpha')
        self.assertEqual([p.name for p in self.target.iterdir()], ['alpha'])
        self.assertEqual((self.target / 'alpha/references/protocol.md').read_text(), 'canonical source')
        record = json.loads((transaction / 'install-manifest.json').read_text())
        self.assertEqual(record['target'], str(self.target))
        self.assertEqual(record['file_hashes']['alpha'], installer.fingerprints(self.target / 'alpha'))
        isolated = self.base / 'isolated' / 'skills'
        isolated.mkdir(parents=True)
        shutil.copytree(self.target / 'alpha', isolated / 'alpha')
        installer.install(isolated.parent, self.base / 'standalone-target')
        self.assertEqual(installer.fingerprints(self.target / 'alpha'), installer.fingerprints(self.base / 'standalone-target/alpha'))

    def test_missing_resource_cannot_change_existing_target(self):
        self.target.mkdir()
        (self.target / 'keep.txt').write_text('keep')
        before = installer.fingerprints(self.target)
        (self.source / 'references/protocol.md').rename(self.source / 'references/renamed.md')
        with self.assertRaisesRegex(ValueError, 'Missing skill resource'):
            installer.install(self.source, self.target)
        self.assertEqual(before, installer.fingerprints(self.target))

    def test_stale_bundled_resource_is_not_silently_selected(self):
        folder = self.source / 'skills/alpha/references'
        folder.mkdir()
        (folder / 'protocol.md').write_text('old rule')
        with self.assertRaisesRegex(ValueError, 'Stale bundled'):
            installer.install(self.source, self.target)
        self.assertFalse(self.target.exists())

    def test_unknown_skill_rejected_without_target_changes(self):
        with self.assertRaisesRegex(ValueError, 'Unknown skill'):
            installer.install(self.source, self.target, only='../beta')
        self.assertFalse(self.target.exists())

    def test_missing_private_script_refuses_before_replacement(self):
        entry = self.source / 'skills/alpha/SKILL.md'
        entry.write_text(entry.read_text() + '\nRead `scripts/check.py`.\n')
        old = self.target / 'alpha'
        old.mkdir(parents=True)
        (old / 'keep.txt').write_text('existing user content')
        before = installer.fingerprints(self.target)
        with self.assertRaisesRegex(ValueError, 'Missing skill resource'):
            installer.install(self.source, self.target, replace=True)
        self.assertEqual(before, installer.fingerprints(self.target))


if __name__ == '__main__':
    unittest.main()
