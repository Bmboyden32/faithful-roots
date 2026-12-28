"""Validate the initial WEB research index, not its translation accuracy."""
import json
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
BOOKS = 'GEN EXO LEV NUM DEU JOS JDG RUT 1SA 2SA 1KI 2KI 1CH 2CH EZR NEH EST JOB PSA PRO ECC SNG ISA JER LAM EZK DAN HOS JOL AMO OBA JON MIC NAM HAB ZEP HAG ZEC MAL MAT MRK LUK JHN ACT ROM 1CO 2CO GAL EPH PHP COL 1TH 2TH 1TI 2TI TIT PHM HEB JAS 1PE 2PE 1JN 2JN 3JN JUD REV'.split()
CHAPTERS = [50,40,27,36,34,24,21,4,31,24,22,25,29,36,10,13,10,42,150,31,12,8,66,52,5,48,12,14,3,9,1,4,7,3,3,3,2,14,4,28,16,24,21,28,16,16,13,6,6,4,4,5,3,6,4,3,1,13,5,5,3,5,1,1,1,22]
# These entries contain footnotes only in the supplied USFM archive.
EXPECTED_EMPTY = {('LUK','17','36'), ('ACT','8','37'), ('ACT','15','34'), ('ACT','24','7'), ('ROM','16','25')}


def require(condition, message):
    if not condition:
        raise ValueError(message)


def unique_pairs(pairs):
    result = {}
    for key, value in pairs:
        require(key not in result, f'Duplicate JSON key: {key}')
        result[key] = value
    return result


def read(path):
    return json.loads(path.read_text(encoding='utf-8'), object_pairs_hook=unique_pairs)


def validate(folder):
    manifest = read(folder / 'manifest.json')
    require(manifest['sourceId'] == 'web' and manifest['canonId'] == 'protestant-66' and manifest['formatVersion'] == 1, 'Unexpected manifest identity or format')
    require([b['bookId'] for b in manifest['books']] == BOOKS, 'Manifest book list or order differs from Protestant canon')
    require({p.name for p in folder.glob('*.json')} == {'manifest.json'} | {b + '.json' for b in BOOKS}, 'Missing or extra Scripture JSON files')
    chapters = verses = headings = 0
    empty = set()
    for entry, book, expected in zip(manifest['books'], BOOKS, CHAPTERS):
        require(entry['file'] == book + '.json', f'{book}: wrong manifest filename')
        data = read(folder / entry['file'])
        require(data['bookId'] == book and data['name'] == entry['name'] and bool(data['name'].strip()), f'{book}: identity mismatch')
        content = data['chapters']
        require(set(content) == {str(n) for n in range(1, expected+1)} and entry['chapterCount'] == expected, f'{book}: chapter mismatch')
        count = 0
        for chapter, record in content.items():
            location = f'{book} {chapter}'
            items = record['verses']
            require(isinstance(items, dict) and bool(items), f'{location}: missing verses')
            require(set(items) == {str(n) for n in range(1, len(items)+1)}, f'{location}: verse numbering mismatch')
            for number, text in items.items():
                require(isinstance(text, str) and '\\' not in text, f'{location}:{number}: invalid text or unprocessed marker')
                if not text.strip():
                    empty.add((book, chapter, number))
            require(isinstance(record['headings'], list), f'{location}: invalid headings')
            for heading in record['headings']:
                require(heading['beforeVerse'] in items and heading['marker'] in {'d','sp','ms1','cl'} and isinstance(heading['text'], str) and bool(heading['text'].strip()) and '\\' not in heading['text'], f'{location}: invalid heading')
                headings += 1
            count += len(items)
        require(count == entry['verseRecordCount'], f'{book}: verse count differs from manifest')
        chapters += len(content)
        verses += count
    require(chapters == manifest['chapterCount'] == 1189, 'Total chapter count mismatch')
    require(verses == manifest['verseRecordCount'] == 31103, 'Total verse record count mismatch')
    require(empty == EXPECTED_EMPTY, f'Unexpected empty verse entries: {sorted(empty ^ EXPECTED_EMPTY)}')
    require(headings == 177, 'Heading count mismatch')
    print(f'PASS: {len(BOOKS)} books, {chapters} chapters, {verses} numbered verse records')
    print(f'PASS: {headings} headings and {len(empty)} expected footnote-only entries')
    print('Scripture structural validation passed. Textual accuracy is not verified.')


if __name__ == '__main__':
    try:
        validate(ROOT / 'data/scripture/web')
    except (OSError, ValueError, KeyError, TypeError, AttributeError) as error:
        print(f'ERROR: {error}', file=sys.stderr)
        sys.exit(1)
