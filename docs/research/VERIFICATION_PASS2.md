# Verification 2 — Consolidated evidence and coverage

Baseline matched GitHub audit #9 using reconstructed prior import ZIPs, not a live checkout.

- 157 new person citations in 55 existing records; 3 additional explicit relationship records.
- 30 newly documented pair decisions; 853 pairs inventoried, 807 pending.
- 1406 relationship records screened for cited-passage co-occurrence and wording hints, not semantic certification.
- 3129 STEP candidate entries parsed; 21596 candidate/verse pairs in full named-form reference lists.
- 530 person records without a recorded relationship.
- No identity merges, deletions, Scripture changes or review-status promotions.

## Local audit

```json
{
  "before": {
    "people": 2004,
    "relationships": 1403,
    "books": 66,
    "referenceOccurrencesChecked": 4493,
    "unconnectedPeople": 532,
    "personReviewStatuses": {
      "in-review": 2004
    }
  },
  "after": {
    "people": 2004,
    "relationships": 1406,
    "books": 66,
    "referenceOccurrencesChecked": 4653,
    "unconnectedPeople": 530,
    "personReviewStatuses": {
      "in-review": 2004
    }
  },
  "findings": {
    "shared_name_or_alias": 272
  },
  "coverage": {
    "one-record-citation": 2872,
    "anchored-citation-candidate": 14104,
    "no-record-name-in-WEB-verse": 1160,
    "no-name-or-alias-candidate": 1291,
    "identity-or-context-review": 2037,
    "reference-not-resolved": 128,
    "multiple-record-citations": 4
  },
  "pairDecisions": {
    "pending": 807,
    "separate-textual-entries": 28,
    "unresolved": 17,
    "merge-supported": 1
  },
  "relationshipScreening": {
    "both-endpoints-in-cited-passage": 1269,
    "split-context-or-nonliteral-review": 137
  }
}
```

## Coverage method

Read explicit full reference tokens from the PERSON section of the supplied STEPBible TIPNR file, not abbreviated Total lines. Collapse verse-letter subdivisions; report unsupported tokens separately. Match names/aliases and citations to the local WEB index. A match is a review lead, not proof of identity. The source includes groups, variants and disputed identifications; no records created from this screening.

## Remaining limitations

- No merges applied. Pair decisions are textual distinctions or unresolved cases, not final identity certification.
- Full named-form subrecords parsed with explicit book.chapter.verse tokens; verse-letter subdivisions collapsed; LXX/unsupported tokens retained separately. PERSON section contains groups and ambiguous entries; no automatic person creation.
- Coverage counts are candidate-ID/verse pairs, not unique people or exhaustive Scripture citations. Name matching and co-occurrence are screening only.
- No NKJV cross-verification, live checkout comparison, or complete semantic verification. All person records remain in-review.
- Gospel genealogy application records not altered. No Scripture text changed.

## Attribution

Reconstructed from supplied import archives through Verification 1; baseline matches audit #9. WEB index supplied in project archives. STEPBible TIPNR, Tyndale House Cambridge, CC BY 4.0 (https://github.com/STEPBible/STEPBible-Data ; https://creativecommons.org/licenses/by/4.0/). Derived candidate/reference data, not an authoritative identity mapping.
