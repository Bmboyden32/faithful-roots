"""Build or check a lossless, chapter-addressable WEB USFM dataset.
Default is check-only. --build writes to a new or empty output directory.
No rendering or interpretation of USFM is performed.
"""
import argparse
import hashlib
import json
import re
import sys
import zipfile
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
ARCHIVE = ROOT / 'data/scripture/original/eng-web_usfm.zip'
OUTPUT = ROOT / 'data/scripture/web-preserved'
SHA256 = 'a12508411d99565f17597fc7bc48758db0a28e9370c08bbe24cd7c888939487f'
BOOKS = 'GEN EXO LEV NUM DEU JOS JDG RUT 1SA 2SA 1KI 2KI 1CH 2CH EZR NEH EST JOB PSA PRO ECC SNG ISA JER LAM EZK DAN HOS JOL AMO OBA JON MIC NAM HAB ZEP HAG ZEC MAL MAT MRK LUK JHN ACT ROM 1CO 2CO GAL EPH PHP COL 1TH 2TH 1TI 2TI TIT PHM HEB JAS 1PE 2PE 1JN 2JN 3JN JUD REV'.split()
COUNTS = [50,40,27,36,34,24,21,4,31,24,22,25,29,36,10,13,10,42,150,31,12,8,66,52,5,48,12,14,3,9,1,4,7,3,3,3,2,14,4,28,16,24,21,28,16,16,13,6,6,4,4,5,3,6,4,3,1,13,5,5,3,5,1,1,1,22]


def require(condition, message):
    if not condition:
        raise ValueError(message)


def digest(data):
    return hashlib.sha256(data).hexdigest()


def encode_json(record):
    return (json.dumps(record, ensure_ascii=False, indent=2) + '\n').encode('utf-8')


def expected_files(archive):
    original = archive.read_bytes()
    require(digest(original) == SHA256, 'Original archive checksum mismatch')
    records = {}
    with zipfile.ZipFile(archive) as source:
        require(source.testzip() is None, 'ZIP integrity check failed')
        for name in source.namelist():
            if not name.lower().endswith('.usfm'):
                continue
            raw = source.read(name)
            text = raw.decode('utf-8')  # Do not normalize BOM, whitespace or newlines.
            book_match = re.match(r'\ufeff?\\id[ \t]+(\S+)', text)
            require(book_match is not None, f'Missing book ID: {name}')
            book = book_match.group(1)
            if book not in BOOKS:
                continue
            require(book not in records, f'Duplicate book: {book}')
            markers = list(re.finditer(r'^\\c[ \t]+(\d+)(?=\s|$)', text, re.M))
            numbers = [int(m.group(1)) for m in markers]
            require(numbers == list(range(1, COUNTS[BOOKS.index(book)] + 1)), f'Chapter sequence mismatch: {book}')
            preamble = text[:markers[0].start()]
            chapters = [{'chapter': n, 'usfm': text[m.start():markers[i+1].start() if i+1 < len(markers) else len(text)]} for i,(n,m) in enumerate(zip(numbers,markers))]
            record = {'bookId': book, 'sourceFile': name, 'sourceSha256': digest(raw), 'preambleUsfm': preamble, 'chapters': chapters}
            rebuilt = (record['preambleUsfm'] + ''.join(c['usfm'] for c in record['chapters'])).encode('utf-8')
            require(rebuilt == raw, f'Byte round trip failed: {book}')
            verse_count = len(re.findall(r'^\\v[ \t]+', text, re.M))
            annotation_counts = {key:len(re.findall(pattern,text)) for key,pattern in {'redLetterStarts':r'\\wj(?=\s)', 'footnoteStarts':r'\\f(?=\s)', 'crossReferenceStarts':r'\\x(?=\s)', 'strongAttributeOccurrences':r'\bstrong="'}.items()}
            records[book] = (record, {'bookId':book,'file':f'{book}.json','sourceFile':name,'sourceSha256':digest(raw),'chapterCount':len(chapters),'verseRecordCount':verse_count, **annotation_counts})
    require(set(records) == set(BOOKS), 'Canonical book inventory mismatch')
    inventory = [records[b][1] for b in BOOKS]
    totals = {k:sum(b[k] for b in inventory) for k in ('chapterCount','verseRecordCount','redLetterStarts','footnoteStarts','crossReferenceStarts','strongAttributeOccurrences')}
    require(totals['chapterCount'] == 1189 and totals['verseRecordCount'] == 31103, 'Unexpected Scripture inventory')
    manifest = {'formatVersion':1,'sourceId':'web','canonId':'protestant-66','archiveSha256':SHA256,'representation':'lossless-usfm-chapter-blocks','bookCount':len(BOOKS),**totals,'books':inventory}
    return {**{f'{b}.json':encode_json(records[b][0]) for b in BOOKS},'manifest.json':encode_json(manifest)}, totals


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--archive',type=Path,default=ARCHIVE)
    parser.add_argument('--output',type=Path,default=OUTPUT)
    parser.add_argument('--build',action='store_true')
    args = parser.parse_args()
    expected,totals = expected_files(args.archive)
    if args.build:
        args.output.mkdir(parents=True,exist_ok=True)
        require(not any(args.output.iterdir()), 'Build output must be empty; existing data will not be overwritten')
        for name,data in expected.items():
            (args.output/name).write_bytes(data)
    require({p.name for p in args.output.glob('*.json')} == set(expected), 'Preserved JSON inventory mismatch')
    for name,data in expected.items():
        require((args.output/name).read_bytes() == data,f'Preserved JSON differs: {name}')
    print('PASS: All 66 canonical source files reconstruct byte-for-byte.')
    print('PASS: All 67 preserved JSON files match the original archive.')
    print(json.dumps(totals))
    print('Rendering, annotation interpretation and independent textual accuracy are not verified.')


if __name__ == '__main__':
    try:
        main()
    except (OSError,ValueError,zipfile.BadZipFile) as error:
        sys.exit(f'ERROR: {error}')
