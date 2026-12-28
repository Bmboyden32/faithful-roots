
# Faithful Roots — Research and Sources

## 1. Purpose

This document establishes the external research
resources, source evaluation standards, licensing
requirements and proposed data acquisition strategy
for Faithful Roots.

Application: Faithful Roots

Full title: Faithful Roots: From Dust to Glory

Initial version: 0.1.0

Initial Biblical canon: 66-book Protestant Bible

Research review date: 2026-12-28

The purpose of this research is to establish a
reliable foundation for documenting every identifiable
named Biblical individual and their supported
genealogical relationships.

## 2. Research Strategy

Faithful Roots should not attempt to manually
recreate thousands of Biblical records without
first evaluating suitable existing resources.

Existing structured Biblical datasets may assist
with:

- Identifying named Biblical individuals.
- Locating Scripture references.
- Distinguishing individuals with identical names.
- Identifying alternative names.
- Identifying alternative spellings.
- Locating candidate family relationships.
- Researching historical context.
- Measuring database coverage.
- Identifying missing records.

External resources are research aids.

Their inclusion does not automatically establish
the accuracy of their individual claims.

The Biblical data policy remains authoritative
for identity, relationship and verification standards.

## 3. Source Approval Status

A resource may be classified as:

- Research candidate
- Preliminary review completed
- Licensing reviewed
- Approved for controlled import
- Imported
- Scripture-reviewed
- Approved for publication
- Rejected or restricted

A preliminary source review does not constitute
approval to redistribute every file or record
contained within that resource.

No external dataset has yet been approved
for bulk import into the official repository.

## 4. Primary Biblical Evidence

The Biblical text is the primary evidence
for determining what Scripture records.

Biblical references should support:

- Individual identities
- Personal names
- Name changes
- Family relationships
- Genealogical sequences
- Recorded lifespans
- Biographical information
- Recorded historical events

The project must distinguish the Biblical text
from subsequent interpretation, historical
research and extra-Biblical tradition.

## 5. World English Bible

### Source Information

Name:

World English Bible

Recommended initial edition:

World English Bible Updated,
Protestant edition.

Publisher and distribution source:

eBible.org

Official website:

https://worldenglish.bible/

Edition information:

https://www.ebible.org/details.php?id=engwebp

Online Scripture:

https://www.ebible.org/engwebp/

Edition identifier:

engwebp

Proposed internal source identifier:

webp

### Published Licensing

The World English Bible text is dedicated
to the public domain.

The publisher permits copying, distribution
and reuse of the translation.

Modified Scripture text must not be presented
as an unchanged copy of the World English Bible.

Review the publisher's conditions concerning
the translation name and logo.

Separate materials such as audio recordings
and third-party resources must undergo
their own licensing review.

### Intended Use

The proposed uses include:

- Scripture reference verification.
- Scripture quotations.
- Relationship evidence.
- Character biography research.
- Genealogical research.
- Biblical text coverage auditing.
- Future Scripture popups.
- Future offline Scripture access.

### Available Formats

The publisher provides downloadable Scripture
resources in multiple formats.

Evaluate suitable machine-readable formats
for verse-level parsing and local storage.

Potential formats include:

- USFM
- USX
- Structured XML
- Plain text
- HTML

Select a specific source edition and snapshot
before beginning the import process.

### Advantages

- Public-domain Biblical text.
- Modern English translation.
- Protestant edition available.
- Suitable for static website distribution.
- No paid API required.
- Potential for offline usage.

### Limitations

English translations alone may not resolve
every original-language identity question.

Alternative translations and original-language
resources may be necessary for particular
research questions.

Verse numbering and translation differences
must be considered during data normalization.

### Current Status

Preliminary source and licensing review completed.

Exact source snapshot and import implementation
remain pending.

The World English Bible is the recommended
initial translation, subject to final project
approval and edition verification.

## 6. STEP Bible Data

### Source Information

Project:

STEP Bible Data

Website:

https://www.stepbible.org/

Official repository:

https://github.com/STEPBible/STEPBible-Data

Documentation:

https://stepbible.github.io/STEPBible-Data/

The project includes datasets originating
from scholarly Biblical research associated
with Tyndale House, Cambridge.

### Published Licensing

Creative Commons Attribution 4.0 International.

Abbreviation:

CC BY 4.0

License information:

https://creativecommons.org/licenses/by/4.0/

The project requests attribution to STEP Bible
and identification of its official repository.

Review the licensing information contained
within each selected dataset.

Preserve required attribution and document
significant modifications.

### Relevant Dataset

TIPNR

Translators Individualised Proper Names
with all References.

The dataset associates Biblical proper names
with disambiguated entities, original-language
forms and relevant Scripture occurrences.

Its records include different categories
of named entities rather than exclusively
human individuals.

### Intended Use

STEP Bible TIPNR is the recommended primary
candidate for establishing the named-person
inventory of Faithful Roots.

Potential uses include:

- Biblical person identification.
- Proper-name occurrence tracking.
- Individual identity disambiguation.
- Alternative name identification.
- Original-language name forms.
- Scripture reference discovery.
- Candidate relationship discovery.
- Coverage comparison.

### Advantages

- Structured proper-name information.
- Original-language information.
- Individual entity distinctions.
- Extensive Scripture references.
- Downloadable tab-separated data.
- Attribution-based open licensing.

### Limitations

The dataset must not be imported without
reviewing its record structure and
classification methodology.

Potential issues include:

- Nonhuman named entities.
- Geographical names.
- Collective entities.
- Names with multiple possible identities.
- Translation-dependent spelling differences.
- Differences in Biblical canon coverage.
- Different verse numbering conventions.
- Interpretive identity associations.
- Relationships requiring independent review.

### Proposed Import Strategy

1. Select a specific upstream Git commit.
2. Preserve the original source file.
3. Record its licensing and attribution.
4. Examine the dataset documentation.
5. Develop a repeatable parser.
6. Classify candidate named entities.
7. Separate human individuals.
8. Preserve original source identifiers.
9. Preserve Scripture occurrence references.
10. Identify alternative names.
11. Review uncertain identities.
12. Normalize records into the project schema.
13. Validate the resulting candidate records.
14. Verify identities against Scripture.
15. Publish reviewed records.

### Proposed Internal Source Identifier

step-tipnr

### Current Status

Preliminary source and licensing review completed.

Recommended as the primary candidate
named-person inventory.

Exact file selection, version pinning,
parser development and controlled import
remain pending.

## 7. Theographic Bible Metadata

### Source Information

Project:

Theographic Bible Metadata

Repository:

https://github.com/robertrouse/theographic-bible-metadata

Project website:

https://theographic.netlify.app/

Theographic organizes Biblical information
as a knowledge graph connecting people,
places, passages and historical periods.

### Published Licensing

Creative Commons Attribution-ShareAlike
4.0 International.

Abbreviation:

CC BY-SA 4.0

License information:

https://creativecommons.org/licenses/by-sa/4.0/

Review the implications of ShareAlike before
incorporating adapted material into the
distributed Faithful Roots database.

The licensing of the dataset must remain
distinguishable from the licensing of any
associated website or application code.

### Available Data

The repository provides structured data
in formats including JSON and CSV.

Potentially relevant information includes:

- Biblical individuals
- Family relationships
- Biblical places
- Historical periods
- Scripture passages
- Connections between records

### Intended Use

Theographic is recommended as a supplementary
research and comparison resource.

Potential uses include:

- Comparing person inventories.
- Identifying missing individuals.
- Discovering candidate relationships.
- Reviewing existing knowledge graph structures.
- Comparing historical period classifications.
- Researching Biblical character metadata.

### Advantages

- Existing Biblical knowledge graph.
- Structured relationships.
- Downloadable data.
- Multiple information categories.
- Useful architectural reference.

### Limitations

The dataset may contain interpretive
classifications and source-derived claims
that require independent review.

Its coverage must not be treated as a
definitive census of all Biblical individuals.

ShareAlike licensing requires additional
consideration before adapted data is
distributed as part of Faithful Roots.

### Proposed Usage Restriction

Initially use Theographic for research
and comparison.

Do not copy substantial portions into
the canonical Faithful Roots database
until the intended use and associated
licensing obligations have been reviewed.

### Proposed Internal Source Identifier

theographic

### Current Status

Preliminary source and licensing review completed.

Research and comparison candidate.

Bulk incorporation remains unapproved.

## 8. Brady Stephenson Bible Data

### Source Information

Project:

Bible Data

Author:

Brady Stephenson

Repository:

https://github.com/BradyStephenson/bible-data

The repository provides structured Biblical
information in machine-readable datasets.

### Published Licensing

Creative Commons Attribution 4.0 International.

Abbreviation:

CC BY 4.0

License information:

https://creativecommons.org/licenses/by/4.0/

Review individual dataset provenance and
any incorporated third-party material.

### Relevant Dataset Categories

Potentially relevant files include:

- BibleData-Person.csv
- BibleData-PersonLabel.csv
- BibleData-PersonRelationship.csv
- BibleData-PersonVerse.csv
- BibleData-Book.csv
- BibleData-Reference.csv
- BibleData-Event.csv
- BibleData-Epoch.csv

Confirm exact filenames and formats
against the selected repository version
before developing import tools.

### Intended Use

This resource is a supplementary candidate
for genealogical relationship research.

Potential uses include:

- Candidate parental relationships.
- Candidate marital relationships.
- Candidate sibling relationships.
- Biblical person identification.
- Alternative names.
- Scripture reference discovery.
- Comparison of existing records.

### Advantages

- Structured CSV files.
- Dedicated relationship records.
- Individual identifiers.
- Scripture occurrence information.
- Suitable for repeatable import tools.

### Limitations

Relationship classifications may require
normalization into Faithful Roots terminology.

The dataset includes relationships beyond
ordinary genealogical connections.

Do not automatically classify every
relationship as a family relationship.

Verify individual claims against their
supporting Biblical passages.

### Proposed Internal Source Identifier

stephenson-bible-data

### Current Status

Preliminary source and licensing review completed.

Supplementary candidate relationship source.

Exact dataset selection, version pinning
and controlled import remain pending.

## 9. Additional Research Resources

Additional resources may be evaluated
during later research phases.

Potential categories include:

- Hebrew Biblical texts
- Greek Biblical texts
- Aramaic Biblical texts
- Biblical lexicons
- Biblical dictionaries
- Biblical encyclopedias
- Historical reference works
- Archaeological publications
- Biblical geography datasets
- Ancient historical records
- Scholarly genealogy research
- Chronology studies
- Alternative Biblical translations

Additional resources must undergo
appropriate evaluation before incorporation.

No unnamed or unreviewed resource should
be represented as an approved source.

## 10. Source Selection Priorities

Recommended source strategy:

| Purpose | Preferred candidate |
|---|---|
| Scripture evidence | World English Bible |
| Named-person inventory | STEP Bible TIPNR |
| Original-language names | STEP Bible resources |
| Candidate family relationships | Brady Stephenson Bible Data |
| Coverage comparison | STEP Bible and Theographic |
| Knowledge graph comparison | Theographic |
| Historical context | Reviewed scholarly resources |
| Final application records | Faithful Roots reviewed database |

The canonical Faithful Roots database should
be developed through research, normalization
and verification rather than blindly copying
a single external dataset.

## 11. Source Reliability Evaluation

Evaluate each resource according to:

- Identifiable authorship
- Research methodology
- Source transparency
- Scripture reference availability
- Original-language support
- Identity disambiguation methodology
- Relationship classification
- Documented uncertainty
- Correction procedures
- Version history
- Data accessibility
- Applicable licensing

Distinguish source reliability from
source licensing.

An openly licensed resource is not
automatically accurate.

An accurate resource is not automatically
permitted to be redistributed.

## 12. Source Licensing Categories

Potential source licensing categories
include:

- Public domain
- Creative Commons Attribution
- Creative Commons Attribution-ShareAlike
- Permissive software licenses
- Restricted licenses
- Copyright-protected material
- Unknown licensing

Each source must be evaluated individually.

Do not assume all files within a repository
have identical licensing.

Review embedded and incorporated
third-party resources where applicable.

## 13. Public-Domain Resources

Public-domain material may generally
be reused without copyright licensing
restrictions applicable to protected works.

However, review any separate conditions
concerning:

- Trademarked names
- Logos
- Third-party contributions
- Audio recordings
- Illustrations
- Additional protected material

Maintain source attribution as a
research transparency practice even
where attribution is not legally required.

## 14. Creative Commons Attribution

For resources licensed under CC BY 4.0:

- Identify the original source.
- Identify the creator or organization.
- Preserve required attribution.
- Identify the applicable license.
- Provide a license reference.
- Document significant modifications.
- Preserve relevant copyright notices.

Do not imply endorsement by the
original source creator.

## 15. Creative Commons ShareAlike

Resources licensed under CC BY-SA 4.0
require particular consideration when
adapted material is distributed.

Before incorporation:

- Review the applicable license.
- Determine the nature of the proposed use.
- Evaluate whether an adaptation is created.
- Determine compatible licensing.
- Preserve required attribution.
- Preserve applicable ShareAlike obligations.
- Document modifications.

Do not assume ShareAlike obligations
can be removed through data normalization.

Do not automatically apply the same
license to unrelated application code.

Where licensing implications remain
uncertain, keep the resource restricted
to appropriately permitted research use.

## 16. Faithful Roots Licensing Strategy

The licensing strategy should distinguish:

- Original application code
- Original Biblical research
- Original database content
- Adapted external datasets
- Scripture translation text
- Third-party software libraries
- Fonts
- Branding assets
- Documentation

Potential future licensing choices:

- MIT License for original application code.
- CC BY 4.0 for eligible original database content.
- Appropriate upstream licenses for adapted data.

These are proposals rather than approved
project-wide licensing decisions.

Do not publish a license that incorrectly
claims ownership or permission over
third-party material.

Final licensing must be reviewed before
an official release or external
contribution process is established.

## 17. Source Registry

Maintain a structured source registry.

Proposed location:

data/sources.json

Each source record should support:

- Permanent source identifier
- Source name
- Author or organization
- Official website
- Repository URL
- Source category
- Edition
- Version
- Git commit where applicable
- Publication date
- Retrieval date
- Applicable license
- License URL
- Attribution requirements
- Redistribution restrictions
- Modification requirements
- Import status
- Verification notes

The source registry must distinguish
approved sources from research candidates.

## 18. Source Version Pinning

External resources may change over time.

Each import must record:

- Exact source version
- Git commit identifier where applicable
- Release identifier where available
- Retrieval date
- Original filename
- File checksum where practical
- Import tool version
- Normalization rules

Do not rely solely on a mutable main
or master branch as a reproducible
source version.

Pin source files before bulk processing.

## 19. Original Source Preservation

Preserve original source information
where practical and legally permitted.

Preservation may include:

- Original source identifiers
- Original field names
- Original Scripture references
- Original classification
- Original relationship type
- Original source version
- Original import record

Do not overwrite source information
when converting it into the Faithful
Roots data structure.

Raw source files must not be published
unless redistribution is permitted.

Large research files do not need to be
included in the public website.

## 20. Data Import Architecture

Proposed development tool folders:

tools/
  import/
  normalize/
  audit/
  build/

Import tools should remain separate from
the public application interface.

The import process should produce:

- Candidate person records
- Candidate relationship records
- Source metadata
- Identity review records
- Validation reports
- Coverage reports
- Import logs

The public website should consume
reviewed application-ready data rather
than directly interpreting every
external dataset format.

## 21. Proposed Import Pipeline

The repeatable import workflow should
follow these stages:

1. Select an approved source.
2. Pin its exact version.
3. Retrieve the required source files.
4. Verify licensing.
5. Preserve source attribution.
6. Parse the source structure.
7. Normalize record formatting.
8. Classify named entities.
9. Preserve source identifiers.
10. Identify candidate individual records.
11. Identify candidate alternative names.
12. Identify candidate relationships.
13. Resolve identity conflicts.
14. Verify supporting Scripture.
15. Validate normalized records.
16. Review unresolved issues.
17. Update coverage records.
18. Approve eligible publication records.
19. Generate application data.
20. Record the import in version control.

Automated imports must not bypass
research and verification requirements.

## 22. Data Normalization

Different resources may represent
the same information differently.

Normalization should address:

- Individual identifier formats
- Personal names
- Alternative names
- Transliteration
- Biblical book abbreviations
- Scripture references
- Relationship direction
- Relationship classifications
- Historical periods
- Entity classifications
- Source identifiers
- Unknown values

Normalization must preserve the
meaning of the original evidence.

Do not interpret formatting changes
as proof of personal identity.

## 23. Identity Crosswalks

Maintain mappings between external
source identifiers and permanent
Faithful Roots identifiers.

A crosswalk record may include:

- Faithful Roots person identifier
- External source identifier
- External person identifier
- Association status
- Supporting evidence
- Review notes

Possible association statuses:

- Confirmed
- Candidate
- Disputed
- Rejected
- Unresolved

Do not assume that matching names
represent matching individual identities.

Crosswalks should prevent duplicate
records when multiple datasets identify
the same person.

## 24. Candidate Relationship Research

External relationship records should
initially be treated as candidate claims.

For each candidate relationship:

- Identify both individuals.
- Verify their identities.
- Examine relationship direction.
- Examine the original relationship type.
- Locate supporting Scripture.
- Determine appropriate classification.
- Identify relevant genealogical accounts.
- Record uncertainty.
- Record source provenance.
- Apply structural validation.

Only eligible reviewed claims should
enter the canonical relationship graph.

## 25. Scripture Verification

Scripture verification should assess:

- Whether the reference exists.
- Whether the correct individual is named.
- Whether the cited passage supports the claim.
- Whether the relationship is directly stated.
- Whether the relationship requires inference.
- Whether alternative interpretations exist.
- Whether genealogy gaps may be present.
- Whether the relationship belongs to a
  particular genealogical account.

A valid reference does not automatically
prove the claim associated with it.

Preserve relevant qualifications and
context from the Biblical passage.

## 26. Researching Names and Aliases

Alternative names should be examined
using appropriate evidence.

Potential evidence includes:

- Explicit Biblical name changes.
- Alternative forms in different passages.
- Translation differences.
- Original-language spellings.
- Transliteration differences.
- Historical context.
- Supporting genealogical information.

Do not merge individuals solely because
different resources associate them with
similar names.

Document unresolved identity questions.

## 27. Original-Language Research

Original-language research may help
resolve questions involving:

- Hebrew names
- Aramaic names
- Greek names
- Transliteration differences
- Similar personal names
- Alternative name forms
- Genealogical terminology
- Name meanings

Where sources disagree, identify the
disagreement rather than presenting
one conclusion as universally established.

Do not automatically treat a lexical
identifier as a unique personal identity.

## 28. Biblical Canon Compatibility

External resources may cover different
Biblical canons.

The initial application must support
the 66-book Protestant canon.

During imports:

- Identify the source canon.
- Map Biblical book identifiers.
- Confirm chapter numbering.
- Confirm verse numbering.
- Identify additional books.
- Identify textual additions.
- Preserve applicable source context.

Individuals appearing only outside the
initial supported canon should not be
counted as part of Protestant canon
coverage.

The architecture should preserve
the possibility of future canon expansion.

## 29. Scripture Reference Normalization

Use a consistent internal reference format.

Examples:

- GEN 2:7
- GEN 4:1-2
- GEN 5:3-5
- MAT 1:1-17
- LUK 3:23-38

Import tools should account for:

- Different book abbreviations
- Different book naming conventions
- Chapter ranges
- Verse ranges
- Multiple references
- Translation-specific versification
- Canon differences

Do not silently discard references
that cannot be normalized.

Flag them for review.

## 30. Conflicting External Sources

Multiple external datasets may disagree.

Potential disagreements include:

- Individual identity
- Preferred personal name
- Alternative names
- Parental relationships
- Spousal relationships
- Genealogical sequence
- Historical chronology
- Entity classification

When disagreements occur:

1. Preserve the relevant source claims.
2. Examine the supporting Biblical passages.
3. Evaluate source methodologies.
4. Identify potential shared upstream sources.
5. Record conflicting evidence.
6. Establish the appropriate certainty level.
7. Document the editorial conclusion.

Agreement between several datasets
does not constitute independent evidence
if they derive from the same source.

## 31. Matthew and Luke Research

Research the genealogies recorded in:

- Matthew 1:1-17
- Luke 3:23-38

Preserve:

- Recorded sequence
- Recorded names
- Alternative spellings
- Textual qualifications
- Account-specific relationships
- Identity uncertainties
- Potential genealogical gaps
- Relevant source information

Do not automatically harmonize the
two genealogical accounts.

Do not assume that an external
dataset's harmonization is established
Biblical fact.

Maintain separate account-specific
records and research notes.

## 32. Chronological Research

Historical chronology requires
particular caution.

Potential research materials include:

- Recorded Biblical lifespans
- Recorded ages at significant events
- Genealogical sequences
- Historical records
- Archaeological research
- Scholarly chronological studies

Distinguish:

- Explicit Biblical information
- Calculated relative chronology
- Estimated historical dates
- Disputed historical dates
- Alternative chronological models

Do not adopt one chronology as
universally established.

Document the assumptions behind
calculated historical dates.

## 33. Research Priority 1 — Early Humanity

Primary Biblical passages:

- Genesis 1-3
- Genesis 4
- Genesis 5
- Genesis 6-9

Initial research subjects:

- Adam
- Eve
- Cain
- Abel
- Seth
- Descendants of Cain
- Descendants of Seth
- Noah
- Noah's immediate family

Research objectives:

- Establish initial person identities.
- Document supported relationships.
- Distinguish identical personal names.
- Record explicitly stated lifespans.
- Preserve unknown family information.
- Test the initial database structure.

## 34. Research Priority 2 — Post-Flood Generations

Primary Biblical passages:

- Genesis 9-11

Research subjects:

- Shem
- Ham
- Japheth
- Their recorded descendants
- Post-Flood genealogical records
- Generations leading to Abraham

Distinguish individual persons from
nations, tribes and collective
genealogical designations.

Preserve uncertainties involving
eponymous individuals and peoples.

## 35. Research Priority 3 — Patriarchal Families

Primary Biblical passages:

- Genesis 11-50

Research subjects:

- Abraham and Sarah
- Hagar
- Ishmael
- Isaac and Rebekah
- Esau
- Jacob
- Leah
- Rachel
- Other documented spouses
- Children and descendants
- Extended patriarchal families

Research alternative names and
family relationships carefully.

Preserve documented multiple-spouse
family structures.

## 36. Research Priority 4 — Israelite Families

Primary Biblical resources include:

- Exodus
- Leviticus
- Numbers
- Deuteronomy
- Joshua
- Judges

Research subjects:

- Twelve tribes of Israel
- Tribal leaders
- Moses
- Aaron
- Levites
- Priestly families
- Judges
- Other identifiable individuals

Document tribal associations
separately from established personal
genealogical relationships.

## 37. Research Priority 5 — Royal Genealogies

Primary Biblical resources include:

- Ruth
- First Samuel
- Second Samuel
- First Kings
- Second Kings
- First Chronicles
- Second Chronicles

Research subjects:

- Ancestry of David
- David's family
- Solomon's family
- Kings of Judah
- Kings of Israel
- Royal spouses
- Royal descendants
- Other documented family relationships

Distinguish royal succession from
biological ancestry.

## 38. Research Priority 6 — Genealogies of Jesus

Primary Biblical passages:

- Matthew 1
- Luke 3

Supporting genealogical records
should be examined where relevant.

Research objectives:

- Establish both recorded sequences.
- Verify individual identities.
- Preserve distinct accounts.
- Identify shared documented individuals.
- Record uncertain identity associations.
- Avoid unsupported harmonization.
- Enable account-specific lineage exploration.

## 39. Research Priority 7 — Comprehensive Coverage

Expand the database systematically
across the entire supported canon.

Include:

- Prophets
- Priests
- Judges
- Kings
- Foreign rulers
- Biblical women
- Lesser-known individuals
- Genealogically isolated individuals
- Apostles
- Disciples
- Early Church individuals
- Individuals mentioned in the Epistles
- Other identifiable named individuals

Do not exclude someone solely because
their genealogy is unknown.

## 40. Coverage Audit Methodology

Maintain research coverage records for
every supported Biblical book.

For each book:

1. Review the complete Biblical text.
2. Identify candidate named individuals.
3. Compare names with external inventories.
4. Review each relevant occurrence.
5. Resolve or document identity uncertainty.
6. Verify alternative names.
7. Review documented relationships.
8. Verify supporting references.
9. Classify excluded entities.
10. Record unresolved research questions.
11. Record the audit status.

A completed import does not constitute
a completed Biblical book audit.

## 41. Research Metrics

Track meaningful progress measurements.

Potential metrics include:

- Unique named-person records
- Unnamed-person records
- Documented relationships
- Scripture-checked individuals
- Scripture-checked relationships
- Independently reviewed records
- Chapters reviewed
- Books reviewed
- Fully audited books
- Unresolved identity questions
- Unresolved relationship claims
- External sources reviewed

Avoid claiming a definitive total number
of Biblical individuals before establishing
a systematic counting methodology.

Do not calculate misleading coverage
percentages using an unverified total.

## 42. Research Documentation

Maintain records of significant
research decisions.

Research notes should document:

- Research question
- Affected individuals
- Affected relationships
- Relevant Scripture
- External sources
- Competing interpretations
- Evidence assessment
- Editorial conclusion
- Remaining uncertainty
- Review date

Preserve significant corrections
through version control.

## 43. Research Automation

Automation may assist with:

- Source file retrieval
- Data parsing
- Record normalization
- Scripture reference extraction
- Candidate identity matching
- Duplicate detection
- Relationship validation
- Coverage comparisons
- Research report generation

Automation must not independently
establish disputed identities or
unsupported genealogical facts.

Artificial intelligence may assist
with research organization, but its
outputs require verification.

Do not accept generated citations
without checking their existence
and relevance.

## 44. Research Correction Workflow

When an error or omission is identified:

1. Record the issue.
2. Identify affected records.
3. Review Scripture evidence.
4. Review external source information.
5. Establish the appropriate correction.
6. Update affected database records.
7. Preserve source provenance.
8. Run automated validation.
9. Update coverage records.
10. Record the correction in version control.

Do not preserve a known error merely
to maintain consistency with an
external dataset.

## 45. Attribution Presentation

Source attribution should eventually
be available through:

- Application About section
- Research and source information page
- Individual character profiles
- Relationship evidence panels
- Dataset documentation
- Relevant license notices
- Source registry

Attribution must remain understandable
to ordinary application users.

Users should be able to distinguish
Scripture, external research and
Faithful Roots editorial conclusions.

## 46. Source Summary

| Source | Published license | Proposed role |
|---|---|---|
| World English Bible | Public domain | Scripture text |
| STEP Bible Data | CC BY 4.0 | Named-person inventory |
| Theographic | CC BY-SA 4.0 | Research comparison |
| Brady Stephenson Bible Data | CC BY 4.0 | Candidate relationships |

These licensing classifications reflect
the publishers' stated terms at the
time of preliminary research.

Exact file-level permissions and
source versions must be reviewed
before controlled import.

## 47. Current Research Status

### Completed

- [x] Identify candidate Biblical data resources.
- [x] Identify STEP Bible TIPNR.
- [x] Identify Theographic Bible Metadata.
- [x] Identify Brady Stephenson Bible Data.
- [x] Identify World English Bible.
- [x] Review published source licensing.
- [x] Establish preliminary source priorities.
- [x] Establish proposed research workflow.
- [x] Establish Scripture verification requirements.

### Pending

- [ ] Final approval of Scripture translation.
- [ ] Select exact source editions.
- [ ] Pin external dataset versions.
- [ ] Complete file-level licensing review.
- [ ] Establish formal source registry.
- [ ] Retrieve approved source files.
- [ ] Develop TIPNR parser.
- [ ] Develop candidate relationship importer.
- [ ] Establish identity crosswalks.
- [ ] Develop normalization tools.
- [ ] Establish formal database schemas.
- [ ] Develop automated data validation.
- [ ] Verify initial Biblical person records.
- [ ] Verify initial relationship records.
- [ ] Establish book-by-book coverage tracking.
- [ ] Conduct comprehensive Biblical audits.
- [ ] Establish final project licensing.

## 48. Current Database Coverage

At the initial repository foundation stage:

- People committed to repository: 0
- Relationships committed to repository: 0
- Completed Biblical book audits: 0 of 66
- Approved bulk dataset imports: None
- Pinned external source snapshots: None

Earlier prototype datasets exist as
pre-release development drafts.

They have not yet been incorporated
into the official Faithful Roots
repository.

Do not treat prototype record counts
as published database coverage.

## 49. Research Maintenance

When introducing a new source:

1. Evaluate source reliability.
2. Review applicable licensing.
3. Record source provenance.
4. Document the intended use.
5. Obtain appropriate project approval.
6. Establish a reproducible import process.
7. Verify imported information.
8. Update this document.
9. Update the source registry.
10. Update DEVELOPMENT_STATUS.md.

When an existing source changes,
evaluate whether the new version
should replace the pinned version.

Do not automatically overwrite reviewed
data with unreviewed upstream changes.

## 50. Related Documentation

- PROJECT_REQUIREMENTS.md
- ARCHITECTURE.md
- DATA_POLICY.md
- DEVELOPMENT_STATUS.md
- BRANDING.md
- DESIGN_SYSTEM.md

## 51. Guiding Principles

- Scripture before unsupported interpretation.
- Research before speculation.
- Evidence before identity merging.
- Verification before publication.
- Licensing before redistribution.
- Source attribution before incorporation.
- Reproducibility before automated expansion.
- Systematic auditing before completeness claims.
- Transparency before artificial certainty.

Faithful Roots should build upon reliable
existing research while maintaining its
own clearly documented standards of
Biblical accuracy and integrity.

---

Faithful Roots: From Dust to Glory

Every name. Every generation. One story.
