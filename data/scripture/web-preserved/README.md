# WEB — formatting-preserving source dataset

This is a derived, lossless USFM representation of the 66-book Protestant canon from `../original/eng-web_usfm.zip`. World English Bible text is public domain; preserve the original publisher notices and translation identity. The unchanged archive remains authoritative for this import, including its additional books and ancillary files.

Each book JSON contains its exact UTF-8 preamble and an ordered array of chapter blocks, each retaining the original USFM text including chapter marker, whitespace, verse labels, paragraph and heading markers, words-of-Jesus markers, notes, references and word attributes. Joining the preamble and chapter blocks without separators reconstructs the original book bytes. The manifest provides canonical book order, archive and book checksums, and inventory counts. Annotation counts are marker/attribute occurrences, not distinct verses or unique annotations.

This is NOT a rendered Bible or a verified textual edition. No USFM markers are removed or interpreted here, including unknown ones. Future rendering must handle markers explicitly and fail visibly on unsupported content; markers may span structural boundaries. Footnote-only entries must not be discarded. The existing `../web/` research index is unchanged and is not a full-fidelity display source. Independent textual accuracy and annotation interpretation remain unverified.

From repository root, validate (read-only):

```sh
python tools/preserve_web_formatting.py
```

To regenerate into a separate empty directory:

```sh
python tools/preserve_web_formatting.py --build --output /path/to/empty/directory
```

The validator checks the pinned original archive hash and ZIP integrity, canonical inventory, reconstruction, and exact generated JSON bytes. Changes to the archive or output must be reviewed explicitly, not silently accepted.
