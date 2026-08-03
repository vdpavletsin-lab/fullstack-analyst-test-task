#!/usr/bin/env python3
from __future__ import annotations

from pathlib import Path
import json
import sys
import xml.etree.ElementTree as ET
import yaml

ROOT = Path(__file__).resolve().parents[1]

REQUIRED_FILES = [
    'README.md',
    'docs/task-1-bpmn.md',
    'docs/task-2-product-publication.md',
    'docs/task-3-registration-api.md',
    'docs/interview-notes.md',
    'diagrams/task1-equipment-issuance.bpmn',
    'diagrams/task1-equipment-issuance.svg',
    'diagrams/task2-product-publication-use-cases.svg',
    'diagrams/task2-product-publication-flow.svg',
    'diagrams/task3-registration-algorithm.svg',
    'openapi/user-registration.yaml',
]


def fail(message: str) -> None:
    print(f'[FAIL] {message}', file=sys.stderr)
    raise SystemExit(1)


def resolve_local_ref(document: dict, ref: str):
    if not ref.startswith('#/'):
        return
    current = document
    for part in ref[2:].split('/'):
        part = part.replace('~1', '/').replace('~0', '~')
        if not isinstance(current, dict) or part not in current:
            fail(f'Unresolved OpenAPI reference: {ref}')
        current = current[part]


def walk_refs(node, document):
    if isinstance(node, dict):
        for key, value in node.items():
            if key == '$ref' and isinstance(value, str):
                resolve_local_ref(document, value)
            else:
                walk_refs(value, document)
    elif isinstance(node, list):
        for value in node:
            walk_refs(value, document)


def validate_openapi() -> None:
    path = ROOT / 'openapi/user-registration.yaml'
    with path.open(encoding='utf-8') as fh:
        spec = yaml.safe_load(fh)
    if not isinstance(spec, dict):
        fail('OpenAPI document is not a mapping')
    if spec.get('openapi') != '3.0.3':
        fail('Expected OpenAPI 3.0.3')
    for key in ('info', 'paths', 'components'):
        if key not in spec:
            fail(f'Missing OpenAPI top-level key: {key}')
    endpoint = spec.get('paths', {}).get('/api/v1/auth/register', {}).get('post')
    if not endpoint:
        fail('Registration endpoint is missing')
    required_responses = {'201', '400', '409', '422', '429', '500'}
    actual = set(endpoint.get('responses', {}))
    missing = required_responses - actual
    if missing:
        fail(f'Missing OpenAPI responses: {sorted(missing)}')
    walk_refs(spec, spec)
    print('[OK] OpenAPI YAML and local references')


def validate_bpmn() -> None:
    path = ROOT / 'diagrams/task1-equipment-issuance.bpmn'
    tree = ET.parse(path)
    root = tree.getroot()
    ns = {'bpmn': 'http://www.omg.org/spec/BPMN/20100524/MODEL'}
    processes = root.findall('bpmn:process', ns)
    participants = root.findall('bpmn:collaboration/bpmn:participant', ns)
    if len(processes) < 2:
        fail('Expected company and supplier processes in BPMN')
    if len(participants) < 2:
        fail('Expected two participants in BPMN collaboration')

    ids = set()
    duplicates = set()
    for element in root.iter():
        element_id = element.attrib.get('id')
        if element_id:
            if element_id in ids:
                duplicates.add(element_id)
            ids.add(element_id)
    if duplicates:
        fail(f'Duplicate BPMN ids: {sorted(duplicates)}')

    ref_attributes = ('sourceRef', 'targetRef', 'processRef', 'messageRef', 'dataStoreRef', 'bpmnElement')
    unresolved = []
    for element in root.iter():
        for attr in ref_attributes:
            ref = element.attrib.get(attr)
            if ref and ref not in ids:
                unresolved.append((element.attrib.get('id', element.tag), attr, ref))
    if unresolved:
        fail(f'Unresolved BPMN references: {unresolved[:5]}')
    print('[OK] BPMN XML syntax, IDs and references')


def validate_json_examples() -> None:
    for path in sorted((ROOT / 'examples').glob('*.json')):
        with path.open(encoding='utf-8') as fh:
            json.load(fh)
    print('[OK] JSON examples')


def validate_files() -> None:
    missing = [name for name in REQUIRED_FILES if not (ROOT / name).exists()]
    if missing:
        fail(f'Missing required files: {missing}')
    print('[OK] Required repository files')


def main() -> None:
    validate_files()
    validate_openapi()
    validate_bpmn()
    validate_json_examples()
    print('All checks passed.')


if __name__ == '__main__':
    main()
