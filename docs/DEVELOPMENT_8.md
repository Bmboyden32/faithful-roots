# Development 8 — Compact family groups and navigable relationship routes

Version 0.1.0 (in development). This is an eight-file overlay on Development 7. No person, relationship, Scripture, genealogy-account, theme-palette, font, logo, or browser-index records are changed.

## Changes

- Visible nodes are compacted into generation rows and groups based on recorded biological parents (or recorded parent links when no biological parent is established). Hidden focused branches no longer reserve horizontal width. A focused selection that reveals a different branch is repacked while keeping the selected card at its previous screen position as far as the scroll bounds permit; selection with an unchanged visible set does not repack. Double-click/tap still reanchors and centers without changing zoom.
- Recorded parent sets keep maternal groups separate (Abraham/Hagar, Abraham/Keturah and Abraham/Sarah, for example). Groups with different recorded parentage types are also kept separate. Terminal siblings can be arranged into compact columns without implying additional generations. No new family relationship is inferred by placement.
- Connectors use independent lanes by recorded parent, family and relationship type. Shared segments are used for the same parent-family/type only. Different families' crossing horizontal strokes are broken where practicable, to distinguish crossings from shared junctions. Biological highlighting is still driven by an explicit biological relationship incident on the selected individual. Unspecified, adoption/legal, sibling, spouse, extended-family and Scripture-account distinctions are retained.
- Fit to screen measures the visible scene, including exterior connector lanes. Fit width is added for dense/tall trees so the user can read at a larger scale and pan vertically. The independent 0–8 generation controls and existing 300-node cap remain unchanged.
- Relationship route fills the available panel width and uses the same pointer-gesture controller as the main tree. Mouse/touch drag, pinch, +/- buttons, keyboard zoom, Fit to screen, Fit width, Center selection, fullscreen and step navigation are supported. A route card selects a step; double-click/tap centers it. **Open in family tree** preserves the previous ability to move from a route to the full tree. Normal wheel scrolling remains native. Directional arrows and Scripture evidence remain intact.
- `tools/test_development_8_layout.py` is an optional local Chromium regression test; it does not add any dependencies to the production site or existing Actions workflows.

## Reproducible local checks

The exact Development 7 index was used in an isolated Chromium fixture with the updated HTML, CSS and JavaScript loaded in dependency order. The environment blocked normal Chromium HTTP navigation, so this is not a live deployment test. The fixture uses the real browser DOM, SVG paths, History API, mouse actions, and Chrome DevTools touch events. Run `pip install playwright`, then `python -m playwright install chromium`, then `python tools/test_development_8_layout.py` from the repository. Alternatively set `CHROMIUM_EXECUTABLE` to an installed Chromium executable.

At a 2560 × 1080 test viewport, comparing Development 7 vs Development 8:

| Person / mode / depth | Visible people | Scene width before → after | Fit zoom before → after |
| --- | ---: | ---: | ---: |
| Isaac / Focused / 4+4 | 9 | 9874 → 571 px | 48% → 87% |
| Abraham / Focused / 4+4 | 19 | 8590 → 1362 px | 50% → 72% |
| Abraham / Extended / 2+2 | 55 | 5380 → 4198 px | 45% → 58% |
| Peleg / Extended / 2+2 | 19 | 3347 → 1154 px | 73% → 81% |
| Peleg / Expanded / 8+8 | 109 | 11051 → 6052 px | 21% → 24% |
| Joktan / Extended / 2+2 | 18 | 3133 → 1154 px | 77% → 95% |
| Jacob / Extended / 2+2 | 86 | 4417 → 5903 px | 54% → 41% |

The last case is a trade-off: Jacob's more complex branch separation consumes additional width. It remains an optimization target; not all layouts are guaranteed compact or crossing-free. In particular, dense eight-generation views may still need Fit width, zoom and pan instead of fitting all names legibly on one screen. Birth order is not newly inferred or verified by this change; the existing order is retained within each group where feasible, but group ordering can change. The layout uses the existing inventory's generation assignments and corrects a contextual relative's row where visible explicit parents establish it; complex cross-generation links may still require exterior lanes.

Verified in the fixture:

- All 91 Development 7 reclassified links still have the exact red SVG stroke in the default light theme.
- No overlapping person boxes or shared collinear strokes between different connector groups in eight tested scenes: Isaac, Abraham (two modes), Peleg (two modes), Joktan, Jacob and Noah. This is a sampled regression, not a global graph proof.
- Peleg–Reu red path has no collinear overlap with any of Joktan's thirteen non-selected child paths. All thirteen Joktan child connections are red when Joktan is selected.
- Abraham's eight children have the expected recorded parent sets: Hagar 1, Keturah 6, Sarah 1.
- Route mouse drag moved 250 px horizontally and 160 px vertically. Six emulated touch movements continued moving the route. Pinch changed zoom from 100% to 240%. Step navigation, zoom, fit, center, fullscreen and opening the chosen person in the full tree passed.
- Previous Development 7 tests also passed: browser Back/Forward, selected node and reanchor, genealogy account route, directional arrows and continuous main-tree mobile drag. No browser script errors in these fixtures.

## Installation and outstanding checks

Copy this overlay into the existing Development 7 repository root; accept replacement of matching files. Expect eight changed/new files. Commit: `Improve family grouping and connector routing with draggable relationship routes`. Push and check the existing Actions workflows and Pages deployment. Hard-refresh the live site (Ctrl+F5). Test Isaac, Abraham, Peleg, Joktan, Jacob, Noah, and the Relationship Explorer in Edge and on a physical phone. Compare against the user's screenshots. Normal HTTP module loading, actual deployment, physical phone behavior, exhaustive visual regression across 2,004 people and full six-translation research are not certified by these local tests. No new biblical audit is part of this layout-only update.
