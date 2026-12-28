
# Faithful Roots — Technical Architecture

## 1. Architecture Overview

Application: Faithful Roots

Full title: Faithful Roots: From Dust to Glory

Initial version: 0.1.0

Faithful Roots will be a modular, client-side web
application hosted through GitHub Pages.

The architecture must support:

- Comprehensive Biblical character records
- Complex genealogical relationships
- Interactive graph visualization
- Advanced search
- Individual character profiles
- Relationship exploration
- Historical timelines
- Multiple genealogical accounts
- Nine appearance themes
- Accessibility
- Responsive layouts
- Long-term database expansion

The application must remain independently usable
without requiring a dedicated backend server,
paid hosting, paid APIs or user authentication.

## 2. Architectural Principles

The architecture will prioritize:

- Separation of responsibilities
- Biblical data integrity
- Modular development
- Maintainability
- Scalability
- Accessibility
- Performance
- Minimal unnecessary dependencies
- Transparent data provenance
- Smartphone-friendly maintenance
- Long-term extensibility

Biblical data must remain independent of the
application's presentation layer.

Adding Biblical individuals should normally require
data updates rather than application code changes.

## 3. Application Layers

Faithful Roots will consist of the following
principal architectural layers.

### Presentation Layer

Responsible for:

- Website layout
- Navigation
- Interactive graph canvas
- Search interface
- Character information panels
- Timeline interface
- Filters
- Appearance settings
- Dialogs
- Accessibility controls

### Application Layer

Responsible for:

- Application initialization
- Navigation state
- Selected individual state
- User preferences
- Coordination between application modules
- Error handling
- Data loading

### Service Layer

Responsible for:

- Search processing
- Relationship exploration
- Ancestor calculations
- Descendant calculations
- Genealogical account filtering
- Historical period filtering
- Graph preparation
- Profile generation
- Timeline processing

### Data Layer

Responsible for:

- Biblical individual records
- Relationship records
- Scripture references
- Source records
- Genealogical accounts
- Canon definitions
- Historical periods
- Chronological information
- Coverage tracking

### Development Tools Layer

Responsible for:

- External data imports
- Data normalization
- Data validation
- Automated testing
- Coverage auditing
- Build processing
- Deployment preparation

## 4. Initial Technology Stack

The initial application will use:

- HTML5
- CSS3
- JavaScript ES modules
- Structured JSON
- CSS custom properties
- Browser-native APIs
- GitHub Pages

The initial architecture should be functional
without requiring a local development environment
on the project owner's smartphone.

TypeScript and additional development tools may
be introduced as the application grows.

## 5. Proposed Production Technologies

The following technologies are recommended for
evaluation during implementation.

| Technology | Intended responsibility |
|---|---|
| TypeScript | Maintainable application logic |
| Vite | Development and production builds |
| Cytoscape.js | Interactive graph rendering |
| ELK.js | Advanced genealogical layouts |
| Fuse.js | Fuzzy searching |
| JSON Schema | Structured data validation |
| Node.js | Development and import tools |
| Web Workers | Expensive browser calculations |
| Local Storage | User preferences |
| IndexedDB | Larger local data caches |
| GitHub Actions | Automated testing and deployment |

These technologies are proposed rather than
permanently locked architectural decisions.

Final adoption must consider:

- Implementation testing
- Performance
- Accessibility
- Licensing
- Maintainability
- Mobile compatibility
- Dependency size
- GitHub Pages compatibility

Avoid introducing unnecessary frameworks or
libraries before they provide measurable benefits.

## 6. Proposed Repository Structure

The repository should progressively develop
toward the following organization.

faithful-roots/
  index.html
  README.md
  CHANGELOG.md
  package.json
  package-lock.json
  .gitignore
  .nojekyll

  assets/
    branding/
      README.md
      reference/
        approved-baseline.webp
      logos/
      icons/
      wordmarks/
      social/
    fonts/
    images/

  styles/
    themes.css
    main.css
    components.css
    responsive.css
    accessibility.css
    graph.css
    print.css

  src/
    app.js
    config.js
    theme.js
    state.js
    navigation.js
    model.js
    graph.js

    services/
      data-service.js
      search-service.js
      relationship-service.js
      genealogy-service.js
      timeline-service.js
      scripture-service.js
      storage-service.js

    components/
      navigation.js
      search.js
      graph-controls.js
      character-profile.js
      filters.js
      timeline.js
      appearance.js
      legend.js

    utils/
      identifiers.js
      references.js
      formatting.js
      accessibility.js

    workers/
      search-worker.js
      graph-worker.js

  data/
    people.json
    relationships.json
    sources.json
    accounts.json
    canon.json
    coverage.json
    entities.json
    periods.json
    events.json
    chronologies.json

  schemas/
    people.schema.json
    relationships.schema.json
    sources.schema.json
    accounts.schema.json
    coverage.schema.json

  tools/
    validate.js
    import/
    normalize/
    audit/
    build/

  tests/
    unit/
    integration/
    browser/
    fixtures/

  docs/
    PROJECT_REQUIREMENTS.md
    DEVELOPMENT_STATUS.md
    BRANDING.md
    DESIGN_SYSTEM.md
    ARCHITECTURE.md
    DATA_POLICY.md
    RESEARCH_AND_SOURCES.md

  .github/
    workflows/
      validate.yml
      deploy.yml

This is the proposed long-term structure.

Files and folders should be introduced when
they are needed.

Do not create unnecessary empty modules or
placeholder functionality solely to reproduce
the entire structure.

Existing working files must not be discarded
without an appropriate migration plan.

## 7. Application Entry Point

File: index.html

Responsibilities:

- Establish the HTML document structure.
- Define application metadata.
- Load application styles.
- Initialize the appearance theme.
- Load application JavaScript.
- Provide semantic page landmarks.
- Establish the primary application layout.
- Support responsive viewport behavior.
- Provide accessible fallback information.

The entry point must remain compatible with
GitHub Pages repository-relative hosting.

Application content and Biblical records
should not be hardcoded directly into index.html.

## 8. Application Initialization

File: src/app.js

Responsibilities:

- Initialize the application.
- Load configuration.
- Load user preferences.
- Initialize appearance settings.
- Load required Biblical data.
- Initialize application services.
- Initialize interface components.
- Establish event handling.
- Restore supported navigation state.
- Display loading and error states.

Application initialization must handle:

- Missing data files
- Invalid data
- Failed network requests
- Unavailable local storage
- Invalid saved preferences
- Unsupported browser capabilities

Failures should produce understandable
messages rather than a blank application.

## 9. Application Configuration

File: src/config.js

Maintain centralized configuration for:

- Application name
- Subtitle
- Tagline
- Version
- Supported Biblical canon
- Data file locations
- Feature configuration
- Proposed default appearance settings
- Graph rendering limits
- Search configuration
- Repository information

Do not store secrets, passwords or private
API keys in application configuration.

Configuration delivered to the browser
must be considered publicly accessible.

## 10. Application State

Maintain a consistent application state
rather than allowing unrelated components
to manage conflicting copies of information.

Application state may include:

- Currently selected individual
- Current application view
- Search query
- Search results
- Active filters
- Active genealogical account
- Expanded graph branches
- Graph position
- Graph zoom level
- Highlighted relationship path
- Selected theme
- Text-size preference
- Current historical period

Application state should be separated
from permanent Biblical database content.

The application must not modify canonical
Biblical data when users change view settings.

## 11. Graph-Based Database Model

Faithful Roots must use a graph-based data
model rather than a conventional family-tree
structure.

The graph will consist of:

- Nodes representing individuals.
- Edges representing documented relationships.
- Metadata describing individuals.
- Evidence supporting relationship claims.
- Account information distinguishing
  different genealogical records.

A person may have multiple documented
relationships of different types.

The model must support:

- Multiple spouses
- Multiple children
- Recorded ancestry
- Biological relationships
- Legal relationships
- Sibling relationships
- Alternative genealogical accounts
- Uncertain relationships
- Isolated individuals
- Disconnected family groups

Do not assume every individual has known
parents, spouses or descendants.

## 12. Permanent Individual Identifiers

Every individual must have a unique,
permanent identifier.

Names must not serve as primary identifiers.

Example identifiers:

- p-adam
- p-eve
- p-enoch-cain
- p-enoch-jared
- p-lamech-cain
- p-lamech-methuselah

Different individuals sharing the same
name must have different identifiers.

Established alternative names and spellings
must be associated with the correct identity.

Once published, identifiers should remain
stable even if display names are corrected.

If an identity merge or correction is required:

- Preserve the change history.
- Record the supporting evidence.
- Update affected relationship references.
- Preserve old identifiers as redirects
  where practical.
- Avoid breaking existing shareable links.

Identifier examples are illustrative.

The final identifier-generation policy will be
established during database implementation.

## 13. Individual Records

File: data/people.json

Individual records should support:

- id
- name
- kind
- aliases
- alternativeSpellings
- originalLanguageNames
- nameMeaning
- gender
- roles
- titles
- occupations
- tribe
- nation
- historicalPeriod
- chronology
- biography
- firstAppearance
- references
- sourceIds
- externalIdentifiers
- verification
- notes

Unknown values must be represented
explicitly rather than fabricated.

Parents, spouses, children and other
relationships should be calculated from
relationship records wherever practical.

Avoid duplicating genealogical facts
across multiple individual records.

### Illustrative Individual Record

{
  "id": "p-adam",
  "name": "Adam",
  "kind": "human",
  "aliases": [],
  "gender": "male",
  "roles": [],
  "tribe": null,
  "nation": null,
  "nameMeaning": null,
  "chronology": {
    "birth": null,
    "death": null,
    "lifespanYears": 930
  },
  "references": [
    "GEN 2:7",
    "GEN 5:3-5"
  ],
  "sourceIds": ["webp"],
  "verification": "pending-review"
}

This example illustrates the intended
data structure.

Formal field definitions and validation
rules will be established separately.

## 14. Relationship Records

File: data/relationships.json

Relationships must be stored separately
from individual records.

Relationship records should support:

- id
- source
- target
- type
- certainty
- accountId
- references
- sourceIds
- verification
- notes

### Illustrative Relationship Record

{
  "id": "r-adam-eve-spouse",
  "source": "p-adam",
  "target": "p-eve",
  "type": "spouse",
  "certainty": "explicit",
  "accountId": "genesis",
  "references": ["GEN 4:1"],
  "sourceIds": ["webp"],
  "verification": "pending-review",
  "notes": ""
}

Relationship identifiers must be unique.

Relationship references must resolve
to existing individual identifiers.

Each relationship must preserve its
supporting evidence.

## 15. Relationship Types

The proposed relationship classifications
include:

- parent
- spouse
- sibling
- ancestor
- legal-parent
- adoptive-parent
- step-parent
- other-relative

Additional relationship classifications
may be introduced when supported by
Biblical evidence.

Relationship direction must be defined
consistently.

For example:

- Parent relationships point from
  parent to child.
- Ancestor relationships point from
  recorded ancestor to descendant.
- Spouse relationships are symmetric.
- Sibling relationships are symmetric.

A recorded ancestral connection must not
automatically be treated as an immediate
biological parent-child relationship.

Legal ancestry must remain distinguishable
from biological ancestry.

The final relationship type definitions
will be formalized in the database schema.

## 16. Relationship Certainty

Relationship type and certainty must
remain separate properties.

Proposed certainty classifications:

- explicit
- inferred
- disputed
- uncertain
- traditional

Explicit:

The relationship is directly supported
by the cited Biblical text.

Inferred:

The relationship is derived from Biblical
context rather than directly stated.

Disputed:

Multiple credible interpretations or
identity associations remain unresolved.

Uncertain:

Available evidence does not establish
the relationship with sufficient confidence.

Traditional:

The relationship derives from identified
extra-Biblical tradition.

Traditional relationships must never be
presented as explicitly Biblical facts.

The relationship explorer must allow
appropriate filtering of these categories.

## 17. Verification Status

Verification status must remain independent
of relationship certainty.

Proposed verification classifications:

- imported
- pending-review
- structurally-validated
- scripture-checked
- independently-reviewed
- needs-revision

A reviewed inferred relationship does not
become an explicit relationship merely
because its evidence has been examined.

Structural validation must not be confused
with Biblical or historical verification.

Verification history should be preserved
where practical.

## 18. Scripture References

Scripture references should use a
consistent machine-readable format.

Initial examples:

- GEN 2:7
- GEN 4:1-2
- GEN 5:3-5
- MAT 1:1-17
- LUK 3:23-38

The application should eventually support:

- Canonical book identifiers
- Chapter numbers
- Individual verses
- Verse ranges
- Multiple references
- Translation identifiers
- Verse numbering differences
- Human-readable reference formatting

Reference parsing and validation should
be centralized rather than implemented
independently throughout the application.

When necessary, structured reference
objects may replace or supplement
simple reference strings.

## 19. Source Records

File: data/sources.json

Source records should include:

- Unique source identifier
- Source title
- Author or organization
- Source classification
- Website or repository
- Version
- Release date where available
- Import date
- License
- Required attribution
- Original source identifiers
- Transformation history
- Research notes

Potential source classifications include:

- Biblical translation
- Structured Biblical dataset
- Scholarly reference
- Historical resource
- Extra-Biblical tradition

Source licensing must be verified before
material is incorporated into the
distributed application.

## 20. Genealogical Accounts

File: data/accounts.json

Genealogical accounts must be stored
independently of individual identities.

Examples of proposed account identifiers:

- genesis
- chronicles
- matthew-1
- luke-3

Account records should support:

- Unique account identifier
- Account title
- Scripture references
- Recorded genealogical positions
- Relationship references
- Textual qualifications
- Account-specific notes
- Identity uncertainties
- Verification status

Matthew 1 and Luke 3 must remain
independently documented.

The application must not silently merge
conflicting genealogical claims.

Where an account references an individual
whose identity is disputed, preserve that
uncertainty rather than forcing a merge.

Account identifiers alone are not sufficient
to resolve every possible conflict.

Relationship calculations must also apply
appropriate compatibility rules.

## 21. Biblical Canon

File: data/canon.json

The initial canon will consist of the
66-book Protestant Bible.

Canon definitions should support:

- Canon identifier
- Canon display name
- Book identifiers
- Book names
- Book abbreviations
- Book order
- Testament classification
- Chapter counts
- Reference validation information

The architecture should support additional
Biblical canons without requiring changes
to the core individual identifier system.

Do not assume all future canons use
identical book orders or verse numbering.

## 22. Other Named Entities

File: data/entities.json

Nonhuman and collective named entities
must remain distinguishable from ordinary
human family members.

Potential classifications:

- Nonhuman personal entity
- Angelic being
- Symbolic figure
- Nation
- Tribe
- Collective group
- Geographical location

The classification system should preserve
ambiguity where the Biblical text does not
establish a clear interpretation.

Such entities must not be automatically
converted into human genealogical nodes.

## 23. Historical Periods

File: data/periods.json

Historical period records should support:

- Unique period identifier
- Period title
- Description
- Relative ordering
- Scripture references
- Approximate start information
- Approximate end information
- Related individuals
- Related events
- Chronological uncertainty

Historical periods must not require
unsupported exact calendar dates.

## 24. Historical Events

File: data/events.json

Event records should support:

- Unique event identifier
- Event title
- Event description
- Historical period
- Associated individuals
- Associated locations
- Scripture references
- Chronological information
- Source attribution
- Verification status

Events may be connected to the
interactive timeline and character profiles.

## 25. Chronology Models

File: data/chronologies.json

Chronological information must support
multiple interpretation models where
appropriate.

Chronology models may include:

- Recorded relative chronology
- Approximate historical chronology
- Alternative proposed chronologies

Chronological records should distinguish:

- Explicitly recorded information
- Calculated relative information
- Estimated calendar dates
- Disputed dates
- Unknown dates

Recorded lifespan information must remain
independent of unsupported absolute dates.

The application must not present one
particular chronology as universally accepted.

## 26. Coverage Tracking

File: data/coverage.json

Maintain a record of research progress
for all supported Biblical books.

Coverage records should include:

- Biblical book identifier
- Chapters reviewed
- Candidate individuals identified
- Individuals recorded
- Identity verification status
- Relationship verification status
- Unresolved identities
- Unresolved relationships
- Excluded entities
- Audit status
- Review history
- Last updated date

Avoid calculating completeness percentages
where the expected population is unknown.

The project must not claim complete
Biblical coverage until systematic
auditing has been completed.

## 27. Data Loading Service

Proposed file:

src/services/data-service.js

Responsibilities:

- Load required JSON collections.
- Validate basic data structure.
- Build individual lookup indexes.
- Build relationship lookup indexes.
- Provide consistent access to data.
- Handle loading errors.
- Cache data where appropriate.
- Support incremental data loading.
- Preserve dataset version information.

Use repository-relative file paths.

Example:

./data/people.json

Avoid assuming that the website is hosted
at the root of a domain.

Avoid fetching identical data repeatedly
when it is already available.

## 28. Relationship Engine

Proposed file:

src/services/relationship-service.js

Responsibilities:

- Find documented parents.
- Find documented children.
- Find documented spouses.
- Find documented siblings.
- Identify ancestors.
- Identify descendants.
- Find relationship paths.
- Apply relationship filters.
- Apply certainty filters.
- Apply genealogical account filters.
- Return evidence supporting results.

Use indexed adjacency lists for efficient
relationship traversal.

Avoid repeatedly scanning every relationship
record for routine queries.

Where derived relationships are calculated,
distinguish them from directly stored claims.

## 29. Relationship Path Finding

Support documented relationship paths
between two selected individuals.

A breadth-first search algorithm may
be used to find the shortest path
by number of graph edges.

Alternative path-ranking methods may
be introduced when necessary.

Path calculations must respect:

- Relationship direction where applicable
- Relationship type filters
- Genealogical account compatibility
- Certainty restrictions
- Evidence requirements

A shortest graph path is not automatically
the closest biological relationship.

The application must distinguish biological
ancestry from connections through marriage,
legal ancestry and other relationship types.

Do not silently traverse incompatible
genealogical accounts.

If no supported path is found, explain
that no documented connection exists
within the selected dataset and filters.

## 30. Genealogy Service

Proposed file:

src/services/genealogy-service.js

Responsibilities:

- Prepare ancestor views.
- Prepare descendant views.
- Prepare immediate family views.
- Prepare selected family branches.
- Prepare recorded lineage views.
- Prepare genealogy account comparisons.
- Determine visible graph sections.
- Preserve relationship evidence.
- Prevent invalid traversal cycles.

Supported genealogy views should
eventually include:

- Adam and Eve
- Descendants of Cain
- Descendants of Seth
- Descendants of Noah
- Descendants of Abraham
- Twelve tribes of Israel
- Royal lineage of David
- Matthew 1
- Luke 3

The genealogy service must remain
independent of the rendering engine.

## 31. Graph Rendering Engine

File: src/graph.js

The graph-rendering layer is responsible
for displaying prepared genealogical data.

Recommended production candidate:

Cytoscape.js

Potential advanced layout engine:

ELK.js

The initial development prototype may
use native SVG while the production
engine is evaluated.

Required graph capabilities include:

- Panning
- Zooming
- Touch interaction
- Individual selection
- Branch expansion
- Branch collapse
- Ancestor views
- Descendant views
- Highlighted relationship paths
- Graph reset
- Full-screen mode
- Theme-aware graph styling
- Responsive rendering

Additional capabilities may include:

- Hierarchical layouts
- Alternative layout directions
- Minimap navigation
- Exportable diagrams
- Printable views

Graph rendering must not determine
Biblical relationship facts.

It must display relationships supplied
by the underlying data and services.

## 32. Graph Performance

The graph must support a database
containing thousands of individuals.

Do not assume all individuals must
be visible simultaneously.

Performance strategies may include:

- Render selected family neighborhoods.
- Load expanded branches on demand.
- Limit initial visible generations.
- Cache calculated layouts.
- Use efficient graph indexes.
- Batch rendering updates.
- Avoid unnecessary animations.
- Use Web Workers for expensive layouts.
- Simplify visual detail at low zoom levels.

Rendering limits must be evaluated
through actual desktop and smartphone tests.

Do not claim large-dataset performance
before benchmarking the implementation.

## 33. Search Service

Proposed file:

src/services/search-service.js

Responsibilities:

- Search individual names.
- Search alternative names.
- Search alternative spellings.
- Search Biblical books.
- Search historical periods.
- Search tribes and nations.
- Search roles and occupations.
- Search Scripture references.
- Rank relevant results.
- Distinguish identical names.

Initial search may use lightweight
browser-native matching.

Fuse.js is a recommended candidate
for advanced fuzzy matching.

Search indexes should be constructed
when data is loaded rather than rebuilt
for every user keystroke.

Search must remain functional for
individuals without known family connections.

Fuzzy matches must not be treated
as evidence that two names represent
the same individual.

## 34. Character Profile Components

Proposed file:

src/components/character-profile.js

Responsibilities:

- Display individual metadata.
- Display known aliases.
- Display relevant Scripture references.
- Display biographies.
- Display documented relationships.
- Display recorded lifespan.
- Display historical context.
- Display verification information.
- Display uncertainty clearly.
- Provide graph navigation controls.
- Provide relationship exploration controls.

Character profiles must obtain their
information from the data and service layers.

Unknown information should display
an appropriate unknown or unavailable state.

Do not invent information to fill
empty profile sections.

## 35. Timeline Service

Proposed file:

src/services/timeline-service.js

Responsibilities:

- Process historical periods.
- Process documented events.
- Process chronology models.
- Prepare lifespan visualization.
- Identify overlapping recorded generations.
- Apply timeline filters.
- Associate individuals with periods.

Chronological calculations must preserve
the distinction between recorded durations,
calculated dates and historical estimates.

The timeline must support uncertainty
rather than forcing every person onto
an exact calendar date.

## 36. Theme Architecture

Files:

- styles/themes.css
- src/theme.js

The application must support all nine
approved appearance themes.

### Light Themes

- Ancient Scripture
- Garden of Eden
- Jerusalem
- Dead Sea Scrolls

### Dark Themes

- Kingdom of Judah
- Olive & Cedar
- Dust to Glory
- The Tabernacle

### Accessibility Theme

- High Contrast

The authoritative colour definitions
are maintained in DESIGN_SYSTEM.md.

Use centralized CSS custom properties.

Components must consume shared design tokens
rather than hardcoding individual palettes.

The theme system must support:

- Theme selection
- Theme previews
- Immediate application
- Persistent preferences
- Device appearance detection
- Reset appearance settings
- Adjustable text sizes
- High Contrast support

The proposed defaults remain:

- Light: Ancient Scripture
- Dark: Dust to Glory

These defaults require final approval.

## 37. Theme-Aware Graph Rendering

Graph styles must be derived from
the centralized design system.

The rendering layer must support:

- Theme-aware node backgrounds
- Theme-aware node text
- Theme-aware borders
- Selected node styles
- Relationship line styles
- Highlighted paths
- Focus indicators
- Graph legends

If a graph library does not consume
CSS custom properties directly, the
application should provide an adapter
that resolves active design tokens into
appropriate graph styling values.

Decorative theme colours must remain
separate from genealogical semantics.

Relationship types must remain
distinguishable through non-colour
indicators across all themes.

## 38. User Preferences

Proposed file:

src/services/storage-service.js

Use local storage for lightweight
user preferences where appropriate.

Potential preferences include:

- Selected appearance theme
- Device appearance preference
- Text size
- Bookmarks
- Favorite individuals
- Recently viewed individuals
- Preferred graph settings
- Preferred filters

Preferences must be namespaced to
avoid collisions with other applications.

Proposed storage prefix:

faithful-roots:

Preference data must be validated
when loaded.

Handle storage being unavailable,
disabled or cleared.

Do not store the complete Biblical
database in local storage.

IndexedDB may be introduced for
larger cached datasets.

## 39. Navigation and Shareable Links

Proposed file:

src/navigation.js

The application should support
shareable links to individual profiles
and genealogy views.

Example:

https://bmboyden32.github.io/faithful-roots/#person=p-adam

Potential navigation state includes:

- Current application view
- Selected individual
- Selected genealogy
- Selected historical period
- Selected relationship comparison

Hash-based navigation is recommended
for initial GitHub Pages compatibility.

This avoids requiring a server to
resolve application-specific routes.

The final URL format should remain
stable after public release where practical.

Invalid identifiers must produce
helpful messages rather than application failures.

## 40. Responsive Application Architecture

The interface must adapt to:

- Desktop computers
- Tablets
- Smartphones
- Portrait orientation
- Landscape orientation

Desktop layout may include:

- Navigation sidebar
- Large graph canvas
- Character information panel
- Collapsible filters

Mobile layout may include:

- Compact navigation
- Expandable search
- Collapsible controls
- Touch-friendly graph canvas
- Character profile drawers
- Dedicated profile views

The mobile interface must not simply
compress the desktop layout into
an unusable narrow screen.

Essential functionality must remain
available across supported screen sizes.

## 41. Accessibility Architecture

Accessibility must be considered at
every architectural layer.

Requirements include:

- Semantic HTML landmarks
- Accessible form labels
- Keyboard-accessible controls
- Visible focus indicators
- Logical focus order
- Screen reader compatibility
- Adjustable text sizes
- Reduced-motion support
- High Contrast theme
- Accessible error messages
- Non-colour relationship indicators

The visual graph must have an
accessible text-based alternative.

Users should be able to:

- Navigate individual profiles.
- Read documented relationships.
- Explore parents and children.
- Explore ancestors and descendants.
- Inspect relationship evidence.

These activities must not require
direct interaction with a visual canvas.

Do not claim accessibility compliance
until appropriate testing is completed.

## 42. Biblical Data Import Pipeline

External data imports must occur
through a controlled development process.

The proposed pipeline is:

1. Identify source material.
2. Verify source reliability.
3. Verify licensing.
4. Record source version.
5. Import candidate records.
6. Normalize data formatting.
7. Classify named entities.
8. Resolve individual identities.
9. Identify candidate relationships.
10. Verify Scripture evidence.
11. Validate resulting records.
12. Review conflicts and uncertainties.
13. Update coverage records.
14. Publish reviewed data.

External data must not bypass
the project's verification requirements.

Keep imported source identifiers
and transformation history.

Raw external source material must
not be distributed unless licensing
permits redistribution.

## 43. Database Validation

File: tools/validate.js

The validation system must eventually
detect:

- Duplicate individual identifiers
- Duplicate relationship identifiers
- Broken relationship references
- Missing source references
- Invalid account references
- Invalid record formatting
- Missing Scripture references
- Invalid relationship classifications
- Invalid certainty classifications
- Invalid genealogical cycles
- Potential duplicate individuals
- Alias collisions
- Contradictory relationships
- Chronological inconsistencies
- Incomplete records

Potential identity duplicates should
be flagged for review rather than
automatically merged.

Cycle validation must distinguish
directed ancestry cycles from normal
connections through marriage or siblings.

Conflicting account-specific claims
must be evaluated within their
appropriate contexts.

Validation results should distinguish:

- Errors that prevent publication
- Warnings requiring review
- Informational findings

## 44. Formal Data Schemas

Maintain JSON Schema definitions
for major database collections.

Schemas should establish:

- Required fields
- Optional fields
- Data types
- Permitted classifications
- Identifier formatting
- Reference formatting
- Record constraints
- Null-value handling
- Schema version information

JSON Schema validation should be
supplemented by custom cross-record
validation.

A valid JSON structure does not
guarantee Biblical accuracy.

## 45. Database Versioning

Track database versions separately
from application release versions
where appropriate.

Data updates should document:

- Added individuals
- Updated individuals
- Corrected identities
- Added relationships
- Removed or corrected relationships
- Updated Scripture references
- Source changes
- Coverage changes

Maintain schema compatibility where
practical.

If a schema changes incompatibly,
provide a documented migration process.

Do not silently overwrite previously
verified information without recording
the reason for the correction.

## 46. Automated Testing

The project should maintain several
levels of automated testing.

### Unit Tests

Test individual functions and modules.

Examples:

- Name matching
- Scripture reference parsing
- Relationship traversal
- Theme preference validation
- Chronological calculations

### Integration Tests

Test cooperation between modules.

Examples:

- Search result selection
- Character profile generation
- Graph data preparation
- Relationship path discovery
- Account-specific filtering

### Database Tests

Test:

- Record validity
- Identifier uniqueness
- Relationship integrity
- Source references
- Account references
- Coverage metadata

### Browser Tests

Test:

- Application initialization
- Navigation
- Search
- Theme switching
- Character profiles
- Graph controls
- Responsive behavior

### Accessibility Tests

Test:

- Keyboard navigation
- Focus visibility
- Accessible labels
- Colour contrast
- Text resizing
- Screen reader behavior

Automated tests should be supplemented
by manual testing on real devices.

## 47. GitHub Actions

Proposed workflow files:

- .github/workflows/validate.yml
- .github/workflows/deploy.yml

GitHub Actions may be used to:

- Validate database records.
- Validate source references.
- Run JavaScript tests.
- Run application builds.
- Check repository consistency.
- Prepare static deployment files.
- Publish GitHub Pages updates.

Initially, GitHub Pages may deploy
directly from the main branch.

If a production build system is
introduced, deployment may transition
to a GitHub Actions workflow.

Automated workflows must be configured
to avoid unnecessary resource consumption
and unwanted deployment failures.

Check applicable GitHub usage limits
before introducing resource-intensive
automated processes.

## 48. GitHub Pages Deployment

Repository:

faithful-roots

Planned website:

https://bmboyden32.github.io/faithful-roots/

The application must remain compatible
with static GitHub Pages hosting.

Initial deployment approach:

- Branch: main
- Publishing source: Repository root

Future build-based deployment may
publish generated static application
files through GitHub Actions.

The application must use compatible
repository-relative resource paths.

Example:

./styles/main.css

Avoid incorrect domain-root paths
such as:

/styles/main.css

A production build system must be
configured with the appropriate
repository base path.

The live website must be verified
after deployment.

## 49. Security and Privacy

The application should not require
user authentication for its core features.

Do not store or expose:

- Private API keys
- Passwords
- GitHub access tokens
- Personal account credentials
- Private user information

All files published through the public
repository and GitHub Pages should
be treated as publicly accessible.

Render imported text safely.

Do not insert untrusted external content
as executable HTML.

Validate imported data before use.

Avoid unnecessary third-party tracking,
advertising scripts and external services.

User preferences should remain local
unless the project owner explicitly
approves a future synchronization feature.

## 50. Dependency Management

External dependencies must be introduced
only when they serve a clear purpose.

For each dependency:

- Review licensing.
- Review maintainability.
- Review browser compatibility.
- Review security considerations.
- Review performance impact.
- Document its purpose.
- Record its version.

Use pinned dependency versions
and reproducible installation processes
when a package manager is introduced.

Do not rely on unversioned external
scripts for essential functionality.

Prefer locally bundled dependencies
for production reliability where practical.

## 51. Offline Functionality

Offline functionality is a potential
future enhancement.

The architecture should allow:

- Local caching of application files
- Local caching of Biblical data
- Progressive Web App installation
- Offline character exploration
- Offline genealogy exploration

Potential technologies:

- Service Workers
- Cache Storage
- IndexedDB
- Web application manifest

Offline support must account for:

- Application updates
- Dataset updates
- Cache versioning
- Storage limits
- Failed downloads
- Stale data

Offline behavior must not be described
as implemented until it has been tested.

## 52. Export and Printing

Potential future functionality includes:

- Printable genealogy views
- SVG diagram export
- PNG diagram export
- Structured JSON export
- Selected genealogy record export

Exported diagrams should preserve:

- Individual identities
- Relationship types
- Relationship certainty
- Genealogical account information
- Appropriate source references
- Relevant licensing attribution

Evaluate GEDCOM compatibility only
where Biblical relationship semantics
can be represented accurately.

Do not lose evidence or uncertainty
when converting data into other formats.

## 53. Future Application Integration

Faithful Roots must remain independently
usable from Faithful Habits and existing
Bible Reader applications.

Potential future integration may include:

- Shared appearance preferences
- Scripture reference links
- Character exploration links
- Compatible navigation formats
- Shared branding assets

Integration must not introduce a
mandatory dependency on another
Faithful application.

Core functionality must remain available
when companion applications are absent.

## 54. Smartphone-Friendly Development

The project owner primarily develops
through a smartphone.

The development workflow must support:

- GitHub browser-based file editing
- Complete replacement files
- Clearly identified file locations
- Small, manageable updates
- Browser-based deployment configuration
- Automated validation through GitHub
- Clear troubleshooting instructions
- Recoverable Git commit history

Avoid requiring routine command-line
access on the smartphone.

Local development tools may be used
when computer access is available.

Bulk file uploads and project archives
may be used when practical.

Do not introduce a development workflow
that unnecessarily prevents smartphone
maintenance.

## 55. Error Handling

The application must handle unexpected
conditions gracefully.

Potential errors include:

- Failed data loading
- Invalid individual identifiers
- Broken relationship references
- Missing metadata
- Unavailable browser storage
- Invalid saved preferences
- Unsupported browser capabilities
- Graph layout failures
- Search failures

Provide understandable user-facing
messages where appropriate.

Do not expose sensitive technical
information in error messages.

Development diagnostics may provide
additional technical details for
troubleshooting.

Unknown Biblical information must not
be treated as an application error.

## 56. Performance Evaluation

Performance should be measured using
representative datasets and devices.

Evaluation should include:

- Initial page loading
- Biblical data loading
- Search responsiveness
- Graph rendering
- Graph navigation
- Relationship path calculations
- Theme switching
- Mobile memory usage
- Large genealogy layouts

Test progressively larger datasets
before declaring the application
production-ready.

Use measured results to determine
whether additional optimization
or architectural changes are required.

## 57. Initial Implementation Strategy

The initial application should be
developed incrementally.

### Stage 1

Establish:

- Repository
- Project documentation
- Branding specifications
- Design system
- Architecture
- Biblical data policy

### Stage 2

Implement:

- Basic website structure
- Responsive interface
- Nine appearance themes
- Navigation
- Appearance settings
- Initial GitHub Pages deployment

### Stage 3

Implement:

- Biblical data collections
- Formal data definitions
- Data loading
- Validation tools
- Initial verified records

### Stage 4

Implement:

- Interactive genealogy graph
- Character profiles
- Search
- Ancestor and descendant views
- Relationship exploration

### Stage 5

Expand:

- Foundational Biblical genealogies
- Historical periods
- Timeline functionality
- Comprehensive database coverage
- Accessibility and performance testing

The initial implementation must remain
functional as additional modules are
introduced.

## 58. Architecture Decision Status

### Established Direction

- [x] Static GitHub Pages hosting
- [x] Independent application
- [x] Client-side architecture
- [x] Separate Biblical data collections
- [x] Graph-based relationship model
- [x] Permanent individual identifiers
- [x] Separate genealogical accounts
- [x] Centralized theme management
- [x] Smartphone-friendly maintenance
- [x] Automated validation requirement
- [x] Systematic coverage auditing
- [x] Accessibility requirements

### Proposed Technical Decisions

- [ ] Final production graph engine
- [ ] Final graph layout engine
- [ ] TypeScript adoption
- [ ] Vite build integration
- [ ] Fuse.js search integration
- [ ] Final JSON Schema implementation
- [ ] Final identifier-generation policy
- [ ] Final relationship classification schema
- [ ] Final chronology model schema
- [ ] Web Worker integration
- [ ] IndexedDB caching
- [ ] Automated deployment workflow
- [ ] Progressive Web App implementation

### Implementation Pending

- [ ] Initial application interface
- [ ] Theme management module
- [ ] Data loading service
- [ ] Relationship engine
- [ ] Search service
- [ ] Character profiles
- [ ] Graph rendering
- [ ] Database validation
- [ ] Data import tools
- [ ] Timeline service
- [ ] Live deployment
- [ ] Browser testing
- [ ] Accessibility testing
- [ ] Performance testing

Earlier prototype archives are development
drafts and have not been incorporated
into the official GitHub repository.

## 59. Architecture Maintenance

When architectural changes are introduced:

1. Evaluate the reason for the change.
2. Consider existing functionality.
3. Consider Biblical data integrity.
4. Consider smartphone maintainability.
5. Consider accessibility.
6. Document the decision.
7. Implement the change incrementally.
8. Test the affected functionality.
9. Update relevant documentation.
10. Update DEVELOPMENT_STATUS.md.

Significant architectural changes should
include an appropriate migration plan.

Do not replace established functionality
without justification.

## 60. Related Documentation

- PROJECT_REQUIREMENTS.md
- DEVELOPMENT_STATUS.md
- BRANDING.md
- DESIGN_SYSTEM.md
- DATA_POLICY.md
- RESEARCH_AND_SOURCES.md

## 61. Guiding Principles

- Biblical data before presentation.
- Evidence before interpretation.
- Permanent identities before name matching.
- Maintainability before unnecessary complexity.
- Accessibility throughout development.
- Performance through measured optimization.
- Separate research from presentation.
- Preserve previously established functionality.
- Keep development transparent.
- Keep Faithful Roots freely accessible.
- Refine rather than reinvent.

---

Faithful Roots: From Dust to Glory

Every name. Every generation. One story.
