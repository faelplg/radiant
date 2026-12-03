"""Schema 1 validator results, findings and their deterministic JSON rendering."""

import json
from pathlib import Path

CATALOG = {
    'check_repository.py': tuple('repository.' + name for name in (
        'delegation', 'dispatch', 'practices', 'contracts', 'portability', 'links',
        'constitution', 'records', 'aborted')),
    'check_project.py': tuple('project.' + name for name in (
        'checkout', 'map', 'pin', 'clean', 'path', 'profile')),
    'check_dispatch.py': tuple('dispatch.' + name for name in (
        'input', 'units', 'routing', 'routing.harness-without-adapter', 'verdict', 'report')),
    'check_contract.py': ('contract.input', 'contract.content'),
}
COMMANDS = ('units', 'routing', 'verdict', 'report')


def text(value):
    return isinstance(value, str) and bool(value.strip())


def keys(data, required, optional=(), where='result'):
    if not isinstance(data, dict):
        return [f'{where}: expected an object']
    return ([f'{where}: missing {key!r}' for key in sorted(set(required) - set(data))]
            + [f'{where}: unknown key {key!r}' for key in sorted(set(data) - set(required) - set(optional))])


def validate_finding(data, where='finding', optional=()):
    errors = keys(data, ('id', 'severity', 'location', 'message'), optional, where)
    if not isinstance(data, dict):
        return errors
    if not text(data.get('id')):
        errors.append(f'{where}.id: expected non-empty text')
    if data.get('severity') not in ('error', 'warning'):
        errors.append(f'{where}.severity: expected error or warning')
    if not text(data.get('message')):
        errors.append(f'{where}.message: expected non-empty text')
    location = data.get('location')
    if location is not None:
        errors += keys(location, ('path', 'line'), where=where + '.location')
        if isinstance(location, dict):
            if not text(location.get('path')):
                errors.append(f'{where}.location.path: expected non-empty text')
            line = location.get('line')
            if line is not None and (type(line) is not int or line < 1):
                errors.append(f'{where}.location.line: expected a positive integer or null')
    return errors


def finding(ident, message, path=None, line=None):
    return {'id': ident, 'severity': 'error',
            'location': None if path is None else {'path': str(path), 'line': line},
            'message': message}


def result(validator, command, findings, data=None):
    failed = any(item['severity'] == 'error' for item in findings)
    return {'format': 'validator-result', 'schema': 1, 'validator': validator,
            'command': command, 'status': ('HOLD' if validator == 'check_project.py' else 'FAIL') if failed else 'PASS',
            'findings': findings, 'data': None if failed else data}


def render_json(data):
    return json.dumps(data, ensure_ascii=False) + '\n'


def validate_result(data):
    errors = keys(data, ('format', 'schema', 'validator', 'command', 'status', 'findings', 'data'))
    if not isinstance(data, dict):
        return errors
    if data.get('format') != 'validator-result':
        errors.append('format: expected validator-result')
    if type(data.get('schema')) is not int or data['schema'] != 1:
        errors.append('schema: expected integer 1')
    validator, command = data.get('validator'), data.get('command')
    known = isinstance(validator, str) and validator in CATALOG
    if not known:
        errors.append('validator: unknown script')
    if (validator == 'check_dispatch.py' and command not in COMMANDS
            or validator != 'check_dispatch.py' and command is not None):
        errors.append('command: does not fit validator')
    findings = data.get('findings')
    if not isinstance(findings, list):
        errors.append('findings: expected a list')
        return errors
    for index, item in enumerate(findings):
        where = f'findings[{index}]'
        errors += validate_finding(item, where)
        if isinstance(item, dict) and known and item.get('id') not in CATALOG[validator]:
            errors.append(f'{where}.id: not in validator catalog')
    failed = any(isinstance(item, dict) and item.get('severity') == 'error' for item in findings)
    expected = ('HOLD' if validator == 'check_project.py' else 'FAIL') if failed else 'PASS'
    if data.get('status') != expected:
        errors.append(f'status: expected {expected}')
    if data.get('status') != 'PASS' and data.get('data') is not None:
        errors.append('data: must be null unless status is PASS')
    if data.get('status') == 'PASS':
        payload = data.get('data')
        if not isinstance(payload, dict):
            errors.append('data: expected the successful validator value')
        elif validator == 'check_repository.py':
            errors += keys(payload, ('documents', 'links'), where='data')
            for name in ('documents', 'links'):
                if type(payload.get(name)) is not int or payload[name] < 0:
                    errors.append(f'data.{name}: expected a non-negative integer')
        elif validator == 'check_project.py':
            import re
            errors += keys(payload, ('revision', 'stack_pack'), where='data')
            revision = payload.get('revision')
            if not isinstance(revision, str) or not re.fullmatch(r'[0-9a-f]{40}|[0-9a-f]{64}', revision):
                errors.append('data.revision: expected a full commit')
            if payload.get('stack_pack') is not None and not text(payload['stack_pack']):
                errors.append('data.stack_pack: expected non-empty text or null')
        elif validator == 'check_dispatch.py':
            if command == 'units':
                errors += keys(payload, ('units',), where='data')
                units = payload.get('units')
                if not isinstance(units, list) or not all(isinstance(unit, dict) for unit in units):
                    errors.append('data.units: expected a list of objects')
            elif command == 'routing':
                errors += keys(payload, ('schema', 'rules', 'default'), where='data')
                if type(payload.get('schema')) is not int or payload['schema'] not in (1, 2):
                    errors.append('data.schema: expected integer 1 or 2')
                rules = payload.get('rules')
                if not isinstance(rules, list) or not all(isinstance(rule, dict) for rule in rules):
                    errors.append('data.rules: expected a list of objects')
                candidates = payload.get('default')
                if (not isinstance(candidates, list) or not candidates
                        or not all(isinstance(candidate, dict) and isinstance(candidate.get('harness'), str)
                                   for candidate in candidates)):
                    errors.append('data.default: expected a non-empty list of objects with string harnesses')
            elif command == 'verdict':
                # record_formats imports our shared finding helpers.
                from record_formats import validate_verdict
                try:
                    registry = json.loads((Path(__file__).resolve().parents[1]
                                           / 'skills/radiant-delegation/agents.json').read_text(encoding='utf-8'))
                    profiles = {agent.get('name') for agent in registry.get('agents', [])}
                    errors += ['data.' + message for message in validate_verdict(payload, profiles)]
                except (OSError, ValueError) as error:
                    errors.append(f'data.verdict: cannot read profiles: {error}')
            elif command == 'report':
                from record_formats import validate_report
                errors += ['data.' + message for message in validate_report(payload)]
        elif validator == 'check_contract.py':
            errors += keys(payload, ('template_version', 'practices'), where='data')
            version = payload.get('template_version')
            if version is not None and not isinstance(version, str):
                errors.append('data.template_version: expected a string or null')
            practices = payload.get('practices')
            if not isinstance(practices, list) or not all(isinstance(practice, str) for practice in practices):
                errors.append('data.practices: expected a list of strings')
    return errors


class Findings:
    """Collect repository messages with their family and known source path."""

    def __init__(self, items, ident, path=None):
        self.items, self.ident, self.path = items, ident, path

    def at(self, path):
        return Findings(self.items, self.ident, path)

    def append(self, message):
        self.items.append(finding(self.ident, message, self.path))

    def extend(self, messages):
        for message in messages:
            self.append(message)
