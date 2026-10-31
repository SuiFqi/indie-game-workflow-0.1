from pathlib import Path
import shutil
import socket
import sys
import tempfile
import unittest
from unittest.mock import patch

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / 'tools'))
from install_skills import effective_fingerprints, fingerprints, install, validate_source
from sync_resources import sync


class AppliedMethodsTests(unittest.TestCase):
    def test_all_entries_bundle_local_methods_without_source_database(self):
        skills = validate_source(ROOT)
        self.assertEqual(len(skills), 26)
        self.assertFalse((ROOT / 'knowledge').exists())
        for skill in skills:
            with self.subTest(skill=skill.name):
                path = skill / 'references/applied-methods.md'
                self.assertTrue(path.is_file())
                text = path.read_text(encoding='utf-8')
                self.assertNotIn('http' + '://', text)
                self.assertNotIn('https' + '://', text)
                self.assertIn('references/applied-methods.md', (skill / 'SKILL.md').read_text(encoding='utf-8'))
                self.assertIn('references/applied-methods.md', effective_fingerprints(ROOT, skill))

    def test_independent_ui_review_install_keeps_its_method_without_parent(self):
        with tempfile.TemporaryDirectory() as directory:
            base = Path(directory)
            with patch.object(socket, 'create_connection', side_effect=AssertionError('offline')):
                install(ROOT, base / 'installed', only='game-ui-review')
                shutil.copytree(base / 'installed/game-ui-review', base / 'relocated')
                shutil.rmtree(base / 'installed')
                self.assertFalse((base / 'game-qa').exists())
                self.assertEqual((base / 'relocated/references/applied-methods.md').read_bytes(),
                                 (ROOT / 'skills/game-ui-review/references/applied-methods.md').read_bytes())
                self.assertEqual(fingerprints(base / 'relocated'),
                                 effective_fingerprints(ROOT, ROOT / 'skills/game-ui-review'))

    def test_sync_updates_shared_content_without_overwriting_private_methods(self):
        with tempfile.TemporaryDirectory() as directory:
            root = Path(directory)
            (root / 'references').mkdir()
            (root / 'templates').mkdir()
            (root / 'references/shared.md').write_text('new shared')
            skill = root / 'skills/alpha'
            (skill / 'references').mkdir(parents=True)
            (skill / 'SKILL.md').write_text('---\nname: alpha\ndescription: Fixture\n---\nRead `references/applied-methods.md`.\n')
            private = skill / 'references/applied-methods.md'
            private.write_text('skill-specific method')
            sync(root)
            self.assertEqual(private.read_text(), 'skill-specific method')
            self.assertEqual((skill / 'references/shared.md').read_text(), 'new shared')
            (skill / 'references/unreviewed.md').write_text('unexpected')
            with self.assertRaisesRegex(ValueError, 'stale bundled resources'):
                sync(root)


if __name__ == '__main__':
    unittest.main()
