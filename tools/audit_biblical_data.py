"""Read-only screening of Faithful Roots records against the WEB research index.
Findings are review candidates, not determinations of Biblical truth or identity.
Run: python tools/audit_biblical_data.py [--output PATH]
"""
import argparse
from collections import Counter, defaultdict
import json
from pathlib import Path
import re
import unicodedata


def normalize(text):
    return ''.join(c for c in unicodedata.normalize('NFKD', text.casefold())
                   if not unicodedata.combining(c)).replace('’', "'")


def names(person):
    return {normalize(x) for x in [person['name'], *person.get('aliases', [])] if x}


def mentioned(person, text):
    text = normalize(text)
    return any(re.search(r'(?<!\w)' + re.escape(n) + r'(?!\w)', text) for n in names(person))


def read_records(root, kind):
    folder = root / 'data' / kind
    if not folder.is_dir():
        raise ValueError(f'Missing directory: {folder}')
    records = {}
    for file in sorted(folder.glob('*.json')):
        record = json.loads(file.read_text(encoding='utf-8'))
        if record['id'] in records:
            raise ValueError(f'Duplicate ID: {record["id"]}')
        records[record['id']] = record
    return records


def audit(root):
    people, relations = (read_records(root, kind) for kind in ('people', 'relationships'))
    index = root / 'data/scripture/web'
    manifest = json.loads((index / 'manifest.json').read_text(encoding='utf-8'))
    books = {}
    for b in manifest['books']:
        d = json.loads((index / b['file']).read_text(encoding='utf-8'))
        books[d['name']] = d['chapters']
    if len(books) != 66:
        raise ValueError('Expected 66 books in the research index')
    def lookup(ref):
        m = re.fullmatch(r'(.+) (\d+):(\d+)(?:-(\d+))?', ref)
        if m:
            book, ch, start, end = m.groups()
            a, b = int(start), int(end or start)
            verses = books.get(book, {}).get(ch, {}).get('verses', {})
            if a > b or b-a > 1000 or any(str(i) not in verses for i in range(a,b+1)):
                return None
            return ' '.join(verses[str(i)] for i in range(a,b+1))
        m = re.fullmatch(r'(.+) (\d+) \(superscription\)', ref)
        if m:
            headings = books.get(m[1], {}).get(m[2], {}).get('headings', [])
            text = ' '.join(h['text'] for h in headings if h.get('marker') == 'd')
            return text or None
        return None
    findings = []
    def flag(category, ids, detail):
        findings.append({'category':category, 'recordIds':ids, 'detail':detail})
    refs_checked = 0
    coverage = Counter()
    for kind, records in [('person',people),('relationship',relations)]:
        for rid, rec in records.items():
            snippets = []
            for ref in rec.get('scriptureReferences', []):
                refs_checked += 1
                text = lookup(ref)
                if text is None:
                    flag('reference_not_resolved',[rid],ref)
                else:
                    snippets.append(text)
                    coverage[next((b for b in books if ref.startswith(b+' ')), '?')] += 1
            if not rec.get('scriptureReferences'):
                flag('no_reference',[rid],kind)
            if kind == 'person':
                if snippets and not mentioned(rec, ' '.join(snippets)):
                    flag('person_name_not_found',[rid], 'No literal name or alias in resolved passages.')
            else:
                for endpoint in ('fromPersonId','toPersonId'):
                    pid = rec[endpoint]
                    if pid not in people:
                        flag('missing_endpoint',[rid,pid],endpoint)
                    elif snippets and not mentioned(people[pid], ' '.join(snippets)):
                        flag('endpoint_name_not_found',[rid,pid], 'May be a pronoun, spelling variant, or contextual reference.')
                if rec['fromPersonId'] == rec['toPersonId']:
                    flag('self_relationship',[rid],rec['type'])
    name_index = defaultdict(list)
    for rid, p in people.items():
        for n in names(p): name_index[n].append(rid)
    for n, ids in sorted(name_index.items()):
        if len(ids)>1:
            flag('shared_name_or_alias',sorted(ids),n)
    pairs = defaultdict(list)
    linked = set()
    biological = defaultdict(set)
    for rid, r in relations.items():
        a,b,t = r['fromPersonId'],r['toPersonId'],r['type']
        linked.update((a,b))
        if t in ('spouse','sibling','half-sibling','relative'): a,b=sorted((a,b))
        pairs[(a,b,t)].append(rid)
        if t=='biological-parent': biological[b].add(a)
    for (a,b,t), ids in sorted(pairs.items()):
        if len(ids)>1: flag('repeated_relationship',sorted(ids),t)
    for child, parents in sorted(biological.items()):
        if len(parents)>2: flag('multiple_biological_parents',[child,*sorted(parents)],'More than two recorded biological parents.')
    # Only biological parent edges are checked here, not the two Gospel genealogies.
    for child in sorted(biological):
        seen=set(); todo=list(biological[child])
        while todo:
            node=todo.pop()
            if node==child:
                flag('biological_ancestry_cycle',[child],'A biological parent path returns to its starting person.');break
            if node not in seen:
                seen.add(node);todo.extend(biological.get(node,()))
    return {'scope':{'people':len(people),'relationships':len(relations),'books':len(books),'referenceOccurrencesChecked':refs_checked,'unconnectedPeople':len(set(people)-linked),'personReviewStatuses':dict(Counter(p.get('reviewStatus','missing') for p in people.values()))},'resolvedReferenceOccurrencesByBook':{b:coverage[b] for b in books},'findingCounts':dict(Counter(f['category'] for f in findings)), 'findings':findings}


def main():
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--root',type=Path,default=Path(__file__).resolve().parents[1])
    parser.add_argument('--output',type=Path,help='Optional new report file outside Scripture/database directories.')
    args=parser.parse_args(); result=audit(args.root)
    if args.output:
        target=args.output.resolve(); root=args.root.resolve()
        if target.is_relative_to(root/'data'):
            parser.error('Reports must not be written inside data/')
        with target.open('x',encoding='utf-8') as file:
            json.dump(result,file,ensure_ascii=False,indent=2);file.write('\n')
    print(json.dumps({k:v for k,v in result.items() if k not in ('findings','resolvedReferenceOccurrencesByBook')},indent=2))
    print('Screening only: no records changed; Biblical meaning and completeness not verified.')

if __name__=='__main__': main()
