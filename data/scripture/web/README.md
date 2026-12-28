# WEB Classic research index

Source: World English Bible Classic, eBible.org (https://ebible.org/eng-web/).
Public domain; World English Bible is a trademark of eBible.org.
Source package: eng-web_usfm.zip; the package copyright notice identifies the 2020 stable text edition and is dated December 24, 2026.

The manifest records the source ZIP SHA-256 and book filenames. The index contains the 66 Protestant books in canonical order, 1,189 chapters and 31,103 numbered verse records (including five with no main verse text). Additional books are not included in this index.

The JSON is a plain-text research index, not a full USFM edition or publication-ready Bible reader. Paragraph and poetry layout, Strong's annotations, footnotes and cross-references are omitted from the index; headings are stored separately with their USFM marker and following verse. Keep the original archive for complete annotations and formatting. Whitespace is normalized; verse numbering is taken from the source, not from NKJV. No verse gaps are filled or renumbered. Individual verse accuracy and NKJV versification correspondence have not been fully audited.

Each book has a `chapters` object keyed by chapter number, containing `verses` keyed by verse number and a `headings` array. The manifest provides canonical order and file paths. Empty verse records are retained because the source may contain only a footnote. Do not treat blank records as evidence that text was omitted by the converter without consulting the source.

To regenerate from the repository root (requires Python 3, no third-party packages):

```sh
python tools/convert_web.py path/to/eng-web_usfm.zip
```

Keep the original ZIP unchanged. Structural checks verify book IDs, chapter sequences, duplicate verse IDs, and numbered verse record counts; these do not establish Biblical or textual accuracy. The existing database validator does not yet cover this Scripture index.
