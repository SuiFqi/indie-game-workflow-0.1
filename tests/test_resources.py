import importlib.util
import os
from pathlib import Path
import re
import shutil
import subprocess
import sys
import tempfile
import unittest

ROOT = Path(__file__).resolve().parents[1]
spec = importlib.util.spec_from_file_location('installer_resources', ROOT / 'tools/install_skills.py')
installer = importlib.util.module_from_spec(spec)
spec.loader.exec_module(installer)


class ResourceTests(unittest.TestCase):
    def test_single_skill_cli_installs_then_refuses_conflicts_without_changes(self):
        with tempfile.TemporaryDirectory(prefix='game-cli-') as folder:
            target = Path(folder) / 'skills'
            command = [sys.executable, '-B', str(ROOT / 'tools/install_skills.py'),
                       '--target', str(target), '--skill', 'game-project-init']
            env = dict(os.environ, PYTHONUTF8='1', PYTHONDONTWRITEBYTECODE='1')
            first = subprocess.run(command, capture_output=True, text=True, encoding='utf-8', env=env, timeout=60)
            self.assertEqual(first.returncode, 0, first.stderr)
            self.assertEqual([p.name for p in target.iterdir()], ['game-project-init'])
            before = installer.fingerprints(target)
            repeat = subprocess.run(command, capture_output=True, text=True, encoding='utf-8', env=env, timeout=60)
            self.assertNotEqual(repeat.returncode, 0)
            self.assertIn('Existing skills', repeat.stderr)
            self.assertEqual(before, installer.fingerprints(target))

    def test_standalone_version_identity_survives_relocation(self):
        with tempfile.TemporaryDirectory(prefix='game-skill-version-') as folder:
            target = Path(folder) / 'installed'
            installer.install(ROOT, target, only='game-project-init')
            isolated = Path(folder) / 'relocated-init'
            shutil.copytree(target / 'game-project-init', isolated)
            identity = isolated / 'references/workflow-manifest.yaml'
            self.assertEqual((ROOT / 'workflow-manifest.yaml').read_bytes(), identity.read_bytes())

    def test_project_template_records_the_actual_package_version(self):
        manifest = (ROOT / 'workflow-manifest.yaml').read_text(encoding='utf-8-sig')
        version = next(line.partition(':')[2].strip().strip("'\"")
                       for line in manifest.splitlines() if line.startswith('version:'))
        template = (ROOT / 'templates/project-AGENTS.md').read_text(encoding='utf-8-sig')
        instantiated = template.replace('<workflow-version>', version)
        recorded = next(line.partition(':')[2].strip() for line in instantiated.splitlines()
                        if line.startswith('- Workflow version:'))
        self.assertEqual(version, recorded)

    def test_source_resolves_current_shared_resources(self):
        for skill in (ROOT / 'skills').iterdir():
            for group in ('references', 'templates'):
                expected = {p.name: p.read_bytes() for p in (ROOT / group).iterdir() if p.is_file()}
                if (skill / group).exists():
                    private = {'applied-methods.md'} if group == 'references' else set()
                    actual = {p.name: p.read_bytes() for p in (skill / group).iterdir()
                              if p.is_file() and p.name not in private}
                    self.assertEqual(expected, actual, f'{skill.name}/{group}')
                resolved = installer.effective_fingerprints(ROOT, skill)
                for name in expected:
                    self.assertIn(f'{group}/{name}', resolved)

    def test_standalone_install_resolves_skills_and_contract_templates(self):
        with tempfile.TemporaryDirectory(prefix='game-skills-resources-') as folder:
            target = Path(folder).resolve() / 'skills'
            installer.install(ROOT, target)
            for skill in target.iterdir():
                text = (skill / 'SKILL.md').read_text(encoding='utf-8')
                for relative in re.findall(r'`((?:references|templates|scripts)/[^`]+\.(?:md|yaml|json|py))`', text):
                    self.assertTrue((skill / relative).is_file(), (skill.name, relative))
                self.assertTrue((skill / 'references/task-catalog.json').is_file())
                contract = (skill / 'references/skill-contract.md').read_text(encoding='utf-8')
                for relative in re.findall(r'(?<!\w)(templates/[\w-]+\.(?:md|yaml))', contract):
                    self.assertTrue((skill / relative).is_file(), (skill.name, relative))
                project = Path(folder) / ('project-' + skill.name)
                record = project / 'outputs/workflow/artifacts/sample/v1.yaml'
                record.parent.mkdir(parents=True)
                template = skill / 'templates/artifact-manifest.yaml'
                before = template.read_bytes()
                record.write_bytes(before.replace(b'<id>', b'sample').replace(b'<version>', b'v1'))
                self.assertEqual(template.read_bytes(), before)
                self.assertNotEqual(record.read_bytes(), before)


if __name__ == '__main__':
    unittest.main()
