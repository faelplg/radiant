"""Validate result invariants and exercise both CLI renderings on the same inputs."""

import copy
import json
import os
from pathlib import Path
import subprocess
import sys
import tempfile
import unittest

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / 'validators'))
from validator_output import CATALOG, finding, result, render_json, validate_result


class ResultFormatTests(unittest.TestCase):
    def test_valid_results_and_reproducible_json(self):
        for validator, ids in CATALOG.items():
            command = 'units' if validator == 'check_dispatch.py' else None
            for ident in ids:
                data = result(validator, command, [finding(ident, 'Failure', 'input.md')])
                self.assertEqual(validate_result(data), [], data)
                self.assertEqual(render_json(data), json.dumps(data, ensure_ascii=False) + '\n')
                self.assertEqual(list(data), ['format', 'schema', 'validator', 'command', 'status', 'findings', 'data'])
        data = result('check_repository.py', None, [], {'documents': 1, 'links': 2})
        data['findings'] = [dict(finding('repository.links', 'Warning'), severity='warning')]
        self.assertEqual(validate_result(data), [])

    def test_refusals(self):
        base = result('check_dispatch.py', 'routing', [finding('dispatch.routing', 'Failure', '-')])
        changes = [({'extra': 1}, 'unknown'), ({'schema': True}, 'schema'), ({'schema': 2}, 'schema'),
                   ({'format': 'other'}, 'format'), ({'validator': 'unknown'}, 'validator'),
                   ({'status': 'PASS'}, 'status'), ({'status': 'HOLD'}, 'status'),
                   ({'data': {}}, 'data'), ({'command': None}, 'command'), ({'command': 'other'}, 'command'),
                   ({'findings': None}, 'findings')]
        for patch, field in changes:
            with self.subTest(patch=patch):
                data = copy.deepcopy(base); data.update(patch)
                self.assertTrue(any(field in e for e in validate_result(data)), validate_result(data))
        for key in base:
            data = copy.deepcopy(base); del data[key]
            self.assertTrue(validate_result(data), key)
        for patch in [{'id': 'project.pin'}, {'severity': 'fatal'}, {'message': ''}, {'message': '  '},
                      {'location': {}}, {'location': 'input'}, {'location': {'path': '', 'line': None}},
                      {'location': {'path': '-', 'line': 0}}, {'location': {'path': '-', 'line': True}},
                      {'location': {'path': '-', 'line': None, 'extra': 1}}, {'extra': 1}]:
            with self.subTest(finding=patch):
                data = copy.deepcopy(base); data['findings'][0].update(patch)
                self.assertTrue(validate_result(data))
        for key in base['findings'][0]:
            data = copy.deepcopy(base); del data['findings'][0][key]
            self.assertTrue(validate_result(data))
        for validator, command, status, ident in [('check_project.py', None, 'FAIL', 'project.pin'),
                                                  ('check_contract.py', 'units', 'FAIL', 'contract.content')]:
            data = result(validator, command, [finding(ident, 'Failure')]); data['status'] = status
            self.assertTrue(validate_result(data))
        self.assertTrue(validate_result(None))
        self.assertTrue(validate_result(dict(base, findings=[None])))
        self.assertTrue(validate_result(dict(base, findings=[])))


class SuccessfulPayloadTests(unittest.TestCase):
    def assert_payload_refused(self, command, payload, validator='check_dispatch.py'):
        errors = validate_result(result(validator, command, [], payload))
        self.assertTrue(errors, (validator, command, payload))
        self.assertTrue(all(error.startswith('data') for error in errors), errors)

    def assert_payload_keys(self, command, payload, validator='check_dispatch.py'):
        for key in payload:
            with self.subTest(missing=key):
                changed = copy.deepcopy(payload)
                del changed[key]
                self.assert_payload_refused(command, changed, validator)
        self.assert_payload_refused(command, dict(payload, unexpected=True), validator)
        self.assert_payload_refused(command, [], validator)

    def test_units_payload(self):
        valid = {'units': [{}]}
        self.assertEqual(validate_result(result('check_dispatch.py', 'units', [], valid)), [])
        self.assertEqual(validate_result(result('check_dispatch.py', 'units', [], {'units': []})), [])
        self.assert_payload_keys('units', valid)
        for units in (None, {}, 'units', [None], ['unit'], [1]):
            with self.subTest(units=units):
                self.assert_payload_refused('units', {'units': units})

    def test_routing_payload(self):
        # This validates the published folded shape, not the routing policy rules.
        valid = {'schema': 1, 'rules': [{}], 'default': [{'harness': 'codex'}]}
        for schema in (1, 2):
            self.assertEqual(validate_result(result('check_dispatch.py', 'routing', [],
                                                   dict(valid, schema=schema))), [])
        self.assert_payload_keys('routing', valid)
        # Exact malformed PASS payload from the Copilot review of PR #83.
        self.assertTrue(validate_result(result('check_dispatch.py', 'routing', [], {'unexpected': True})))
        for schema in (True, False, None, 0, 3, '1', 1.0):
            with self.subTest(schema=schema):
                self.assert_payload_refused('routing', dict(valid, schema=schema))
        for rules in (None, {}, 'rules', [None], ['rule'], [1]):
            with self.subTest(rules=rules):
                self.assert_payload_refused('routing', dict(valid, rules=rules))
        for default in (None, {}, 'default', [], [None], ['candidate'], [{}],
                        [{'harness': None}], [{'harness': 1}], [{'harness': True}]):
            with self.subTest(default=default):
                self.assert_payload_refused('routing', dict(valid, default=default))
        shallow = dict(valid, rules=[], default=[{'harness': 'unknown-harness', 'effort': 'unlisted'}])
        self.assertEqual(validate_result(result('check_dispatch.py', 'routing', [], shallow)), [])

    def test_verdict_payload(self):
        valid = json.loads((ROOT / 'docs/verdict.example.json').read_text())
        profiles = json.loads((ROOT / 'skills/radiant-delegation/agents.json').read_text())['agents']
        for author in ['human', 'orchestrator', *(profile['name'] for profile in profiles)]:
            self.assertEqual(validate_result(result('check_dispatch.py', 'verdict', [],
                                                   dict(valid, by=author))), [])
        self.assert_payload_keys('verdict', valid)
        for change in ({'verdict': 'OTHER'}, {'by': 'unknown-profile'}, {'schema': True},
                       {'reasons': []}):
            with self.subTest(change=change):
                self.assert_payload_refused('verdict', dict(valid, **change))

    def test_verdict_profile_input_failure(self):
        from unittest.mock import patch
        payload = json.loads((ROOT / 'docs/verdict.example.json').read_text())
        with patch.object(Path, 'read_text', side_effect=OSError('fixture registry read denied')):
            self.assert_payload_refused('verdict', payload)
        with patch.object(Path, 'read_text', return_value='{'):
            self.assert_payload_refused('verdict', payload)

    def test_report_payload(self):
        import radiant_yaml
        from record_formats import extract_report_block
        valid = radiant_yaml.load(extract_report_block((ROOT / 'docs/report.example.md').read_text()))
        self.assertEqual(validate_result(result('check_dispatch.py', 'report', [], valid)), [])
        self.assert_payload_keys('report', valid)
        for change in ({'status': 'OTHER'}, {'unit': 'TC-9999.1'}, {'status': 'HOLD'},
                       {'checks': [{'command': 'test', 'exit': True}]}):
            with self.subTest(change=change):
                self.assert_payload_refused('report', dict(valid, **change))

    def test_contract_payload(self):
        valid = {'template_version': '0.4', 'practices': ['tdd']}
        for version in (None, '0.4'):
            self.assertEqual(validate_result(result('check_contract.py', None, [],
                                                   dict(valid, template_version=version))), [])
        self.assert_payload_keys(None, valid, 'check_contract.py')
        for version in (True, 1, [], {}):
            with self.subTest(version=version):
                self.assert_payload_refused(None, dict(valid, template_version=version), 'check_contract.py')
        for practices in (None, {}, 'tdd', [None], [1], [True]):
            with self.subTest(practices=practices):
                self.assert_payload_refused(None, dict(valid, practices=practices), 'check_contract.py')


class JsonCommandTests(unittest.TestCase):
    def setUp(self):
        self.temp = tempfile.TemporaryDirectory(prefix='radiant-json-')
        self.addCleanup(self.temp.cleanup)
        self.dir = Path(self.temp.name)

    def invoke(self, root, validator, args, stdin=None, env=None):
        return subprocess.run([sys.executable, '-B', str(root / 'validators' / validator), *args],
                              input=stdin, text=True, capture_output=True, cwd=root, env=env)

    def pair(self, root, validator, args, stdin=None, env=None):
        plain = self.invoke(root, validator, args, stdin, env)
        structured = self.invoke(root, validator, ['--json', *args], stdin, env)
        self.assertEqual(structured.stderr, '')
        self.assertEqual(structured.returncode, plain.returncode, structured.stdout)
        data = json.loads(structured.stdout)
        self.assertEqual(validate_result(data), [], data)
        self.assertEqual(structured.stdout, render_json(data))
        self.assertEqual(data['status'], 'PASS' if plain.returncode == 0 else
                         'HOLD' if validator == 'check_project.py' else 'FAIL')
        messages = [f['message'] for f in data['findings']]
        if validator in ('check_dispatch.py', 'check_contract.py'):
            self.assertEqual(plain.stderr, '')
            self.assertEqual(plain.stdout, json.dumps({'errors': messages} if messages else data['data'], ensure_ascii=False) + '\n')
        elif validator == 'check_repository.py':
            if messages:
                prefix = 'FAIL: ' if data['findings'][0]['id'] == 'repository.aborted' else 'FAIL:\n'
                self.assertEqual((plain.stdout, plain.stderr), ('', prefix + '\n'.join(messages) + '\n'))
            else:
                self.assertEqual((plain.stdout, plain.stderr),
                    (f"PASS: {data['data']['documents']} documents; {data['data']['links']} local links.\n", ''))
        elif messages:
            self.assertEqual((plain.stdout, plain.stderr), ('', 'HOLD: ' + messages[0] + '\n'))
        else:
            pack = data['data']['stack_pack']; suffix = f' Stack pack: {pack}.' if pack else ''
            self.assertEqual((plain.stdout, plain.stderr), (f"PASS: Radiant {data['data']['revision']}; pin and paths checked. Task authorization is separate.{suffix}\n", ''))
        return data

    def test_real_success_payloads_validate(self):
        for validator, args in [
            ('check_dispatch.py', ['units', 'templates/task-contract.md']),
            ('check_dispatch.py', ['routing', 'tests/fixtures/routing-schema1.json']),
            ('check_dispatch.py', ['routing', 'docs/routing.example.json']),
            ('check_dispatch.py', ['verdict', 'docs/verdict.example.json']),
            ('check_dispatch.py', ['report', 'docs/report.example.md']),
            ('check_contract.py', ['docs/plans/TC-0006-structured-validator-output.md'])]:
            with self.subTest(validator=validator, args=args):
                data = self.pair(ROOT, validator, args)
                self.assertEqual(data['status'], 'PASS')

    def test_dispatch_renderings_positions_and_locations(self):
        for command, source, stdin, ident, line in [
            ('units', 'templates/task-contract.md', None, None, None),
            ('units', '-', '# No block', 'dispatch.units', None),
            ('units', 'missing.md', None, 'dispatch.input', None),
            ('routing', 'docs/routing.example.json', None, None, None),
            ('routing', 'tests/fixtures/routing-schema1.json', None, None, None),
            ('routing', '-', '{', 'dispatch.input', 1),
            ('routing', '-', '{}', 'dispatch.routing', None)]:
            with self.subTest(command=command, source=source):
                data = self.pair(ROOT, 'check_dispatch.py', [command, source], stdin)
                after = self.invoke(ROOT, 'check_dispatch.py', [command, source, '--json'], stdin)
                self.assertEqual(json.loads(after.stdout), data)
                if ident:
                    self.assertEqual(data['findings'][0]['id'], ident)
                    self.assertEqual(data['findings'][0]['location'], {'path': source, 'line': line})
        from test_dispatch_formats import schema2_fixture
        for schema in [1, 2]:
            routing = json.loads((ROOT / 'tests/fixtures/routing-schema1.json').read_text()) if schema == 1 else schema2_fixture()
            if schema == 1:routing['default'] = [{'harness': 'unknown-harness'}]
            else:routing['resolution']['implementation'][0]['harness'] = 'unknown-harness'
            data = self.pair(ROOT, 'check_dispatch.py', ['routing', '-'], json.dumps(routing))
            self.assertIn('dispatch.routing.harness-without-adapter', [f['id'] for f in data['findings']])
        routing = {'schema': 1, 'rules': [{'id': 'x harness without an adapter', 'when': 'Docs', 'use': [{'harness': 'codex'}]}], 'default': [{'harness': 'codex'}]}
        data = self.pair(ROOT, 'check_dispatch.py', ['routing', '-'], json.dumps(routing))
        self.assertEqual([f['id'] for f in data['findings']], ['dispatch.routing'])
        config = self.dir / 'radiant'; config.mkdir()
        (config / 'routing.json').write_text('{}')
        data = self.pair(ROOT, 'check_dispatch.py', ['routing'], env=dict(os.environ, XDG_CONFIG_HOME=str(self.dir)))
        self.assertEqual(data['findings'][0]['location']['path'], str(config / 'routing.json'))

    def test_contract_renderings_and_input_locations(self):
        self.pair(ROOT, 'check_contract.py', ['docs/plans/TC-0006-structured-validator-output.md'])
        for args, stdin, ident, path in [(['-'], '# Missing sections', 'contract.content', '-'),
            (['missing.md'], None, 'contract.input', 'missing.md'),
            (['templates/task-contract.md', '--profile', 'missing-profile.md'], None, 'contract.input', 'missing-profile.md')]:
            data = self.pair(ROOT, 'check_contract.py', args, stdin)
            self.assertEqual(data['findings'][0]['id'], ident)
            self.assertEqual(data['findings'][0]['location'], {'path': path, 'line': None})
        after = self.invoke(ROOT, 'check_contract.py', ['templates/task-contract.md', '--json'])
        self.assertEqual(validate_result(json.loads(after.stdout)), [])

    def test_repository_families_and_aborted(self):
        from test_repository import copy_tracked
        root = self.dir / 'repo'; copy_tracked(root)
        self.pair(root, 'check_repository.py', [])
        for relative, change, ident in [
            ('docs/routing.example.json', lambda s: s.replace('"build"', '"BAD"', 1), 'repository.dispatch'),
            ('skills/radiant-delegation/agents.json', lambda s: s.replace('"deep"', '"BAD"', 1), 'repository.delegation'),
            ('engineering/practices/tdd.md', lambda s: s.replace('## Verification', 'Verification'), 'repository.practices'),
            ('docs/plans/TC-0006-structured-validator-output.md', lambda s: s.replace('# 18. Owner decisions', '# No decisions'), 'repository.contracts')]:
            path = root / relative; original = path.read_text(); path.write_text(change(original))
            data = self.pair(root, 'check_repository.py', [])
            matches = [f for f in data['findings'] if f['id'] == ident]
            self.assertTrue(matches, data)
            self.assertEqual(matches[0]['location'], {'path': relative, 'line': None})
            path.write_text(original)
        path = root / 'docs/x.md'; path.write_text('/home/example/private/\n[missing](missing.md)\n')
        data = self.pair(root, 'check_repository.py', [])
        self.assertEqual([f['id'] for f in data['findings']], ['repository.portability', 'repository.links'])
        self.assertTrue(all(f['location'] == {'path': 'docs/x.md', 'line': None} for f in data['findings']))
        path.unlink()
        (root / 'adapters/codex/provides.json').write_text('{}')
        data = self.pair(root, 'check_repository.py', [])
        adapter_findings = [f for f in data['findings'] if f['message'].startswith('adapters/')]
        self.assertTrue(adapter_findings)
        self.assertTrue(all(f['location'] is None for f in adapter_findings))
        (root / 'docs/routing.example.json').unlink()
        data = self.pair(root, 'check_repository.py', [])
        self.assertEqual([f['id'] for f in data['findings']], ['repository.aborted'])
        self.assertIsNone(data['findings'][0]['location'])

    def test_constitution_finding_has_no_location(self):
        from test_repository import copy_tracked
        root = self.dir / 'repo'
        copy_tracked(root)
        duplicate = root / 'constitution/duplicate.md'
        duplicate.write_bytes((root / 'constitution/CONSTITUTION.md').read_bytes())
        response = self.invoke(root, 'check_repository.py', ['--json'])
        self.assertEqual((response.returncode, response.stderr), (1, ''))
        data = json.loads(response.stdout)
        self.assertEqual(validate_result(data), [])
        findings = [item for item in data['findings'] if item['id'] == 'repository.constitution']
        self.assertEqual(len(findings), 1)
        self.assertIsNone(findings[0]['location'])

    def test_radiant_dependency_failures_have_no_location(self):
        from test_repository import copy_tracked
        root = self.dir / 'repo'
        copy_tracked(root)
        requirements = root / 'skills/radiant-delegation/requirements.json'
        original = requirements.read_bytes()
        for contents in (None, b'{'):
            with self.subTest(requirements=contents):
                if contents is None:
                    requirements.unlink()
                else:
                    requirements.write_bytes(contents)
                response = self.invoke(root, 'check_dispatch.py',
                                       ['--json', 'units', 'templates/task-contract.md'])
                self.assertEqual((response.returncode, response.stderr), (1, ''))
                data = json.loads(response.stdout)
                self.assertEqual(validate_result(data), [])
                self.assertEqual(len(data['findings']), 1)
                self.assertEqual(data['findings'][0]['id'], 'dispatch.input')
                self.assertIsNone(data['findings'][0]['location'])
                requirements.write_bytes(original)
        (root / 'engineering/engineering-baseline.md').unlink()
        response = self.invoke(root, 'check_contract.py',
                               ['--json', 'docs/plans/TC-0006-structured-validator-output.md'])
        self.assertEqual((response.returncode, response.stderr), (1, ''))
        data = json.loads(response.stdout)
        self.assertEqual(validate_result(data), [])
        self.assertEqual(len(data['findings']), 1)
        self.assertEqual(data['findings'][0]['id'], 'contract.input')
        self.assertIsNone(data['findings'][0]['location'])

    def test_project_families_stack_pack_and_git_failure(self):
        from test_integration import IntegrationTests
        fixture = IntegrationTests('test_demerzel_example_profile_passes'); fixture.setUp()
        self.addCleanup(fixture.doCleanups)
        root, project = fixture.root, fixture.project
        for key in fixture.config:
            if key != 'radiant_revision':fixture.config[key] = None
        fixture.write_map()
        data = self.pair(root, 'check_project.py', [str(project)])
        self.assertEqual(data['data'], {'revision': fixture.revision, 'stack_pack': None})
        fixture.profile('- Stack pack: `typescript-bun`\n')
        self.assertEqual(self.pair(root, 'check_project.py', [str(project)])['data']['stack_pack'], 'typescript-bun')
        fixture.profile('- Stack pack: `missing-pack`\n')
        data = self.pair(root, 'check_project.py', [str(project)])
        self.assertEqual(data['findings'][0]['location'], {'path': 'PROFILE.md', 'line': None})
        self.assertEqual(data['findings'][0]['id'], 'project.profile')
        fixture.config['engineering_profile'] = None
        for field, value, ident in [('radiant_revision', '0'*40, 'project.pin'), ('frame', 'absent.md', 'project.path')]:
            original = fixture.config[field]; fixture.config[field] = value; fixture.write_map()
            data = self.pair(root, 'check_project.py', [str(project)])
            self.assertEqual(data['findings'][0]['id'], ident)
            self.assertEqual(data['findings'][0]['location'], {'path': '.radiant.json', 'line': None})
            fixture.config[field] = original
        fixture.write_map()
        (root / 'dirty').write_text('dirty')
        data = self.pair(root, 'check_project.py', [str(project)])
        self.assertEqual(data['findings'][0]['id'], 'project.clean')
        self.assertIsNone(data['findings'][0]['location'])
        (root / 'dirty').unlink(); (project / '.radiant.json').unlink()
        data = self.pair(root, 'check_project.py', [str(project)])
        self.assertEqual(data['findings'][0]['id'], 'project.map')
        self.assertEqual(data['findings'][0]['location'], {'path': '.radiant.json', 'line': None})
        import shutil
        shutil.rmtree(root / '.git')
        data = self.pair(root, 'check_project.py', [str(project)])
        self.assertEqual(data['findings'][0]['id'], 'project.checkout')
        self.assertIsNone(data['findings'][0]['location'])
        self.assertEqual(data['findings'][0]['message'], 'fatal: not a git repository (or any of the parent directories): .git')

    def test_usage_errors_remain_argparse(self):
        for validator, args in [('check_repository.py', ['other']), ('check_project.py', []),
                                ('check_dispatch.py', []), ('check_contract.py', [])]:
            for option in [[], ['--json']]:
                data = self.invoke(ROOT, validator, option + args)
                self.assertEqual(data.returncode, 2)
                self.assertEqual(data.stdout, '')
                self.assertIn('usage:', data.stderr)
