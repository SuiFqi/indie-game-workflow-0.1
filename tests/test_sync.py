import importlib.util
from pathlib import Path
import tempfile
import unittest
import sys

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / 'tools'))
spec = importlib.util.spec_from_file_location('sync_resources_test', ROOT / 'tools/sync_resources.py')
syncer = importlib.util.module_from_spec(spec)
spec.loader.exec_module(syncer)


class SyncTests(unittest.TestCase):
    def setUp(self):
        self.temp = tempfile.TemporaryDirectory(prefix='game-sync-')
        self.addCleanup(self.temp.cleanup)
        self.root = Path(self.temp.name)
        (self.root / 'references').mkdir()
        (self.root / 'templates').mkdir()
        self.skill = self.root / 'skills/alpha'
        self.skill.mkdir(parents=True)
        (self.skill / 'SKILL.md').write_text('---\nname: alpha\ndescription: Fixture\n---\n')
        (self.root / 'workflow-manifest.yaml').write_text("version: '1.2.3'\n")
        (self.root / 'references/protocol.md').write_text('# Protocol\nsource')
        (self.root / 'templates/record.md').write_text('record')

    def test_sync_updates_copies_and_is_idempotent(self):
        syncer.sync(self.root)
        source = self.root / 'references/protocol.md'
        source.write_text('# Protocol\nnew source')
        syncer.sync(self.root)
        self.assertEqual(source.read_bytes(), (self.skill / 'references/protocol.md').read_bytes())
        self.assertEqual((self.root / 'workflow-manifest.yaml').read_bytes(),
                         (self.skill / 'references/workflow-manifest.yaml').read_bytes())
        before = {str(p.relative_to(self.root)): p.read_bytes() for p in self.root.rglob('*') if p.is_file()}
        syncer.sync(self.root)
        after = {str(p.relative_to(self.root)): p.read_bytes() for p in self.root.rglob('*') if p.is_file()}
        self.assertEqual(before, after)

    def test_extra_bundled_file_is_rejected_without_deletion(self):
        syncer.sync(self.root)
        extra = self.skill / 'references/old.md'
        extra.write_text('keep until reviewed')
        with self.assertRaisesRegex(ValueError, 'Review stale bundled resources'):
            syncer.sync(self.root)
        self.assertEqual(extra.read_text(), 'keep until reviewed')

    def test_sync_updates_standalone_version_when_package_version_changes(self):
        syncer.sync(self.root)
        (self.root / 'workflow-manifest.yaml').write_text("version: '1.2.4'\n")
        syncer.sync(self.root)
        expected = (self.root / 'workflow-manifest.yaml').read_bytes()
        self.assertEqual((self.root / 'references/workflow-manifest.yaml').read_bytes(), expected)
        self.assertEqual((self.skill / 'references/workflow-manifest.yaml').read_bytes(), expected)


if __name__ == '__main__':
    unittest.main()
