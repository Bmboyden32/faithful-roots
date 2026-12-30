# Development 6 — Biblical parentage audit

Baseline: Development 5 browser index, associated with commit `6b02236` as shown in the prior successful workflows. Version remains 0.1.0 (in development).

## Results

| Metric | Before | After |
| --- | ---: | ---: |
| Person records | 2,004 | 2,004 |
| All relationship records | 1,407 | 1,433 |
| Biological-parent records | 245 | 850 |
| Parent-unspecified records | 700 | 121 |
| Reference occurrences screened | 4,668 | 4,714 |
| Unconnected person records | 530 | 527 |
| Shared-name or alias findings | 272 | 272 |

579 existing records were reclassified and 26 explicit biological links were added. 46 retained Table of Nations records received additional explanatory notes (and parallel references where appropriate). Existing record IDs are preserved, including IDs containing the legacy `parent-unspecified` string; the type field controls classification. The browser index is regenerated. No person records, genealogy accounts, themes, or original Scripture files are changed.

## Evidence policy

Classify a named immediate parent-child relationship as biological when the cited passage in ordinary family context supports that reading and no specific alternative relationship or identity conflict is known. Do not require a separate biological-mechanism statement. Retain uncertainty where a clan/founder list, distant ancestry, adoption, legal parentage, or overlapping identities prevents confident immediate parentage. A relationship stated in Scripture is not a modern genetic test. All person records remain in review; a corrected relationship does not certify the complete record.

Genesis 10:6–8 and the parallel account in 1 Chronicles 1 are a special case: KJV, NKJV, ESV, NIV and CSB use son/father terminology in the Genesis passage, while NLT uses descendant/ancestor terminology; NIV footnotes allow broader lineage. This patch does not treat translation variation as proof that Ham was not Cush's father. It displays the recorded father/son role, with genealogy immediacy unresolved, and preserves the evidence rather than automatically coloring all Table of Nations links as immediate biological. This is a conservative editorial choice, open to review. The six-translation comparison in this pass is limited to the documented Genesis 10 example, not every link.

Comparison: https://www.biblegateway.com/passage/?search=Genesis+10&version=NIV%3BNKJV%3BNLT%3BKJV%3BESV and https://www.biblegateway.com/passage/?search=Genesis+10%3A6-8&version=CSB%3BNKJV%3BNIV%3BESV

## Research files

- `research/BIOLOGICAL_PARENTAGE_AUDIT.json`: decision ledger for all baseline relationship records and the 26 additions, with cited WEB text, former/current type and reason. Non-parental and ancestry/account records are inventoried, not certified.
- `research/BIOLOGICAL_PARENTAGE_DISCOVERY_CANDIDATES.json`: 364 remaining candidate verse matches from a pattern-based scan of 31,103 WEB verse entries across 66 books. These are possible omissions or identity overlaps, not 364 verified missing links. The scan cannot capture every list, birth, pronoun, alias, or missing person.
- `research/BIOLOGICAL_PARENTAGE_PATCH_MANIFEST.json`: baseline hashes, affected source records and validation output.

## Validation and limitations

Locally reconstructed source data from the exact Development 5 packaged index. All 1,433 relationship records passed the available relationship JSON Schema. The existing explorer-index builder `--check` and database audit passed against the reconstructed data. The audit reports only the 272 existing shared-name/alias findings. Node syntax checking of the modified explorer source passed. This is not a live GitHub checkout or an actual deployment; the existing workflows and browser interactions still need testing after installation. Full manual canonical coverage and six-translation validation are incomplete. There are 121 unresolved parentage records and 364 discovery candidates; additional gaps may exist. No blanket merge of Matthew/Luke accounts or shared names was performed.

## Installation

This is an incremental patch, not a full repository. Back up or commit any local changes before copying. Use only against the Development 5 baseline; do not overlay a newer independently modified index or source file. Extract to a separate folder, copy the contents (app-data, data, docs, src) into the faithful-roots repository root, merge folders and replace matching files. In GitHub Desktop expect 657 changed/new files on an unchanged baseline. Commit: `Audit Biblical parentage and clarify recorded family roles`. Push, then check database validation, explorer index validation, Biblical data audit and Pages deployment. Test Cush/Ham, Hezron/Reuben, Jachin/Simeon, Jesse/David, and the royal lineage in the browser. Check red highlighting only for explicitly classified biological links; other types keep their existing line styles.
