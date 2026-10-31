import hashlib
import json
import os
from pathlib import Path
import sys
import subprocess
import tempfile
import unittest
import zipfile

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / 'tools'))
from build_release import build, verify
from install_skills import effective_fingerprints, fingerprints, install


class ReleaseTests(unittest.TestCase):
    def test_verifier_rejects_changed_content_and_unlisted_files(self):
        with tempfile.TemporaryDirectory() as directory:
            base = Path(directory)
            source = base / 'source'
            skill = source / 'skills/alpha'
            skill.mkdir(parents=True)
            (skill / 'SKILL.md').write_text('---\nname: alpha\ndescription: Fixture\n---\n')
            original = base / 'original.zip'
            build(source, original)
            self.assertEqual(verify(original)['verified_files'], 1)
            with zipfile.ZipFile(original) as archive:
                entries = {name: archive.read(name) for name in archive.namelist()}
            changed = base / 'changed.zip'
            with zipfile.ZipFile(changed, 'x') as archive:
                for name, data in entries.items():
                    archive.writestr(name, data + b'changed' if name.endswith('SKILL.md') else data)
            with self.assertRaisesRegex(ValueError, 'content hash mismatch'):
                verify(changed)
            extra = base / 'extra.zip'
            with zipfile.ZipFile(extra, 'x') as archive:
                for name, data in entries.items():
                    archive.writestr(name, data)
                archive.writestr('source/unlisted.txt', b'extra')
            with self.assertRaisesRegex(ValueError, 'file inventory'):
                verify(extra)

    def test_cli_build_and_verify_current_package_without_writes_on_verify(self):
        with tempfile.TemporaryDirectory() as directory:
            archive = Path(directory) / 'release.zip'
            command = [sys.executable, '-B', str(ROOT / 'tools/build_release.py')]
            env = dict(os.environ, PYTHONUTF8='1', PYTHONDONTWRITEBYTECODE='1')
            built = subprocess.run([*command, '--output', str(archive)], capture_output=True,
                                   text=True, encoding='utf-8', env=env, timeout=60)
            self.assertEqual(built.returncode, 0, built.stderr)
            before = archive.read_bytes()
            checked = subprocess.run([*command, '--verify', str(archive)], capture_output=True,
                                     text=True, encoding='utf-8', env=env, timeout=60)
            self.assertEqual(checked.returncode, 0, checked.stderr)
            self.assertEqual(json.loads(built.stdout)['files'], json.loads(checked.stdout)['files'])
            self.assertEqual(archive.read_bytes(), before)

    def test_compact_archive_preserves_private_files_and_installs_identically(self):
        with tempfile.TemporaryDirectory() as directory:
            base = Path(directory)
            source = base / 'source'
            skill = source / 'skills/alpha'
            (skill / 'references').mkdir(parents=True)
            (source / 'references').mkdir()
            (skill / 'SKILL.md').write_text('---\nname: alpha\ndescription: Fixture\n---\nRead `references/shared.md` and `references/private.md`.\n')
            for path in (source / 'references/shared.md', skill / 'references/shared.md'):
                path.write_text('shared')
            (skill / 'references/private.md').write_text('private')
            (skill / '__pycache__').mkdir()
            (skill / '__pycache__/cache.pyc').write_bytes(b'cache')
            archive = base / 'release.zip'
            result = build(source, archive)
            self.assertEqual(result['omitted_identical_copies'], 1)
            with zipfile.ZipFile(archive) as package:
                names = package.namelist()
                self.assertNotIn('source/skills/alpha/references/shared.md', names)
                self.assertIn('source/skills/alpha/references/private.md', names)
                self.assertFalse(any('__pycache__' in name for name in names))
                manifest = json.loads(package.read('source/package-manifest.json'))
                self.assertEqual(set(names), {'source/' + p for p in manifest['file_hashes']} | {'source/package-manifest.json'})
                for path, digest in manifest['file_hashes'].items():
                    self.assertFalse(Path(path).is_absolute())
                    self.assertEqual(digest, hashlib.sha256(package.read('source/' + path)).hexdigest())
                package.extractall(base / 'extracted')
            install(base / 'extracted/source', base / 'installed')
            self.assertEqual(effective_fingerprints(source, skill), fingerprints(base / 'installed/alpha'))

    def test_release_refuses_overwrite_and_source_nested_output(self):
        with tempfile.TemporaryDirectory() as directory:
            source = Path(directory) / 'source'
            skill = source / 'skills/alpha'
            skill.mkdir(parents=True)
            (skill / 'SKILL.md').write_text('---\nname: alpha\ndescription: Fixture\n---\n')
            with self.assertRaises(ValueError):
                build(source, source / 'out.zip')
            archive = Path(directory) / 'out.zip'
            archive.write_bytes(b'previous')
            with self.assertRaises(FileExistsError):
                build(source, archive)
            self.assertEqual(archive.read_bytes(), b'previous')
