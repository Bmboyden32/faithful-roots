# Verification 3 — Genealogy research and targeted evidence corrections

Baseline: GitHub audit #10 (2,004 persons, 1,406 relationships, 4,653 reference occurrences). Local reconstruction matches baseline totals, not independently compared file-by-file with the live repository.

## Changes

- 24 person records updated; 11 additional person citations.
- 4 relationship evidence updates; no new connections or merges.
- Six independently ordered WEB genealogy research accounts, with 163 occurrence positions and 157 adjacent-link references to existing records. Positions are not distinct people.
- Six parallel-account identity candidates retained for controlled reconciliation. Ten NKJV spelling cross-check notes on existing occurrences.
- Matthew and Luke remain separate. Joseph is not asserted to be Jesus’ biological father; Luke is not designated Mary's genealogy.

## NKJV cross-check scope

The two Gospel accounts were compared for sequence, relation qualifiers and selected spelling differences; selected parallel Old Testament passages were consulted. No NKJV text is redistributed. Sources:
- https://www.biblegateway.com/passage/?search=Matthew+1%3A1-17%2CLuke+3%3A23-38&version=NKJV
- https://www.biblegateway.com/passage/?search=Matthew+1%3A1-17%2CGenesis+5%3A3-32%2CGenesis+11%3A10-26%2CRuth+4%3A18-22%2C1+Chronicles+1%3A1-4%2C1+Chronicles+1%3A24-28%2C1+Chronicles+2%3A1-15&version=NKJV%3BKJV%3BNIV
- https://www.biblegateway.com/passage/?search=Ezra+7%3A1-Ezra+7%3A5&version=NIV%3BNKJV

## Validation

All 2,004 persons and 1,406 relationships pass the supplied schemas and relationship endpoint checks; reconstructed audit findings: {'shared_name_or_alias': 272}. Expected reference occurrences: 4662. No Scripture or application files modified.

## Release limitations and next action

The repository's actual genealogy schema could not be obtained. The structured account file is located under docs/research, NOT data/genealogies; no application genealogy records are claimed. Obtain the actual repository genealogy schema and validation script before promoting these accounts into the application database. Verification 2 queues (807 pending identity pair decisions, 17 unresolved pairs, thousands of reference candidates and semantic relationship review) are not closed by this targeted pass. The six parallel candidates here are not automatic merges or a count of completed prior queue items. Full NKJV cross-verification and 66-book completeness remain incomplete. Begin interactive development as a clearly marked research preview while keeping these quality gates open; do not certify as complete.
