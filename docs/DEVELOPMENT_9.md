# Development 9 — Functional navigation, identity and family structure

Version 0.1.0 (in development). Overlay for Development 8, commit `c08ebd3`. This is a functional release, not the planned visual/theme overhaul.

## Installation — important: three deletions

Copy the contents of the ZIP to the existing `faithful-roots` repository, replacing matching files. Then delete exactly these three retired source files from the repository (not from the ZIP):

- `data/people/shemida-father-of-likhi.json`
- `data/relationships/shemida-father-of-likhi-parent-unspecified-aniam.json`
- `data/relationships/shemida-father-of-likhi-parent-unspecified-likhi.json`

Do NOT delete the two other relationships whose filenames begin `shemida-father-of-likhi`: their stable IDs have been retained and the endpoints corrected. These deletions are required to make the source records match the new deterministic index. The retired person ID is redirected in the browser. No other deletion is required.

Commit only after checking the file count and exact deletions in GitHub Desktop. Suggested summary: `Improve search navigation and household structure; reconcile biblical identities`.

## Changes

- Rebuilt functional homepage links and feature cards, with the same shared appearance preferences, existing theme variables and existing branding assets. The original exact current homepage source was not present in the archived overlays, and the remote fetch failed; the replacement follows the existing screenshot's branding and content structure. It is not a pixel-identical restoration. Timeline remains planned.
- One search-as-you-type field for tree and both route endpoints. Exact matches first; similar spellings follow. Identifying information is generated from existing record descriptions, explicit parents/children/spouses and Scripture references. Record ID is a final fallback for collisions. People directory and genealogy/route cards use the same identifiers. Jesus Christ is first for Jesus, Christ, Messiah and the supplied name variants; other Jesus/Justus records remain distinct. Keyboard navigation and explicit record selection.
- Single selection updates labels and highlights without altering the visible inventory, coordinates, zoom or pan. Double-click/tap deliberately rebuilds and centers without changing magnification. Known siblings include shared-parent evidence, with half-sibling labels only where both recorded parent pairs establish that distinction. Family profile includes derived sibling evidence without inventing new source edges.
- Generation controls independently determine depth. Focused includes direct family/ancestors/descendants within the bounds; Extended adds immediate collateral households; Expanded follows collateral branches further within the bounds. A configurable 200/300/500 record limit (default 300) explicitly reports omitted records. Differences depend on available data and depth. No individual branch-collapse controls in this release.
- Household adjacency uses documented spouses and co-parents. Two known biological parents on the same preceding generation share a family rail; different parental sets retain separate lanes. The original per-person biological records and highlight semantics remain. Redundant sibling/extended connectors that can be derived from the displayed family structure may be suppressed in the visual scene; all recorded evidence remains in the accessible list. Some exceptional cross-generation connectors still need exterior routes. Household ordering is heuristic, not guaranteed optimal or a new birth-order determination.
- Route mode `Biological connections (through common ancestor)` uses explicit biological edges only, ascending to a closest recorded common ancestor and descending to the destination. It does not use spouse, sibling, unspecified or account-only shortcuts. Existing general, directed ancestry and separate account modes remain. Route evidence and alternative cards are collapsible when visual mode is selected. Identifiers appear on route cards. Existing gesture controller retained.
- Reconciled the provisional Shemida father-of-Likhi record with Shemida son of Gilead. Numbers 26:29–32 and 1 Chronicles 7:14–19 support the reconciliation; cross-passage identity is marked inferred and under review, while the four son designations in 1 Chronicles 7:19 are explicit. Ahian, Shechem, Likhi and Aniam all connect biologically. Two duplicate edge files and one duplicate person file retired. Former deep links redirected. The two distinct Shechem records remain separate.
- Javan's Kittim and Dodanim/Rodanim, Mizraim's seven named collective entries and Canaan's nine named collective entries are represented in a separate 18-entry qualified genealogy collection. This preserves all of those textual names in the family/tree evidence panels and a separate section on the Genealogies tab without treating collective names as confirmed individual people or inventing immediate biological edges. Javan still has two confirmed person connections; the two qualified entries are not two additional solid-red person links.
- Automated shared-name screen covers the remaining 271 shared-name/alias groups; candidate competing parentage is listed for further research. No automatic mass identity merges. Updated six-translation worklist aligns current IDs and classifications with the index, retaining prior comparison evidence. Complete manual identity/sex/translation review is not claimed.

## Expected data screening

| Metric | Development 8 | Development 9 |
|---|---:|---:|
| Person records | 2004 | 2003 |
| Recorded person connections | 1433 | 1431 |
| Biological parent connections | 941 | 945 |
| Parent-unspecified | 30 | 24 |
| Reference occurrences screened (person/relationship records) | 4717 | 4717 |
| Unconnected people | 527 | 527 |
| Shared-name or alias findings | 272 | 271 |
| Separate Scripture genealogy accounts | 6 | 6 |
| Books | 66 | 66 |
| Qualified collective entries (separate) | 0 | 18 |

All 2003 person records are under review. Current sex counts: male 1072, female 124, unknown 807. The separate collective entries are not included in the existing person/relationship screening totals. Their passages were checked in the local WEB text. The updated worklist has 498 previously reviewed initial comparison slots out of 12018, not complete verified records.

## Tests performed locally

Reconstructed the exact Development 8 data index and application scripts using supplied overlays; verified baseline index bytes before changes. The production repo was not checked out. Python schema validation for every person and relationship; deterministic index check; existing Biblical screening across 66 local WEB books; translation-worklist coverage check; JavaScript syntax checks all passed.

Chromium fixture used the actual updated HTML, CSS, JS and database in an isolated document (HTTP navigation blocked by environment policy; network/module loading and the live site were not tested). `tools/test_development_9.py` is a reproducible optional regression using Playwright, with the new controls, replacing the Development 8 historical fixture whose hardcoded data counts and selection controls are no longer current. Run `pip install playwright`, `python -m playwright install chromium`, then `python tools/test_development_9.py`. Alternatively set `CHROMIUM_EXECUTABLE` to a local Chromium executable. Tests passed in separate runs:

- Static homepage route targets and Home link verified; cross-page clicking and preferences remain live acceptance tests.
- All 2003 generated full person identifiers unique. Hezron and Simeon distinguished; Jesus Christ first; arrow/Enter selection works.
- Cain/Abel/Seth visible; Cain-to-Seth selection preserves nodes, positions, pan and zoom. Midian selection preserves all node coordinates. Double-click Midian reanchors without changing magnification.
- Adam/Eve share one biological connector group; Adam selection highlights three child connections, Cain selection highlights both parents. Esau and Jacob spouse clusters are contiguous and separate.
- Isaac at 2 ancestors / 2 descendants displays 44 Focused, 82 Extended and 86 Expanded records in the fixture. At 8/8, a 200 cap emits an omission warning and a 500 cap permits more records. A 500-node performance target is not certified.
- Seven geometry reference views passed no box overlap and no collinear stroke overlap between unrelated connector groups: Isaac Focused 2/2 (44), Abraham Extended 2/2 (64), Peleg Extended 2/2 (19), Joktan Focused 2/2 (17), Jacob Extended 2/2 (139), Noah Expanded 4/4 (45), Isaac Expanded 8/8 (270). This is not a proof of no crossings or perfect layout in all views.
- All 91 Development 7 reclassified biological edges still rendered the exact default red SVG stroke.
- Shemida's retired deep link opens the canonical person; four biological sons render red. Javan's two qualified collective names shown with evidence.
- Javan to Judah son of Jacob produces 15 biological parent-child steps via Noah, with 16 route cards and collapsible evidence. Route mouse dragging and zoom controls passed.

## Remaining work / live acceptance

Deploy through the normal GitHub workflow and confirm audit, database validation, index validation and Pages deployment. Refresh the website and test Home in both directions, including appearance persistence and cross-page Back/Forward. Check search on actual smartphones, keyboard navigation, all four reported households, stable single-tap versus double-tap, generation controls and large-tree readability. Physical smartphone touch/gesture testing is not repeated for this release; the prior gesture module is unchanged. Comprehensive Biblical/six-translation review, further identity reconciliation (including competing Becher records), sex classifications, remaining 24 unresolved parental links, broader collective-genealogy research, individually collapsible branches, and the full theme/typography/logo overhaul are still outstanding. Do not treat the successful automated screen as proof of Biblical completeness.
