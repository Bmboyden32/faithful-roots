
# Faithful Roots — Project Requirements

## 1. Project Identity

- Application: Faithful Roots
- Full title: Faithful Roots: From Dust to Glory
- Tagline: Every name. Every generation. One story.
- Repository: faithful-roots
- Initial version: 0.1.0
- Companion application: Faithful Habits
- Hosting platform: GitHub Pages

Faithful Roots is an independent application within the
Faithful application family.

## 2. Project Mission

Develop a comprehensive, interactive, searchable and
accessible Biblical research application documenting
every identifiable named individual throughout Scripture.

Particular emphasis will be placed on tracing generations
and genealogical relationships from Adam and Eve to
Jesus Christ.

The application must not be limited to major Biblical
characters or the direct ancestry of Jesus.

Faithful Roots combines:

- Interactive Biblical family tree
- Biblical character encyclopedia
- Genealogical database
- Historical timeline
- Scripture research tool
- Biblical relationship explorer

## 3. Biblical Scope

The initial database will cover the standard 66-book
Protestant Bible.

The architecture must allow additional Biblical canons
to be supported in the future.

The database should eventually include:

- Adam and Eve
- Pre-Flood generations
- Noah and his descendants
- Post-Flood generations
- Patriarchs and matriarchs
- Descendants of Abraham
- Twelve tribes of Israel
- Judges
- Kings of Israel and Judah
- Prophets
- Priests and Levites
- Foreign rulers
- Biblical women
- Lesser-known individuals
- Individuals mentioned only in genealogical records
- Jesus Christ
- Individuals in the recorded genealogies of Jesus
- Apostles and disciples
- Early Church individuals
- All other identifiable named Biblical individuals

Individuals without documented family relationships
must remain eligible for inclusion.

Nonhuman named entities, symbolic figures, nations,
collective groups and geographical locations must be
classified separately from ordinary human individuals.

## 4. Interactive Family Tree

The family tree must support:

- Horizontal and vertical navigation
- Click-and-drag panning
- Zooming in and out
- Mobile pinch-to-zoom
- Expandable and collapsible branches
- Ancestor and descendant visibility controls
- Centering on a selected person
- Automatic navigation to searched individuals
- Highlighted family lineages
- Multiple genealogical views
- Marriage relationships
- Parent-child relationships
- Sibling relationships
- Other documented family connections
- Reset view controls
- Full-screen mode where supported
- Minimap navigation where practical

The graph must support complex family structures,
multiple spouses and differing genealogical accounts.

The architecture must use a graph-based relationship
model rather than assuming all relationships form a
conventional family tree.

The application should remain responsive as the database
expands to thousands of individuals.

Render manageable graph sections where appropriate
rather than displaying every individual simultaneously.

## 5. Individual Character Profiles

Each individual must have a permanent unique identifier.

Character profiles should support the following
information when available:

- Full name
- Alternative names
- Alternative spellings
- Meaning of name
- Original-language name forms where available
- Gender
- Father
- Mother
- Spouse or spouses
- Children
- Siblings
- Other documented relatives
- Tribe
- Nation
- Occupation
- Titles
- Historical period
- Birth information
- Death information
- Recorded lifespan
- Biblical biography
- First Biblical appearance
- Relevant Scripture references
- Genealogical connections
- Ancestral information
- Descendant information
- Relationships to significant Biblical individuals
- Data sources
- Verification status

Unknown information must be identified as unknown.

Missing information must never be fabricated.

## 6. Search and Discovery

The search system must eventually support:

- Instant search results
- Partial name matching
- Case-insensitive matching
- Alternative spellings
- Alternative names and aliases
- Reasonable spelling-error tolerance
- Biblical book searches
- Tribe searches
- Nation searches
- Title and occupation searches
- Historical period searches
- Scripture reference searches

Selecting a search result should allow users to open
the person's profile or navigate to the individual
within the family tree.

Different individuals sharing identical names must
remain separate records with distinguishing details.

Established aliases must be associated with the same
individual rather than creating duplicate profiles.

Uncertain identity associations must remain documented
as uncertain.

## 7. Genealogy and Relationship Explorer

The application must support:

- Individual ancestor exploration
- Individual descendant exploration
- Adam-to-Jesus lineage exploration
- Descendants of Noah
- Descendants of Abraham
- Twelve tribes of Israel
- Royal lineage of King David
- Matthew 1 genealogy
- Luke 3 genealogy
- Comparison of recorded genealogical accounts
- Selection of two individuals
- Documented relationship discovery
- Shortest documented relationship paths
- Highlighted relationship paths
- Relationship explanations

Distinguish between:

- Biological relationships
- Marital relationships
- Legal relationships
- Recorded ancestral relationships
- Sibling relationships
- Other supported relationship classifications

If no documented connection is available, the
application must communicate this clearly.

An absent database connection does not establish
that two individuals were historically unrelated.

## 8. Matthew and Luke Genealogies

The genealogies recorded in Matthew 1 and Luke 3
must remain independently documented.

The application must:

- Preserve the recorded order of each genealogy.
- Preserve differences between the accounts.
- Provide separate account-specific views.
- Support direct comparison.
- Include Scripture references.
- Document uncertain identity associations.
- Recognize potentially omitted generations.
- Avoid unsupported biological interpretations.
- Avoid forcing the accounts into a single genealogy.

Relationship-path calculations must not silently
combine conflicting genealogical accounts.

The application must not present disputed theological
or historical interpretations as established facts.

## 9. Biblical Timeline

The application should provide an interactive timeline
covering Biblical historical periods, including:

- Creation and early humanity
- Pre-Flood period
- Noah and the Flood
- Post-Flood generations
- Patriarchal period
- Egyptian captivity
- Exodus
- Wilderness period
- Conquest of Canaan
- Period of the Judges
- United Kingdom of Israel
- Divided Kingdom
- Exile
- Post-exilic period
- Life and ministry of Jesus
- Early Church

Where supported, display:

- Recorded lifespans
- Approximate historical dates
- Overlapping generations
- Significant Biblical events
- Historical period boundaries

Distinguish established, estimated, disputed and
unknown chronological information.

Support alternative chronology models where practical.

Do not present one Biblical chronology as universally
accepted.

## 10. Filters and Display Options

Users should eventually be able to filter by:

- Old Testament or New Testament
- Biblical book
- Historical period
- Tribe of Israel
- Nation
- Gender
- Kings
- Prophets
- Priests
- Levites
- Judges
- Apostles
- Other titles and occupations
- Recorded ancestry of Jesus
- Ancestors
- Descendants
- Relationship type
- Relationship certainty
- Genealogical account

Include a clear visual legend explaining:

- Node styles
- Relationship connections
- Line patterns
- Symbols
- Selection indicators
- Relationship certainty
- Highlighted ancestral paths

Important information must not rely exclusively on
colour.

## 11. Biblical Accuracy and Integrity

Biblical accuracy takes priority over database size
and development speed.

The application must:

- Never invent Biblical individuals.
- Never invent family relationships.
- Cite Scripture supporting genealogical claims.
- Distinguish explicit and inferred relationships.
- Identify disputed and uncertain information.
- Distinguish Scripture from extra-Biblical tradition.
- Preserve differences between genealogical accounts.
- Distinguish individuals with identical names.
- Recognize established alternative names.
- Avoid accidental identity merging.
- Recognize omitted genealogical generations.
- Distinguish biological, legal and other relationships.
- Avoid unsupported historical assumptions.
- Avoid unsupported theological assumptions.
- Document source provenance.
- Maintain verification status.
- Clearly identify incomplete records.

The database must not be declared complete until
coverage has been systematically audited.

Automated structural validation does not replace
Biblical research and editorial verification.

## 12. External Biblical Resources

Research suitable existing resources before attempting
to manually construct the entire Biblical database.

Candidate resources include:

- STEP Bible Data
- Theographic Bible Metadata
- Structured Biblical genealogy datasets
- Machine-readable Bible translations
- Appropriately licensed scholarly resources

Before importing external material:

- Verify the source.
- Review its reliability.
- Review its licensing.
- Preserve required attribution.
- Record source versions.
- Preserve original source identifiers.
- Document data transformations.
- Independently verify genealogical claims.

Use public-domain or appropriately licensed Scripture
text where required.

External data must be treated as research material,
not automatically accepted as accurate.

## 13. Database Architecture

Store Biblical data separately from application code
and interface styling.

The database should support:

- Permanent unique individual identifiers
- Individual names and aliases
- Character metadata
- Relationship types
- Relationship certainty
- Multiple genealogical accounts
- Scripture references
- Historical periods
- Tribes and nations
- Biographical information
- Chronological information
- Source attribution
- Data provenance
- Verification status
- Biblical canon definitions
- Coverage auditing

Maintain separate structured collections for:

- People
- Relationships
- Sources
- Genealogical accounts
- Biblical canon and books
- Coverage records
- Historical periods
- Events
- Chronology models
- Other classified entities

The preferred initial storage format is structured,
version-controlled JSON.

The architecture must remain extensible as the
database grows.

## 14. Automated Data Validation

Develop automated tools to detect:

- Duplicate individual identifiers
- Duplicate relationship identifiers
- Broken relationship references
- Missing source references
- Missing Scripture citations
- Invalid data formatting
- Invalid relationship classifications
- Invalid genealogical cycles
- Potential duplicate individuals
- Contradictory relationships
- Alias collisions
- Invalid genealogical account references
- Incomplete records
- Chronological inconsistencies

Potential duplicates and disputed relationships
must be flagged for review rather than automatically
merged or removed.

Validation must account for separate genealogical
accounts and documented uncertainty.

## 15. Database Coverage and Auditing

Maintain a systematic record of coverage for all
66 books in the initial Biblical canon.

Track:

- Books reviewed
- Chapters reviewed
- Candidate individuals identified
- Individuals recorded
- Identity verification status
- Relationship verification status
- Missing or unresolved records
- Excluded nonhuman or collective entities
- Completed Biblical book audits

Distinguish between:

- Imported records
- Structurally validated records
- Scripture-verified records
- Independently reviewed records
- Fully audited Biblical coverage

Do not calculate misleading completeness percentages
when the expected number of individuals is unknown.

## 16. Website Design

Faithful Roots should feel like a modern Biblical
encyclopedia combined with a traditional historical
archive.

The interface should be:

- Elegant
- Clean
- Modern
- Intuitive
- Reverent
- Historically inspired
- Visually immersive
- Responsive
- Accessible
- Smartphone-friendly
- Professional

Core interface components should include:

- Responsive navigation
- Search bar
- Interactive family tree canvas
- Collapsible navigation panels
- Character information panels
- Zoom and navigation controls
- Appearance settings
- Relationship legend
- Timeline interface
- Accessible typography
- Consistent visual styling

Use subtle heritage-inspired design elements without
sacrificing readability or usability.

## 17. Approved Branding

The established project branding includes:

- Faithful Roots application name
- From Dust to Glory subtitle
- Every name. Every generation. One story. tagline
- Heritage craftsmanship artistic direction
- Approved engraved oak-tree baseline logo

The baseline logo incorporates:

- Mature oak tree
- Broad natural canopy
- Negative-space Christian cross
- Deep interconnected roots
- Distant mountain landscape
- Rounded arch with flat base
- Traditional woodcut engraving aesthetics

Preserve the established logo composition.

Do not redesign the approved logo without explicit
authorization from the project owner.

Future production branding assets may include:

- Primary detailed logo
- Simplified app icon
- Browser favicon
- Scalable SVG logo
- Transparent PNG versions
- Light and dark variants
- Monochrome version
- Horizontal wordmark
- Vertical wordmark
- Progressive Web App icons
- Social and promotional artwork

All derivatives must retain the recognizable visual
identity of the approved baseline.

Maintain branding assets separately from application
code and Biblical database content.

Detailed branding requirements will be documented
in BRANDING.md.

## 18. Appearance Themes

The approved theme collection consists of nine themes.

Light themes:

- Ancient Scripture
- Garden of Eden
- Jerusalem
- Dead Sea Scrolls

Dark themes:

- Kingdom of Judah
- Olive & Cedar
- Dust to Glory
- The Tabernacle

Accessibility theme:

- High Contrast

These themes supersede all earlier colour collections.

Proposed defaults:

- Light: Ancient Scripture
- Dark: Dust to Glory

The proposed defaults remain subject to final approval.

Use the exact approved baseline colour values.

Detailed colour definitions will be maintained in
DESIGN_SYSTEM.md.

## 19. Theme Management

Use centralized CSS custom properties or an equivalent
design-token architecture.

Theme-dependent components must not independently
hardcode decorative interface colours.

Support:

- Selection of all nine themes
- Theme previews
- Immediate theme application
- Persistent appearance preferences
- Reset appearance settings
- Optional device appearance preference
- Consistent theme application
- Early theme initialization
- Future theme expansion

Theme changes must not require an account, server
connection or page reload.

All themes must support consistent semantic meanings
for Biblical relationships.

Document any accessibility-related functional colour
adjustments without silently modifying approved
baseline colour definitions.

## 20. Typography

Retain the shared Faithful application design philosophy.

Use elegant serif typography for:

- Branding
- Main headings
- Section headings
- Biblical character names
- Historical period headings
- Genealogical titles
- Selected inspirational and editorial content

Use readable sans-serif typography for:

- Body text
- Navigation
- Buttons
- Search fields
- Filters
- Graph node labels
- Tooltips
- Metadata
- Settings
- Functional controls

Proposed fonts:

- Serif: Georgia
- Sans-serif: Roboto
- Appropriate system-font fallbacks

These font selections remain provisional.

Use responsive web typography and comfortable
reading sizes.

## 21. Accessibility

Accessibility must be considered throughout
development.

Requirements include:

- Adjustable text sizes
- Keyboard navigation
- Screen reader compatibility
- Clearly visible focus indicators
- Accessible colour contrast
- Touch-friendly controls
- Responsive layouts
- Non-colour relationship indicators
- Reduced-motion support where practical
- Accessible alternatives to graph-only information

The High Contrast theme must use pure black and white.

It must include:

- Pure white backgrounds
- Pure black text
- Pure black icons and borders
- Black buttons with white text
- Clearly outlined panels
- Highly visible focus indicators
- No decorative colours or gradients
- No unnecessary textures

Pure black and white provide a theoretical text
contrast ratio of 21:1.

Actual component readability and accessibility
must still be tested.

All themes must support accessible navigation and
distinguishable genealogical connections.

## 22. Scripture Appearance

Retain compatibility with the approved Faithful
Scripture colour system.

Highlight definitions at 28 percent opacity:

- Yellow: #FFD54F
- Green: #81C784
- Blue: #64B5F6
- Pink: #F06292

Words of Jesus:

- Dark themes: #FF9990
- Light themes: #A32121

Apply these colours to relevant Scripture features
where readability permits.

The High Contrast theme must preserve its strictly
black-and-white appearance. Scripture distinctions
must use accessible non-colour alternatives there.

These definitions do not require implementation of
a complete Bible Reader or highlighting system.

## 23. Technical Requirements

The application must:

- Be hosted through GitHub Pages.
- Operate independently of existing Faithful apps.
- Require no paid hosting.
- Require no paid API subscriptions.
- Require no user accounts.
- Support desktop browsers.
- Support tablet browsers.
- Support smartphone browsers.
- Use a modular and maintainable codebase.
- Separate Biblical data from the interface.
- Support large genealogical datasets.
- Minimize unnecessary dependencies.
- Avoid exposing secrets or API keys.
- Support repository-relative resource paths.
- Remain suitable for long-term expansion.

Proposed technologies include:

- HTML
- CSS
- JavaScript
- TypeScript
- JSON
- JSON Schema
- Cytoscape.js
- ELK.js
- Fuse.js
- Vite
- Node.js development tools
- Web Workers where appropriate
- Local Storage
- IndexedDB where appropriate
- GitHub Actions
- GitHub Pages

Final production technology decisions must consider
performance, accessibility, maintainability,
licensing and implementation testing.

## 24. Additional Features

Consider the following features after establishing
the core application:

- Bookmarks and favorite individuals
- Recently viewed characters
- Persistent user preferences
- Shareable profile links
- Printable family trees
- Exportable genealogy diagrams
- Offline functionality
- Progressive Web App support
- Biblical statistics
- Individual relationship comparisons
- Scripture popups
- Educational exploration modes
- Biblical geographical exploration
- Translation and spelling comparison
- Data correction and feedback tools
- Future integration with existing Bible applications

These are potential enhancements and must not
unnecessarily delay core functionality.

## 25. Development Workflow

The project owner primarily develops through a
smartphone, with occasional computer access.

Development assistance must:

- Provide step-by-step instructions.
- Identify exact filenames.
- Identify exact folder locations.
- Specify whether files are created or replaced.
- Prefer complete, ready-to-use files.
- Avoid disconnected code fragments.
- Preserve existing working functionality.
- Include installation instructions when required.
- Include deployment instructions when required.
- Clearly identify untested functionality.
- Avoid unnecessary software installations.
- Maintain compatibility with smartphone development.
- Provide downloadable project archives when practical.

Maintain an up-to-date README and development status
document throughout the project.

Proceed through manageable milestones and verify
completed work before advancing.

## 26. Development Phases

### Phase 1 — Project Foundation

- Establish project requirements.
- Establish branding and design specifications.
- Establish technical architecture.
- Research Biblical data resources.
- Initialize GitHub repository.
- Establish project documentation.

### Phase 2 — Initial Application

- Build initial website interface.
- Establish responsive layouts.
- Implement navigation.
- Implement nine appearance themes.
- Implement appearance settings.
- Configure initial GitHub Pages deployment.

### Phase 3 — Database Architecture

- Establish data collections.
- Establish formal schemas.
- Establish relationship classifications.
- Establish evidence and provenance models.
- Implement automated validation.

### Phase 4 — Biblical Data Import

- Evaluate source licensing.
- Develop repeatable import tools.
- Establish identity resolution.
- Establish Scripture verification workflows.
- Implement coverage tracking.

### Phase 5 — Interactive Genealogy Engine

- Implement graph rendering.
- Implement graph navigation.
- Implement expandable branches.
- Implement ancestor and descendant views.
- Implement relationship visualization.
- Establish mobile graph usability.

### Phase 6 — Foundational Genealogies

- Establish early humanity genealogies.
- Expand Noah's descendants.
- Expand patriarchal families.
- Establish Israelite tribal genealogies.
- Establish royal genealogies.
- Document Matthew and Luke genealogies.

### Phase 7 — Biblical Encyclopedia

- Implement character profiles.
- Implement advanced search.
- Implement relationship exploration.
- Implement Scripture evidence access.
- Implement shareable profiles.

### Phase 8 — Comprehensive Database Expansion

- Expand Old Testament coverage.
- Expand New Testament coverage.
- Verify individual identities.
- Verify documented relationships.
- Conduct systematic book-by-book audits.

### Phase 9 — Timeline and Advanced Features

- Establish historical period definitions.
- Establish chronology models.
- Implement interactive timelines.
- Implement advanced filters.
- Consider educational exploration tools.

### Phase 10 — Optimization and Release Preparation

- Optimize performance.
- Test smartphone usability.
- Test accessibility.
- Test browser compatibility.
- Evaluate offline functionality.
- Conduct final release verification.

The application should remain functional throughout
incremental development.

## 27. Brainstorming and Implementation Boundaries

Creative exploration takes place in a separate
brainstorming conversation.

The development workspace focuses on:

- Approved requirement implementation
- Programming
- Database development
- GitHub management
- Testing
- Troubleshooting
- Deployment
- Documentation

Brainstorming concepts must not automatically become
development requirements.

Only explicitly approved decisions transferred into
the development workspace become authoritative.

New requirements must supplement existing requirements
unless the project owner explicitly replaces them.

Do not discard previous functionality or approved
decisions without authorization.

## 28. Version Control and Release Management

The initial application version is 0.1.0.

Pre-release brainstorming drafts do not constitute
official application releases.

Approved preliminary changes will be consolidated
into the initial version.

After the initial release, version changes will
reflect actual application updates.

Maintain:

- Git commit history
- Development status documentation
- Release notes
- Data provenance
- Testing records
- Important architectural decisions

## 29. Completion and Quality Standards

Before declaring any feature complete:

- Verify its intended functionality.
- Check for regressions.
- Consider mobile usability.
- Consider accessibility.
- Document known limitations.
- Update relevant project documentation.

Before declaring the Biblical database complete:

- Audit the entire supported canon.
- Resolve or document identity uncertainties.
- Verify genealogical evidence.
- Document unresolved research questions.
- Review coverage records.
- Confirm source attribution and licensing.

The project must never claim a level of completeness
or accuracy that has not been established.

## 30. Guiding Principles

- Biblical accuracy before database size.
- Scripture evidence before assumptions.
- Identity integrity before automated merging.
- Accessibility throughout development.
- Maintainability before unnecessary complexity.
- Preserve working functionality.
- Keep development transparent.
- Keep the application freely accessible.
- Refine rather than reinvent.

---

Faithful Roots: From Dust to Glory

Every name. Every generation. One story.
