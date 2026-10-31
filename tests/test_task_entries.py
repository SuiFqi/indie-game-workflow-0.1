import json
from pathlib import Path
import shutil
import subprocess
import sys
import tempfile
import unittest

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / 'tools'))
from install_skills import install, fingerprints, validate_source, task_metadata
from sync_resources import sync


class TaskEntryTests(unittest.TestCase):
    def test_registry_partitions_owners_and_optional_task_entries(self):
        catalog = json.loads((ROOT / 'task-catalog.json').read_text(encoding='utf-8'))
        owners = {p.name for p in validate_source(ROOT)
                  if task_metadata((p / 'SKILL.md').read_text(encoding='utf-8').split('---', 2)[1]).get('role') != 'task'}
        self.assertEqual(set(catalog['owners']), owners)
        self.assertEqual(len(owners), 15)
        task_names = {task['name'] for task in catalog['tasks']}
        self.assertEqual(len(task_names), 11)
        self.assertFalse(owners & task_names)
        self.assertEqual(owners | task_names, {p.name for p in validate_source(ROOT)})
        self.assertEqual((ROOT / 'task-catalog.json').read_bytes(),
                         (ROOT / 'references/task-catalog.json').read_bytes())

    def test_task_tools_match_declared_requirements(self):
        catalog = json.loads((ROOT / 'task-catalog.json').read_text(encoding='utf-8'))
        for task in catalog['tasks']:
            script = ROOT / 'skills' / task['name'] / 'scripts/runtime_evidence.py'
            self.assertEqual(script.exists(), task['runtime_tool'], task['name'])
            if script.exists():
                self.assertEqual(script.read_bytes(), (ROOT / 'tools/runtime_evidence.py').read_bytes())

    def test_single_task_install_and_relocation_need_no_parent(self):
        with tempfile.TemporaryDirectory(prefix='task-standalone-') as folder:
            root = Path(folder)
            target = root / 'installed'
            install(ROOT, target, only='game-evidence-check')
            self.assertEqual([p.name for p in target.iterdir()], ['game-evidence-check'])
            isolated = root / 'isolated'
            shutil.copytree(target / 'game-evidence-check', isolated)
            project = root / 'game'
            project.mkdir()
            result = subprocess.run(
                [sys.executable, '-B', str(isolated / 'scripts/runtime_evidence.py'),
                 'check', '--project', str(project), '--receipt', 'missing.json'],
                capture_output=True, text=True, encoding='utf-8', timeout=10)
            self.assertEqual(result.returncode, 2)
            self.assertEqual(json.loads(result.stdout)['status'], 'NOT_RUN')
            self.assertTrue((isolated / 'references/qa-protocol.md').is_file())
            self.assertTrue((isolated / 'references/task-routing.md').is_file())
            self.assertFalse((target / 'game-qa').exists())

    def test_planning_task_is_standalone_without_runtime_tool(self):
        with tempfile.TemporaryDirectory(prefix='task-plan-') as folder:
            target = Path(folder) / 'skills'
            install(ROOT, target, only='game-test-plan')
            plan = target / 'game-test-plan'
            self.assertTrue((plan / 'references/task-routing.md').is_file())
            self.assertTrue((plan / 'templates/qa-record.md').is_file())
            self.assertFalse((plan / 'scripts/runtime_evidence.py').exists())
            self.assertEqual([p.name for p in target.iterdir()], ['game-test-plan'])

    def fixture(self, root, owner='alpha'):
        (root / 'references').mkdir()
        (root / 'templates').mkdir()
        for name in (owner, 'bravo'):
            skill = root / 'skills' / name
            skill.mkdir(parents=True)
            metadata = '\nmetadata:\n  role: task\n  owner: ' + owner if name == 'bravo' else ''
            (skill / 'SKILL.md').write_text(
                f'---\nname: {name}\ndescription: Fixture{metadata}\n---\n', encoding='utf-8')
        catalog = {'format': 1, 'owners': [owner], 'tasks': [
            {'name': 'bravo', 'owner': owner, 'intent': 'validation', 'runtime_tool': False}]}
        self.write_catalog(root, catalog)
        return catalog

    def write_catalog(self, root, data):
        (root / 'task-catalog.json').write_text(json.dumps(data), encoding='utf-8')

    def test_unknown_owner_refused_before_existing_target_changes(self):
        with tempfile.TemporaryDirectory(prefix='task-invalid-') as folder:
            root = Path(folder)
            source = root / 'source'
            source.mkdir()
            catalog = self.fixture(source)
            catalog['tasks'][0]['owner'] = 'missing'
            self.write_catalog(source, catalog)
            old = root / 'target/bravo'
            old.mkdir(parents=True)
            (old / 'keep.txt').write_text('keep existing state')
            before = fingerprints(root / 'target')
            with self.assertRaisesRegex(ValueError, 'unknown owner'):
                install(source, root / 'target', replace=True)
            self.assertEqual(before, fingerprints(root / 'target'))

    def test_production_and_qa_intents_cannot_swap_authority(self):
        cases = [('game-qa', 'validation', 'production'),
                 ('godot-game-production', 'production', 'validation')]
        for owner, valid, invalid in cases:
            with self.subTest(owner=owner):
                with tempfile.TemporaryDirectory(prefix='task-authority-') as folder:
                    source = Path(folder)
                    catalog = self.fixture(source, owner)
                    catalog['tasks'][0]['intent'] = valid
                    self.write_catalog(source, catalog)
                    validate_source(source)
                    catalog['tasks'][0]['intent'] = invalid
                    self.write_catalog(source, catalog)
                    with self.assertRaisesRegex(ValueError, 'intent'):
                        validate_source(source)

    def test_duplicate_missing_and_colliding_entries_are_rejected(self):
        mutations = [
            lambda c: c['tasks'].append(dict(c['tasks'][0])),
            lambda c: c['owners'].append('alpha'),
            lambda c: c['tasks'][0].update(name='alpha'),
            lambda c: c['tasks'].clear(),
            lambda c: c['tasks'][0].update(runtime_tool='true'),
        ]
        for mutate in mutations:
            with self.subTest(mutation=mutate):
                with tempfile.TemporaryDirectory(prefix='task-catalog-') as folder:
                    source = Path(folder)
                    catalog = self.fixture(source)
                    mutate(catalog)
                    self.write_catalog(source, catalog)
                    with self.assertRaises(ValueError):
                        validate_source(source)

    def test_metadata_disagreement_stops_sync_before_shared_updates(self):
        with tempfile.TemporaryDirectory(prefix='task-sync-') as folder:
            source = Path(folder)
            self.fixture(source)
            (source / 'workflow-manifest.yaml').write_text("version: '1.0.0'\n")
            (source / 'references/keep.md').write_text('canonical')
            task = source / 'skills/bravo/SKILL.md'
            task.write_text(task.read_text().replace('owner: alpha', 'owner: missing'))
            before = fingerprints(source)
            with self.assertRaisesRegex(ValueError, 'metadata disagrees'):
                sync(source)
            self.assertEqual(before, fingerprints(source))

    def test_synchronization_is_idempotent_with_task_graph_and_helpers(self):
        before = fingerprints(ROOT)
        sync(ROOT)
        self.assertEqual(before, fingerprints(ROOT))


if __name__ == '__main__':
    unittest.main()

