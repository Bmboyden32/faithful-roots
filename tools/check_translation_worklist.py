#!/usr/bin/env python3
"""Check completeness of the research worklist against the static index, not Biblical truth."""
from pathlib import Path
import json
from collections import Counter
root = Path(__file__).resolve().parents[1]
index = json.loads((root/'app-data/explorer.json').read_text(encoding='utf-8'))
work = json.loads((root/'docs/research/SIX_TRANSLATION_REVIEW.json').read_text(encoding='utf-8'))
people = {p['id']: p for p in index['people']}
records = {r['personId']: r for r in work['records']}
assert len(records)==len(work['records']) and set(people)==set(records), 'Worklist ID coverage differs from index'
slots=0
for pid,p in people.items():
    r=records[pid]
    assert r['currentSex']==p['sex'], f'Stale classification: {pid}'
    assert r['scriptureReferences']==p['scriptureReferences'], f'Stale references: {pid}'
    assert set(r['translationChecks'])==set(work['translations']), f'Missing translation slots: {pid}'
    for check in r['translationChecks'].values():
        if check.get('status')=='evidence-reviewed':
            assert check.get('reference') and check.get('finding') and check.get('sourceUrl'), f'Missing comparison evidence: {pid}'
            slots+=1
assert slots==work['summary']['translationCheckSlotsWithInitialPassageReviewed']
assert dict(Counter(p['sex'] for p in people.values()))==work['summary']['currentSexCounts']
print(f'Worklist covers {len(people)} person records. Initial comparison slots with evidence: {slots}/{len(people)*len(work["translations"])}. Not a verification of Biblical truth.')
