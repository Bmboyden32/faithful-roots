#!/usr/bin/env python3
"""Build a deterministic static browser index. Source records are never modified."""
import argparse
import json
from pathlib import Path
import sys

ROOT = Path(__file__).resolve().parents[1]


def load_records(root, folder):
    path = root / 'data' / folder
    records = {}
    for file in sorted(path.rglob('*.json')):
        row = json.loads(file.read_text(encoding='utf-8-sig'))
        if not isinstance(row, dict) or not isinstance(row.get('id'), str) or not row['id']:
            raise ValueError(f'Missing record ID: {file}')
        if row['id'] in records:
            raise ValueError(f'Duplicate {folder} ID: {row["id"]}')
        records[row['id']] = row
    if not records:
        raise ValueError(f'No {folder} records at {path}')
    return dict(sorted(records.items()))


def build(root):
    people = load_records(root, 'people')
    relationships = load_records(root, 'relationships')
    for p in people.values():
        if not isinstance(p.get('name'), str) or not p['name']:
            raise ValueError(f'Missing person name: {p["id"]}')
    for r in relationships.values():
        for key in ('fromPersonId', 'toPersonId'):
            if r.get(key) not in people:
                raise ValueError(f'Unresolved endpoint {key}: {r["id"]}')
        if r['fromPersonId'] == r['toPersonId']:
            raise ValueError(f'Self relationship: {r["id"]}')
    research = json.loads((root / 'docs/research/VERIFICATION_PASS3_GENEALOGY_ACCOUNTS.json').read_text(encoding='utf-8-sig'))
    seen = set()
    for a in research['accounts']:
        if a['accountId'] in seen:
            raise ValueError(f'Duplicate account: {a["accountId"]}')
        seen.add(a['accountId'])
        for n, entry in enumerate(a['entries'], 1):
            if entry['personId'] not in people or entry['position'] != n:
                raise ValueError(f'Invalid entry: {a["accountId"]} {entry}')
    for mentions in research.get('supplementalMentions', {}).values():
        for ids in mentions.values():
            if any(i not in people for i in ids):
                raise ValueError('Unresolved supplemental genealogy entry')
    collective_ids = set()
    for entry in research.get('namedCollectiveEntries', []):
        cid = entry.get('id')
        if not cid or cid in collective_ids or cid in people:
            raise ValueError(f'Invalid or duplicate collective entry: {cid}')
        if entry.get('parentPersonId') not in people or not entry.get('name') or not entry.get('scriptureReferences'):
            raise ValueError(f'Unresolved collective entry: {cid}')
        collective_ids.add(cid)
    for old, canonical in research.get('personRedirects', {}).items():
        if old in people or canonical not in people or old == canonical:
            raise ValueError(f'Invalid retired person redirect: {old} -> {canonical}')
    payload = {'formatVersion': 1, 'people': list(people.values()), 'relationships': list(relationships.values()), 'genealogyResearch': research}
    return (json.dumps(payload, ensure_ascii=False, sort_keys=True, separators=(',', ':')) + '\n').encode('utf-8')


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--root', type=Path, default=ROOT)
    parser.add_argument('--check', action='store_true', help='Fail if committed browser index differs from source records')
    args = parser.parse_args()
    root = args.root.resolve()
    output = root / 'app-data/explorer.json'
    expected = build(root)
    if args.check:
        if not output.exists() or output.read_bytes().replace(b'\r\n', b'\n') != expected:
            sys.exit('Browser index is stale. Run python tools/build_explorer_data.py and commit app-data/explorer.json.')
    else:
        output.parent.mkdir(parents=True, exist_ok=True)
        output.write_bytes(expected)
    data = json.loads(expected)
    print(f'Browser index: {len(data["people"])} person records, {len(data["relationships"])} connections, {len(data["genealogyResearch"]["accounts"])} research accounts.')


if __name__ == '__main__':
    main()
