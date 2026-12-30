# Development 7 — Parentage, navigation and directional routes

Version 0.1.0 (in development). Install over Development 6 only. Merge the extracted folders into the repository root, replacing matching files. No Scripture source, theme palette or logo assets are changed.

## Database review

- 2,004 person records; 1,433 relationships; 4,717 reference occurrences; 527 unconnected person records; 272 shared-name groups.
- All 121 remaining unspecified parent links reviewed against their existing WEB citations. 91 reclassified as biological-parent; 30 retained with a specific exception note. Biological-parent records: 941 (previously 850).
- 39 formerly unknown sex classifications updated on cited evidence (1,072 male, 124 female, 808 unknown).
- Original IDs, account order and person review status preserved. No merges. No new person or relationship records.
- Ordinary named kinship language is accepted in immediate family context unless there is specific contrary evidence. A named individual is not automatically identified with a nation, clan or place. Review status is separate from textual certainty.
- Genesis 10 comparison includes KJV, NKJV, ESV, NIV, NLT and CSB. Other decisions primarily use the cited WEB passages. This is not a completed six-translation audit of all records. See research/DEVELOPMENT_7_PARENTAGE_REVIEW.json for decisions and retained exceptions.

## Interface

- Selected explicit biological parent-child edges are red; both parents are highlighted where displayed. Reciprocal kinship labels use documented edges, not marriage as ancestry.
- Back/Forward uses browser history; single selection does not create a new tree navigation entry, double-click/tap rebuilds and centers without changing zoom.
- Independent ancestor and descendant depths 0–8. Four above and four below are supported. Large trees may be limited for usability; the visible status reports truncation. Genealogy accounts are ordered Scripture entries, not guaranteed immediate generations.
- Continuous touch drag, pinch zoom, normal desktop wheel scrolling. Actual hardware testing remains required.
- Relationship Explorer offers a graphical, scrollable route with up/down/across indicators, step controls, clickable people and supporting references. General connections and Scripture accounts are not represented as confirmed biological lineages.

## Validation and limits

Local JSON schema and index regeneration checks passed against the reconstructed Development 6 baseline. The existing local audit reports only the 272 shared-name groups. Isolated Chromium fixtures tested all 91 reclassified red connectors, both-parent highlighting, Back/Forward, depth controls, directional routes and emulated mobile continuous dragging. Live network loading, deployment, browser reload restoration, physical touch hardware and very large tree performance remain to be confirmed. Full Biblical accuracy, identity reconciliation and six-translation verification remain incomplete. All records retain their review status. The future design and animation overhaul is deferred.
