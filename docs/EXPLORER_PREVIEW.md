# Step 13.1 — Explorer development preview

Version remains 0.1.0 (in development). This additive package introduces `explore.html`, a static client-side people directory, profile and relationship explorer, and ordered genealogy research viewer. The homepage and existing theme files are untouched. The preview uses the existing theme bootstrap and CSS variables when available; its Appearance link goes back to the homepage. No new theme preference storage is introduced.

## Data and integrity

- `app-data/explorer.json` is generated, not authoritative. The authoritative source remains `data/people/`, `data/relationships/`, and `docs/research/VERIFICATION_PASS3_GENEALOGY_ACCOUNTS.json`.
- Baseline reconstructed from the ordered import and verification archives: 2,004 person records, 1,406 relationship records, 4,662 reference occurrences, 530 unconnected person records. Counts match the screenshot of audit #11; a live checkout was not available.
- The generated index contains all source record fields and the six research accounts. These accounts are displayed as research, not migrated to the dedicated genealogy schema. Matthew 1 and Luke 3 remain independent; Matthew's supplemental entries include Jesus and Mary. No source data or Scripture files are overwritten.
- All person records remain in review. No completeness claim is made. Path search uses recorded edges in either direction and labels each step; a path is not proof of biological kinship.
- The existing schema and audit workflows are unchanged. New `Validate Explorer Index` workflow compares the index to the checked-out source files, ignoring Windows CRLF line endings in the generated file only. It is read-only and does not automatically publish new data. Future data changes must regenerate the index with `python tools/build_explorer_data.py` from the repository root and commit the updated index in the same change. `--check` checks freshness without writing. The builder requires only Python's standard library.

## Installation and checks

Copy the contents of the package into the repository root (including `.github`). Seven new files are expected. Push via GitHub Desktop. Check `Validate Explorer Index` and Pages deployment in GitHub Actions. If index validation fails, do not assume the displayed index represents the live source; investigate the source mismatch and regenerate from the actual checkout.

Open the deployed `explore.html` directly. Check Adam's profile, search Sarai, filter unconnected records, find a path from Adam to Eve, select Matthew 1 and Luke 3 separately, and check appearance and mobile layout. The homepage navigation will be integrated in a later change once the actual homepage source is available.

## Test record

All reconstructed person/relationship records passed the supplied JSON schemas; relationship endpoints and all genealogy entry IDs passed the index builder. Deterministic index check and JavaScript syntax check passed. Isolated Chromium DOM tests using the actual generated data with mocked fetch/history passed for initial count, pagination, alias search, unconnected filter, one-link Adam/Eve path, profile navigation and URL construction, separate genealogy sequences, no-result state, narrow viewport overflow and load error state. Browser network navigation was blocked by the test environment, so actual HTTP deployment, browser history persistence and existing theme integration are untested. The existing application files were not available for live comparison.

## Next

Integrate with the existing homepage and theme system after obtaining a current source snapshot. Build the interactive visual family graph, richer filters, timeline and Scripture reader. Dedicated genealogy schema integration, NKJV cross-verification, identity resolution, coverage audit, accessibility and end-to-end browser testing remain open.
