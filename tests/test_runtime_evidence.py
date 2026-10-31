import importlib.util
import json
from pathlib import Path
import shutil
import subprocess
import sys
import tempfile
import unittest

ROOT = Path(__file__).resolve().parents[1]
HELPER = ROOT / 'tools/runtime_evidence.py'
spec = importlib.util.spec_from_file_location('runtime_evidence_test', HELPER)
runtime = importlib.util.module_from_spec(spec)
spec.loader.exec_module(runtime)


class RuntimeEvidenceTests(unittest.TestCase):
    def setUp(self):
        self.temp = tempfile.TemporaryDirectory(prefix='game-evidence-')
        self.addCleanup(self.temp.cleanup)
        self.root = Path(self.temp.name)
        (self.root / 'source.txt').write_text('accepted input', encoding='utf-8')
        (self.root / 'proof.txt').write_text('observed output', encoding='utf-8')

    def cli(self, *args):
        run = subprocess.run([sys.executable, '-B', str(HELPER), *args],
                             capture_output=True, text=True, encoding='utf-8', timeout=25)
        return run.returncode, json.loads(run.stdout)

    def stamp(self):
        return self.cli('stamp', '--project', str(self.root), '--source', 'source.txt',
                        '--proof', 'proof.txt', '--out', 'evidence/receipt.json')

    def check(self):
        return self.cli('check', '--project', str(self.root), '--receipt', 'evidence/receipt.json')

    def run_python(self, code, *options):
        return self.cli('run', '--project', str(self.root), '--source', 'source.txt',
                        '--out', 'evidence/run', *options, '--', sys.executable, '-c', code)

    def test_stamp_records_identity_without_claiming_test_or_visual_pass(self):
        code, result = self.stamp()
        self.assertEqual(code, 0)
        self.assertEqual(result['validation'], 'NOT_RUN')
        self.assertEqual(self.check()[1]['status'], 'CURRENT')

    def test_source_change_or_deletion_invalidates_evidence(self):
        self.stamp()
        (self.root / 'source.txt').write_text('changed input')
        self.assertEqual(self.check()[1]['status'], 'STALE')
        (self.root / 'source.txt').unlink()
        self.assertEqual(self.check()[1]['status'], 'STALE')

    def test_proof_tampering_invalidates_evidence(self):
        self.stamp()
        (self.root / 'proof.txt').write_text('different observation')
        self.assertEqual(self.check()[1]['status'], 'STALE')

    def test_unrelated_change_keeps_scope_current(self):
        self.stamp()
        (self.root / 'unrelated.txt').write_text('independent')
        self.assertEqual(self.check()[1]['status'], 'CURRENT')

    def test_missing_and_malformed_receipts_are_not_passes(self):
        self.assertEqual(self.check()[1]['status'], 'NOT_RUN')
        (self.root / 'evidence').mkdir()
        receipt = self.root / 'evidence/receipt.json'
        for payload in ('{broken', '[]', '{"format":1,"sources":{},"proof":{}}'):
            with self.subTest(payload=payload):
                receipt.write_text(payload)
                code, result = self.check()
                self.assertEqual(code, 3)
                self.assertEqual(result['status'], 'INCONCLUSIVE')

    def test_paths_outside_project_and_reusing_outputs_are_rejected(self):
        code, _ = self.cli('stamp', '--project', str(self.root), '--source', '../outside',
                           '--proof', 'proof.txt', '--out', 'evidence/bad.json')
        self.assertEqual(code, 3)
        self.stamp()
        before = (self.root / 'evidence/receipt.json').read_bytes()
        self.assertEqual(self.stamp()[0], 3)
        self.assertEqual(before, (self.root / 'evidence/receipt.json').read_bytes())

    def test_real_executed_cases_and_retained_log(self):
        code, record = self.run_python(
            "import json; cases=[2+2==4, 3*3==9]; "
            "print('GAME_CHECK_RESULT '+json.dumps(dict(total=len(cases),passed=sum(cases),failed=len(cases)-sum(cases))))")
        self.assertEqual(code, 0)
        self.assertEqual(record['criterion_result'], 'PASS')
        self.assertEqual(record['visual_validation'], 'NOT_RUN')
        self.assertIn('GAME_CHECK_RESULT', (self.root / 'evidence/run/process.log').read_text())
        checked = self.cli('check', '--project', str(self.root), '--receipt', 'evidence/run/record.json')
        self.assertEqual(checked[1]['freshness'], 'CURRENT')

    def test_zero_cases_with_exit_zero_is_not_run(self):
        code, record = self.run_python('print(\'GAME_CHECK_RESULT {"total":0,"passed":0,"failed":0}\')')
        self.assertEqual(code, 2)
        self.assertEqual(record['criterion_result'], 'NOT_RUN')

    def test_missing_or_invalid_summary_is_inconclusive(self):
        for output in ('everything passed', 'GAME_CHECK_RESULT broken',
                       'GAME_CHECK_RESULT {"total":2,"passed":1,"failed":0}'):
            with self.subTest(output=output):
                code, record = self.run_python('print(' + repr(output) + ')')
                self.assertEqual(code, 3)
                shutil.rmtree(self.root / 'evidence/run')

    def test_reported_failure_even_with_exit_zero_is_fail(self):
        code, record = self.run_python('print(\'GAME_CHECK_RESULT {"total":1,"passed":0,"failed":1}\')')
        self.assertEqual(code, 1)
        self.assertEqual(record['criterion_result'], 'FAIL')

    def test_nonzero_exit_cannot_be_overridden_by_pass_summary(self):
        code, _ = self.run_python('import sys; print(\'GAME_CHECK_RESULT {"total":1,"passed":1,"failed":0}\'); sys.exit(7)')
        self.assertEqual(code, 1)

    def test_missing_executable_is_not_run(self):
        code, record = self.cli('run', '--project', str(self.root), '--source', 'source.txt',
                                '--out', 'evidence/run', '--', str(self.root / 'missing.exe'))
        self.assertEqual(code, 2)
        self.assertEqual(record['criterion_result'], 'NOT_RUN')

    def test_timeout_is_failure_and_records_actual_attempt(self):
        code, record = self.run_python('import time; time.sleep(20)', '--timeout', '0.2')
        self.assertEqual(code, 1)
        self.assertTrue(record['execution']['timed_out'])

    def test_started_but_cleanup_unverified_is_not_mislabeled_unrun(self):
        run = {'started': True, 'exit_code': None, 'launch_or_cleanup_error': 'cleanup not confirmed'}
        self.assertEqual(runtime.judge(run, '', 'process')[0], 'INCONCLUSIVE')

    def test_boolean_format_is_not_a_supported_identity_record(self):
        record = {'format': True, 'sources': {'source.txt': runtime.digest(self.root / 'source.txt')},
                  'proof': {'proof.txt': runtime.digest(self.root / 'proof.txt')}}
        self.assertEqual(runtime.check(self.root, record)['status'], 'INCONCLUSIVE')

    def test_process_completion_does_not_fabricate_visual_validation(self):
        code, record = self.run_python('print("import completed")', '--mode', 'process')
        self.assertEqual(code, 0)
        self.assertEqual(record['mode'], 'process')
        self.assertEqual(record['visual_validation'], 'NOT_RUN')
        self.assertNotIn('total', record)

    def test_input_changed_during_successful_process_is_inconclusive(self):
        code, record = self.run_python(
            'from pathlib import Path; Path("source.txt").write_text("changed during run")',
            '--mode', 'process')
        self.assertEqual(code, 3)
        self.assertEqual(record['freshness'], 'STALE')

    def test_godot_script_error_even_with_exit_zero_is_failure(self):
        code, _ = self.run_python('print("SCRIPT ERROR: Parse Error: broken")', '--mode', 'process')
        self.assertEqual(code, 1)

    def test_multiple_summaries_do_not_look_like_single_complete_run(self):
        code, _ = self.run_python('print(\'GAME_CHECK_RESULT {"total":1,"passed":1,"failed":0}\\nGAME_CHECK_RESULT {"total":1,"passed":1,"failed":0}\')')
        self.assertEqual(code, 3)

    def test_standalone_installed_tools_work_after_relocation(self):
        sys.path.insert(0, str(ROOT / 'tools'))
        from install_skills import install
        target = self.root / 'installed'
        install(ROOT, target, only='game-qa')
        relocated = self.root / 'relocated'
        shutil.copytree(target / 'game-qa', relocated)
        runner = relocated / 'scripts/runtime_evidence.py'
        self.assertEqual(runner.read_bytes(), HELPER.read_bytes())
        result = subprocess.run([sys.executable, '-B', str(runner), 'check',
                                 '--project', str(self.root), '--receipt', 'absent.json'],
                                capture_output=True, text=True, encoding='utf-8', timeout=10)
        self.assertEqual(result.returncode, 2)

    def test_synchronized_helpers_have_one_canonical_source(self):
        owners = ('godot-game-production', 'game-implementation', 'game-qa', 'game-build-delivery')
        for name in owners:
            self.assertEqual(HELPER.read_bytes(),
                             (ROOT / 'skills' / name / 'scripts/runtime_evidence.py').read_bytes())

    def test_changed_entrypoints_resolve_bundled_python_and_reference_paths(self):
        import re
        for skill in (ROOT / 'skills').iterdir():
            text = (skill / 'SKILL.md').read_text(encoding='utf-8')
            for relative in re.findall(r'\x60((?:scripts|references)/[\w./-]+\.(?:py|md))\x60', text):
                self.assertTrue((skill / relative).is_file(), (skill.name, relative))


if __name__ == '__main__':
    unittest.main()

