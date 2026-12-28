"""Convert the supplied WEB Classic USFM archive into a verse research index.
Usage: python tools/convert_web.py path/to/eng-web_usfm.zip
No external dependencies. This is not a full USFM rendering engine.
"""
import argparse
import hashlib
import json
import re
import zipfile
from pathlib import Path

BOOKS = "GEN EXO LEV NUM DEU JOS JDG RUT 1SA 2SA 1KI 2KI 1CH 2CH EZR NEH EST JOB PSA PRO ECC SNG ISA JER LAM EZK DAN HOS JOL AMO OBA JON MIC NAM HAB ZEP HAG ZEC MAL MAT MRK LUK JHN ACT ROM 1CO 2CO GAL EPH PHP COL 1TH 2TH 1TI 2TI TIT PHM HEB JAS 1PE 2PE 1JN 2JN 3JN JUD REV".split()
CHAPTER_COUNTS = [50,40,27,36,34,24,21,4,31,24,22,25,29,36,10,13,10,42,150,31,12,8,66,52,5,48,12,14,3,9,1,4,7,3,3,3,2,14,4,28,16,24,21,28,16,16,13,6,6,4,4,5,3,6,4,3,1,13,5,5,3,5,1,1,1,22]
BODY = {'p','q1','q2','m','mi','pi1','li1','b','nb'}
HEADINGS = {'d','sp','ms1','cl'}
META = {'id','ide','h','toc1','toc2','toc3','mt1','mt2','mt3'}


def plain(text):
    text = re.sub(r'\\(f|x)\s.*?\\\1\*', '', text, flags=re.S)
    text = re.sub(r'\\(\+?w)\s+([^|\\]+)\|[^\\]*\\\1\*', r'\2', text)
    text = re.sub(r'\\(?:wj|qs|bk)\*|\\(?:wj|qs|bk)\s+', '', text)
    if '\\' in text:
        raise ValueError(f'Unprocessed inline marker: {text[:200]}')
    return ' '.join(text.split())


def parse(book, source):
    result = {'bookId': book, 'name': '', 'chapters': {}}
    chapter = None
    verse = None
    pending = []
    for line in source.splitlines():
        if not line.strip():
            continue
        match = re.fullmatch(r'\\(\w+)(?:\s+(.*))?', line)
        if not match:
            raise ValueError(f'{book}: unsupported line {line[:100]}')
        tag, content = match.group(1), (match.group(2) or '').strip()
        if tag in META:
            if tag == 'h':
                result['name'] = content
        elif tag == 'c':
            key = str(int(content))
            if key in result['chapters']:
                raise ValueError(f'{book}: duplicate chapter {key}')
            chapter = {'verses': {}, 'headings': []}
            result['chapters'][key] = chapter
            verse = None
        elif tag == 'v':
            key, _, text = content.partition(' ')
            if chapter is None or not key.isdigit() or key in chapter['verses']:
                raise ValueError(f'{book}: invalid or duplicate verse {key}')
            for marker, heading in pending:
                chapter['headings'].append({'beforeVerse': key, 'marker': marker, 'text': heading})
            pending.clear()
            verse = [plain(text)]
            chapter['verses'][key] = verse
        elif tag in BODY:
            if content:
                if verse is None:
                    raise ValueError(f'{book}: text outside numbered verse')
                verse.append(plain(content))
        elif tag in HEADINGS:
            if content:
                pending.append((tag, plain(content)))
        else:
            raise ValueError(f'{book}: unsupported marker {tag}')
    if pending:
        raise ValueError(f'{book}: unattached headings')
    for chapter in result['chapters'].values():
        for key, parts in chapter['verses'].items():
            chapter['verses'][key] = ' '.join(part for part in parts if part)
    return result


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('archive', type=Path)
    parser.add_argument('--output', type=Path, default=Path(__file__).resolve().parents[1] / 'data/scripture/web')
    args = parser.parse_args()
    data = {}
    files = {}
    with zipfile.ZipFile(args.archive) as archive:
        if archive.testzip() is not None:
            raise ValueError('ZIP integrity check failed')
        for name in archive.namelist():
            if not name.lower().endswith('.usfm'):
                continue
            source = archive.read(name).decode('utf-8-sig')
            match = re.search(r'^\\id\s+(\S+)', source, re.M)
            if not match:
                raise ValueError(f'Missing book ID: {name}')
            book = match.group(1)
            if book not in BOOKS:
                continue
            if book in data:
                raise ValueError(f'Duplicate book: {book}')
            parsed = parse(book, source)
            expected = CHAPTER_COUNTS[BOOKS.index(book)]
            if list(parsed['chapters']) != [str(i) for i in range(1, expected+1)]:
                raise ValueError(f'Unexpected chapter sequence: {book}')
            if not all(ch['verses'] for ch in parsed['chapters'].values()):
                raise ValueError(f'Empty chapter: {book}')
            if sum(len(ch['verses']) for ch in parsed['chapters'].values()) != len(re.findall(r'^\\v\s', source, re.M)):
                raise ValueError(f'Verse record count mismatch: {book}')
            data[book] = parsed
            files[book] = name
    if set(data) != set(BOOKS):
        raise ValueError(f'Missing books: {set(BOOKS) - set(data)}')
    args.output.mkdir(parents=True, exist_ok=True)
    manifest = {'sourceId': 'web', 'title': 'World English Bible Classic', 'license': 'Public Domain', 'sourceArchive': args.archive.name, 'archiveSha256': hashlib.sha256(args.archive.read_bytes()).hexdigest(), 'canonId': 'protestant-66', 'formatVersion': 1, 'books': [], 'chapterCount': 0, 'verseRecordCount': 0}
    for book in BOOKS:
        record = data[book]
        chapters = len(record['chapters'])
        verses = sum(len(ch['verses']) for ch in record['chapters'].values())
        manifest['books'].append({'bookId': book, 'name': record['name'], 'file': f'{book}.json', 'sourceFile': files[book], 'chapterCount': chapters, 'verseRecordCount': verses})
        manifest['chapterCount'] += chapters
        manifest['verseRecordCount'] += verses
        (args.output / f'{book}.json').write_text(json.dumps(record, ensure_ascii=False, indent=2)+'\n', encoding='utf-8')
    (args.output / 'manifest.json').write_text(json.dumps(manifest, ensure_ascii=False, indent=2)+'\n', encoding='utf-8')
    print(f"Converted {len(BOOKS)} books, {manifest['chapterCount']} chapters, {manifest['verseRecordCount']} numbered verse records.")


if __name__ == '__main__':
    main()
