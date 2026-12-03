"""Strict verdict and report records, including the public dispatch commands."""

import copy
import json
from pathlib import Path
import subprocess
import sys
import unittest

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / 'validators'))
import radiant_yaml
from record_formats import extract_report_block, validate_report, validate_verdict
from validator_output import validate_result

PROFILES = {'radiant-verifier', 'radiant-dev'}
VERDICT = {'format': 'verdict', 'schema': 1, 'verdict': 'PASS', 'by': 'radiant-verifier',
           'subject': {'contract': 'TC-0025', 'unit': 'TC-0025.1', 'revision': 'a' * 40,
                       'report_sha256': None}, 'reasons': []}
REASON = {'id': 'F1', 'severity': 'error', 'location': {'path': 'src/check.py', 'line': 1},
          'message': 'Needs a fix', 'fix_target': 'Task Contract'}
REPORT = {'contract': 'TC-0025', 'unit': 'TC-0025.1', 'status': 'DONE', 'revision': 'a' * 40,
          'changed': ['src/check.py', 'tests/'], 'checks': [{'command': 'python3 check.py', 'exit': 0}],
          'reasons': []}


def block(data):
    # JSON quoted scalars and flat lists are supported by the restricted YAML reader.
    lines = []
    for key, value in data.items():
        if key == 'checks' and value:
            lines.append('checks:')
            for check in value:
                lines += ['  - command: ' + json.dumps(check['command']), '    exit: ' + json.dumps(check['exit'])]
        else:
            lines.append(key + ': ' + json.dumps(value))
    return '```yaml radiant-report\n' + '\n'.join(lines) + '\n```\n'


class VerdictTests(unittest.TestCase):
    def test_accepted_values_and_optional_fields(self):
        for author in ['human', 'orchestrator', *PROFILES]:
            for revision in ['a'*40, 'b'*64]:
                for unit in [None, 'TC-0025.1']:
                    data = copy.deepcopy(VERDICT); data.update(by=author)
                    data['subject'].update(unit=unit, revision=revision, report_sha256='c'*64)
                    self.assertEqual(validate_verdict(data, PROFILES), [])
        for status in ['PASS', 'HOLD', 'FAIL']:
            data = copy.deepcopy(VERDICT); data['verdict'] = status
            reason = dict(REASON, severity='warning' if status == 'PASS' else 'error')
            data['reasons'] = [reason]
            self.assertEqual(validate_verdict(data, PROFILES), [])
            for target in ['Frame', 'Challenge', 'Spec', 'Design', 'Plan', 'Task Contract', 'Procedure',
                           'Verification Rule', 'Knowledge', 'Context', 'Operational Memory']:
                reason['fix_target'] = target
                self.assertEqual(validate_verdict(data, PROFILES), [])
            del reason['fix_target']
            self.assertEqual(validate_verdict(data, PROFILES), [])

    def assert_refused(self, data, field):
        errors = validate_verdict(data, PROFILES)
        self.assertTrue(any(field in error for error in errors), errors)

    def test_keys_at_every_level(self):
        for level in ['top', 'subject', 'reason', 'location']:
            original = copy.deepcopy(VERDICT); original['verdict'] = 'FAIL'; original['reasons'] = [copy.deepcopy(REASON)]
            def target(data):
                return {'top': data, 'subject': data['subject'], 'reason': data['reasons'][0],
                        'location': data['reasons'][0]['location']}[level]
            for key in list(target(original)) + ['unknown']:
                if level == 'reason' and key == 'fix_target':continue
                data = copy.deepcopy(original)
                if key == 'unknown':target(data)[key] = 1
                else:del target(data)[key]
                self.assert_refused(data, key)

    def test_verdict_refusals(self):
        for field, values in {'format': ['other', None], 'schema': [True, 2, None],
                              'verdict': ['PASS_WITH_FIXES', '', None], 'by': ['unknown', [], None],
                              'subject': [[], None], 'reasons': [None, {}, ['text']]}.items():
            for value in values:
                with self.subTest(field=field, value=value):
                    data = copy.deepcopy(VERDICT); data[field] = value; self.assert_refused(data, field)
        self.assertTrue(validate_verdict(None, PROFILES))
        for field, values in {'contract': ['TC-25', 'TC-0025\n', None],
                              'unit': ['TC-0026.1', 'TC-0025.0', 'TC-0025', 1],
                              'revision': ['a'*39, 'A'*40, True],
                              'report_sha256': ['a'*63, 'A'*64, True]}.items():
            for value in values:
                data = copy.deepcopy(VERDICT); data['subject'][field] = value; self.assert_refused(data, field)
        for status in ['HOLD', 'FAIL']:
            for reasons in [[], [dict(REASON, severity='warning')]]:
                data = copy.deepcopy(VERDICT); data.update(verdict=status, reasons=reasons)
                self.assert_refused(data, 'verdict')
        data = copy.deepcopy(VERDICT); data['reasons'] = [copy.deepcopy(REASON)]
        self.assert_refused(data, 'verdict')

    def test_reason_refusals(self):
        for patch, field in [({'id': '!'}, 'id'), ({'id': ''}, 'id'), ({'id': []}, 'id'),
                             ({'message': ''}, 'message'), ({'message': ' '}, 'message'),
                             ({'severity': 'fatal'}, 'severity'), ({'fix_target': None}, 'fix_target'),
                             ({'fix_target': 'Code'}, 'fix_target'), ({'fix_target': []}, 'fix_target'),
                             ({'location': {'path': 'x', 'line': True}}, 'line'),
                             ({'location': {'path': 'x', 'line': 0}}, 'line'),
                             ({'location': {'path': '', 'line': None}}, 'path'), ({'location': []}, 'location')]:
            data = copy.deepcopy(VERDICT); data['verdict'] = 'FAIL'
            data['reasons'] = [dict(REASON, **patch)]
            self.assert_refused(data, field)


class ReportTests(unittest.TestCase):
    def test_accepted_records_and_extraction(self):
        for revision in ['a'*40, 'b'*64]:
            for status in ['DONE', 'HOLD', 'FAIL']:
                data = copy.deepcopy(REPORT); data.update(revision=revision, status=status,
                    reasons=[] if status == 'DONE' else ['Needs a decision'])
                self.assertEqual(validate_report(data), [])
                self.assertEqual(radiant_yaml.load(extract_report_block(block(data))), data)
        self.assertEqual(validate_report(dict(REPORT, changed=[], checks=[])), [])
        self.assertIsNone(extract_report_block('# No block'))
        with self.assertRaisesRegex(ValueError, 'more than one'):
            extract_report_block(block(REPORT) * 2)

    def test_keys_and_types(self):
        self.assertTrue(validate_report(None))
        for key in REPORT:
            data = copy.deepcopy(REPORT); del data[key]
            self.assertTrue(any(key in e for e in validate_report(data)))
        for field, values in {'extra': [1], 'status': ['PASS', 'OTHER', None], 'contract': ['TC-25', None],
                              'unit': [None, 'TC-0026.1', 'TC-0025.0'], 'revision': ['a'*39, 'A'*40, True],
                              'changed': [None, [''], ['/absolute'], ['a/../b'], ['./a'], ['a//b'], ['a/.'], ['../x']],
                              'checks': [None, [None], [{'command': '', 'exit': 0}], [{'command': 'x', 'exit': True}],
                                         [{'command': 'x', 'exit': '0'}], [{'command': 'x'}],
                                         [{'exit': 0}], [{'command': 'x', 'exit': 0, 'other': True}]],
                              'reasons': [None, [''], [' '], [True]]}.items():
            for value in values:
                with self.subTest(field=field, value=value):
                    data = copy.deepcopy(REPORT); data[field] = value
                    self.assertTrue(any(field in e for e in validate_report(data)), validate_report(data))
        for status in ['HOLD', 'FAIL']:
            self.assertTrue(validate_report(dict(REPORT, status=status)))


class RecordCommandTests(unittest.TestCase):
    def invoke(self, command, source, stdin=None, structured=False, before=False):
        args = [sys.executable, '-B', str(ROOT / 'validators/check_dispatch.py'), command, source]
        if structured:
            if before:
                args.insert(3, '--json')
            else:
                args.append('--json')
        return subprocess.run(args, input=stdin, text=True, capture_output=True)

    def test_examples_and_stdin_both_modes(self):
        for command, path in [('verdict', 'docs/verdict.example.json'), ('report', 'docs/report.example.md')]:
            text = (ROOT / path).read_text()
            expected = json.loads(text) if command == 'verdict' else radiant_yaml.load(extract_report_block(text))
            for source, stdin in [(path, None), ('-', text)]:
                for structured in [False, True]:
                    response = self.invoke(command, source, stdin, structured)
                    self.assertEqual((response.returncode, response.stderr), (0, ''), response.stdout)
                    data = json.loads(response.stdout)
                    if structured:
                        self.assertEqual(validate_result(data), [])
                        self.assertEqual(data['data'], expected)
                        before = self.invoke(command, source, stdin, structured=True, before=True)
                        self.assertEqual((before.returncode, before.stderr), (0, ''))
                        before_data = json.loads(before.stdout)
                        self.assertEqual(validate_result(before_data), [])
                        self.assertEqual(before_data, data)
                    else:self.assertEqual(data, expected)

    def test_content_refusals_and_locations(self):
        for command, text, expected in [('verdict', '{}', 'format'), ('report', '# No block', 'without'),
                                        ('report', block(REPORT)*2, 'more than one'),
                                        ('report', '```yaml radiant-report\nstatus: &bad X\n```\n', 'line'),
                                        ('report', block(dict(REPORT, status='OTHER')), 'status')]:
            for structured in [False, True]:
                response = self.invoke(command, '-', text, structured)
                self.assertEqual((response.returncode, response.stderr), (1, ''))
                data = json.loads(response.stdout)
                messages = data['errors'] if not structured else [f['message'] for f in data['findings']]
                self.assertTrue(any(expected in m for m in messages), messages)
                if structured:
                    self.assertEqual(validate_result(data), [])
                    self.assertTrue(all(f['id'] == 'dispatch.'+command and f['location'] == {'path': '-', 'line': None} for f in data['findings']))
        for command in ['report', 'verdict']:
            response = self.invoke(command, 'missing-file', structured=True)
            self.assertEqual((response.returncode, response.stderr), (1, ''))
            data = json.loads(response.stdout)
            self.assertEqual(validate_result(data), [])
            self.assertEqual(data['findings'][0]['id'], 'dispatch.input')
            self.assertEqual(data['findings'][0]['location'], {'path': 'missing-file', 'line': None})
        response = self.invoke('report', '-', '# Prefix\n### Status\nFAIL\n'+block(REPORT))
        self.assertEqual(response.returncode, 0, response.stdout)

    def test_repository_rejects_invalid_examples(self):
        import tempfile
        from test_repository import copy_tracked
        with tempfile.TemporaryDirectory() as directory:
            root = Path(directory) / 'repo'; copy_tracked(root)
            for relative, invalid in [('docs/verdict.example.json', '{}'), ('docs/report.example.md', '# No block')]:
                path = root / relative; original = path.read_text(); path.write_text(invalid)
                response = subprocess.run([sys.executable, '-B', str(root / 'validators/check_repository.py'), '--json'], text=True, capture_output=True)
                self.assertEqual((response.returncode, response.stderr), (1, ''), response.stdout)
                data = json.loads(response.stdout)
                self.assertEqual(validate_result(data), [])
                self.assertTrue(any(f['id'] == 'repository.records' and f['location'] == {'path': relative, 'line': None} for f in data['findings']))
                path.write_text(original)
