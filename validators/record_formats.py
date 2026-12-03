"""Strict schema 1 verdict and unit report validation without storage or I/O."""

import re

from validator_output import keys, text, validate_finding

FIX_TARGETS = ('Frame', 'Challenge', 'Spec', 'Design', 'Plan', 'Task Contract',
               'Procedure', 'Verification Rule', 'Knowledge', 'Context', 'Operational Memory')
REPORT_FENCE = re.compile(r'(?m)^```yaml radiant-report[ \t]*\n(.*?)^```[ \t]*$', re.S)


def full_commit(value):
    return isinstance(value, str) and re.fullmatch(r'[0-9a-f]{40}|[0-9a-f]{64}', value) is not None


def subject_errors(contract, unit, revision, where, require_unit=False):
    errors = []
    if not isinstance(contract, str) or not re.fullmatch(r'TC-[0-9]{4}', contract):
        errors.append(f'{where}.contract: expected TC-0000')
    if unit is not None or require_unit:
        if (not isinstance(unit, str) or not re.fullmatch(r'TC-[0-9]{4}\.[1-9][0-9]*', unit)
                or unit.split('.')[0] != contract):
            errors.append(f'{where}.unit: expected a unit of this contract')
    if not full_commit(revision):
        errors.append(f'{where}.revision: expected a full lowercase hex commit')
    return errors


def validate_verdict(data, profiles):
    errors = keys(data, ('format', 'schema', 'verdict', 'by', 'subject', 'reasons'), where='verdict')
    if not isinstance(data, dict):
        return errors
    if data.get('format') != 'verdict':
        errors.append('format: expected verdict')
    if type(data.get('schema')) is not int or data['schema'] != 1:
        errors.append('schema: expected integer 1')
    verdict = data.get('verdict')
    if verdict not in ('PASS', 'HOLD', 'FAIL'):
        errors.append('verdict: expected PASS, HOLD or FAIL')
    author = data.get('by')
    if not isinstance(author, str) or author not in {'orchestrator', 'human', *profiles}:
        errors.append('by: expected orchestrator, human or a registered profile')
    subject = data.get('subject')
    errors += keys(subject, ('contract', 'unit', 'revision', 'report_sha256'), where='subject')
    if isinstance(subject, dict):
        errors += subject_errors(subject.get('contract'), subject.get('unit'), subject.get('revision'), 'subject')
        digest = subject.get('report_sha256')
        if digest is not None and (not isinstance(digest, str) or not re.fullmatch(r'[0-9a-f]{64}', digest)):
            errors.append('subject.report_sha256: expected 64 lowercase hex characters or null')
    reasons = data.get('reasons')
    if not isinstance(reasons, list):
        errors.append('reasons: expected a list')
        return errors
    for index, reason in enumerate(reasons):
        where = f'reasons[{index}]'
        errors += validate_finding(reason, where, ('fix_target',))
        if not isinstance(reason, dict):
            continue
        ident = reason.get('id')
        if not isinstance(ident, str) or not re.fullmatch(r'[A-Za-z0-9][A-Za-z0-9._-]*', ident):
            errors.append(f'{where}.id: expected a finding token')
        if 'fix_target' in reason and reason['fix_target'] not in FIX_TARGETS:
            errors.append(f'{where}.fix_target: expected a Constitution layer')
    has_error = any(isinstance(reason, dict) and reason.get('severity') == 'error' for reason in reasons)
    if verdict == 'PASS' and has_error:
        errors.append('verdict: PASS cannot have an error reason')
    if verdict in ('HOLD', 'FAIL') and not has_error:
        errors.append('verdict: HOLD and FAIL require an error reason')
    return errors


def extract_report_block(markdown):
    blocks = REPORT_FENCE.findall(markdown)
    if len(blocks) > 1:
        raise ValueError('more than one radiant-report block')
    return blocks[0] if blocks else None


def validate_report(data):
    errors = keys(data, ('contract', 'unit', 'status', 'revision', 'changed', 'checks', 'reasons'), where='report')
    if not isinstance(data, dict):
        return errors
    errors += subject_errors(data.get('contract'), data.get('unit'), data.get('revision'), 'report', True)
    status = data.get('status')
    if status not in ('DONE', 'HOLD', 'FAIL'):
        errors.append('status: expected DONE, HOLD or FAIL')
    changed = data.get('changed')
    if not isinstance(changed, list):
        errors.append('changed: expected a list of paths')
    else:
        for index, path in enumerate(changed):
            if (not text(path) or path.startswith('/')
                    or any(part in ('', '.', '..') for part in path.rstrip('/').split('/'))
                    or path.endswith('//')):
                errors.append(f'changed[{index}]: path outside the project or not normalized')
    checks = data.get('checks')
    if not isinstance(checks, list):
        errors.append('checks: expected a list')
    else:
        for index, check in enumerate(checks):
            where = f'checks[{index}]'
            errors += keys(check, ('command', 'exit'), where=where)
            if isinstance(check, dict):
                if not text(check.get('command')):
                    errors.append(f'{where}.command: expected non-empty text')
                if type(check.get('exit')) is not int:
                    errors.append(f'{where}.exit: expected an integer')
    reasons = data.get('reasons')
    if not isinstance(reasons, list):
        errors.append('reasons: expected a list')
    else:
        for index, reason in enumerate(reasons):
            if not text(reason):
                errors.append(f'reasons[{index}]: expected non-empty text')
        if status in ('HOLD', 'FAIL') and not reasons:
            errors.append('reasons: HOLD and FAIL require at least one reason')
    return errors
