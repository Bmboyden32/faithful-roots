
# Faithful Roots — Official Design System

## 1. Purpose

This document establishes the visual design system,
appearance requirements, colour palettes, typography
and accessibility standards for Faithful Roots.

Faithful Roots shares a general design philosophy
with Faithful Habits while maintaining its own
distinct Biblical and heritage-inspired identity.

This specification supersedes all previous application
colour collections, including the original seven
Faithful Habits themes and earlier accessibility
colour proposals.

## 2. Design Philosophy

The application should feel like a modern interactive
Biblical encyclopedia combined with a traditional
historical archive.

The design should embody:

- Timelessness
- Reverence
- Rustic elegance
- Historical inspiration
- Authenticity
- Scholarship
- Professionalism
- Accessibility
- Simplicity
- Consistency

The interface must prioritize functionality,
readability and Biblical exploration.

Decorative elements must not interfere with
application usability.

## 3. Official Theme Collection

The application must support nine selectable themes:

- Four Biblical light themes
- Four Biblical dark themes
- One High Contrast accessibility theme

All baseline colours are approved project requirements.

The six foundational colour tokens are:

- Accent
- Background
- Surface
- Panel
- Text
- On Accent

Additional functional colours may be derived where
necessary, provided the approved baseline colour
definitions remain unchanged.

## 4. Theme 1 — Ancient Scripture

Classification: Light

Replaces: Minimalist

Theme identity:

Aged parchment, walnut ink and muted olive.

| Token | HEX |
|---|---|
| Accent | #78623E |
| Background | #E9DFC8 |
| Surface | #F7EFDE |
| Panel | #D5C5A5 |
| Text | #40382C |
| On Accent | #FFFFFF |

Proposed default light theme.

## 5. Theme 2 — Garden of Eden

Classification: Light

Replaces: Faith Focused

Theme identity:

Botanical greens and natural ivory.

| Token | HEX |
|---|---|
| Accent | #42684A |
| Background | #E4EBDD |
| Surface | #F3F5ED |
| Panel | #CBD9C2 |
| Text | #293E2C |
| On Accent | #FFFFFF |

## 6. Theme 3 — Jerusalem

Classification: Light

Replaces: Steampunk

Theme identity:

Limestone, terracotta and desert sand.

| Token | HEX |
|---|---|
| Accent | #A06446 |
| Background | #E8DDCF |
| Surface | #F8F1E6 |
| Panel | #D9C5AD |
| Text | #48382E |
| On Accent | #FFFFFF |

## 7. Theme 4 — Kingdom of Judah

Classification: Dark

Replaces: Victorian

Theme identity:

Royal purple, antique gold and warm ivory.

| Token | HEX |
|---|---|
| Accent | #C7A568 |
| Background | #25202F |
| Surface | #352C40 |
| Panel | #493A50 |
| Text | #F0E5CE |
| On Accent | #25202F |

## 8. Theme 5 — Dead Sea Scrolls

Classification: Light

Replaces: Western

Theme identity:

Mineral teal, scroll beige, desert stone
and dark umber.

| Token | HEX |
|---|---|
| Accent | #5E7C7F |
| Background | #E4D8C7 |
| Surface | #F5EEE3 |
| Panel | #CDBBA0 |
| Text | #372E27 |
| On Accent | #FFFDF8 |

## 9. Theme 6 — Olive & Cedar

Classification: Dark

Replaces: Dark RPG

Theme identity:

Deep forest green and antique bronze.

| Token | HEX |
|---|---|
| Accent | #B6A078 |
| Background | #192820 |
| Surface | #27392D |
| Panel | #384B3D |
| Text | #E9E4D5 |
| On Accent | #192820 |

## 10. Theme 7 — Dust to Glory

Classification: Dark

Replaces: Sunset

Theme identity:

Earthy darkness illuminated by warm gold.

| Token | HEX |
|---|---|
| Accent | #D4B47C |
| Background | #211C16 |
| Surface | #342B21 |
| Panel | #493B2C |
| Text | #F5E9D2 |
| On Accent | #211C16 |

Proposed default dark theme.

## 11. Theme 8 — The Tabernacle

Classification: Dark

Theme identity:

Sacred blue, purple, scarlet, gold
and fine linen.

| Token | HEX |
|---|---|
| Accent | #D4B36A |
| Background | #17253F |
| Surface | #292B46 |
| Panel | #493451 |
| Text | #F4ECD9 |
| On Accent | #17253F |

### Additional Tabernacle Colours

| Colour | HEX |
|---|---|
| Royal Blue | #31588C |
| Purple | #694375 |
| Scarlet | #A6323D |
| Gold | #D4B36A |
| Fine Linen | #F4ECD9 |
| Silver | #C0C0C0 |
| Bronze | #AD8050 |

These supplementary colours may be used for
appropriate visual details, subject to readability
and accessibility requirements.

They must not override the established foundational
palette or introduce inconsistent genealogical
relationship meanings.

## 12. Theme 9 — High Contrast

Classification: Accessibility

Theme identity:

Pure black and white.

A simple, distraction-free, two-tone
accessibility theme.

| Token | HEX |
|---|---|
| Accent | #000000 |
| Background | #FFFFFF |
| Surface | #FFFFFF |
| Panel | #FFFFFF |
| Text | #000000 |
| On Accent | #FFFFFF |

### High Contrast Requirements

- Pure white backgrounds.
- Pure black text.
- Pure black icons.
- Pure black borders.
- Black buttons with white text.
- Clearly defined panels using black outlines.
- Highly visible focus indicators.
- Clearly distinguishable selected states.
- No decorative colours.
- No gradients.
- No unnecessary background textures.
- No colour-dependent instructions.
- No decorative shadows that introduce grey tones.

Pure black and white provide a theoretical
text contrast ratio of 21:1.

Actual interface components must still undergo
accessibility and readability testing.

Relationship distinctions must use line patterns,
labels, symbols and other non-colour indicators.

Scripture-specific colours must not override
the black-and-white appearance of this theme.

## 13. Proposed Default Themes

- Default light: Ancient Scripture
- Default dark: Dust to Glory
- Accessibility: High Contrast

The proposed light and dark defaults remain
subject to final approval by the project owner.

All nine themes must remain available regardless
of which default themes are selected.

Device appearance preferences must not override
an explicitly selected accessibility theme.

## 14. Theme Identifiers

Proposed internal theme identifiers:

| Theme | Identifier |
|---|---|
| Ancient Scripture | ancient-scripture |
| Garden of Eden | garden-of-eden |
| Jerusalem | jerusalem |
| Kingdom of Judah | kingdom-of-judah |
| Dead Sea Scrolls | dead-sea-scrolls |
| Olive & Cedar | olive-and-cedar |
| Dust to Glory | dust-to-glory |
| The Tabernacle | tabernacle |
| High Contrast | high-contrast |

Internal identifiers should remain stable once
the application begins storing user preferences.

Display names must remain independent of
internal identifiers.

## 15. Centralized Theme Architecture

Use centralized CSS custom properties or an
equivalent reusable design-token system.

Individual components must not independently
hardcode theme-dependent interface colours.

Proposed foundational CSS tokens:

- --color-accent
- --color-background
- --color-surface
- --color-panel
- --color-text
- --color-on-accent

Additional functional tokens should support:

- Primary text
- Secondary text
- Muted text
- Link text
- Borders
- Dividers
- Hover states
- Active states
- Selected states
- Focus indicators
- Disabled states
- Shadows
- Overlays
- Success indicators
- Warning indicators
- Error indicators
- Graph backgrounds
- Graph nodes
- Graph connections
- Timeline elements
- Scripture quotations
- Navigation components
- Tooltips
- Search results
- Modal dialogs

Theme-dependent components must consume these
centralized tokens.

Additional themes should be implementable without
rewriting individual application components.

## 16. Proposed Implementation Structure

styles/
  themes.css
  main.css

src/
  theme.js

Responsibilities:

### themes.css

- Foundational colour definitions
- Theme-specific CSS custom properties
- Derived functional colour tokens
- Scripture colour definitions
- Theme-aware typography tokens
- High Contrast overrides

### main.css

- Shared application layout
- Responsive styling
- Component appearance
- Navigation
- Cards and panels
- Buttons
- Character profiles
- Graph interface
- Accessibility styling

### theme.js

- Available theme definitions
- Theme selection
- Theme initialization
- Appearance preferences
- Device preference detection
- Theme previews
- Preference persistence
- Appearance reset
- Saved preference validation

This file structure remains subject to
implementation requirements.

## 17. Appearance Settings

Provide a dedicated Appearance or Theme section
within application settings.

Users should be able to:

- Select any of the nine themes.
- Preview available themes.
- Apply a theme immediately.
- Retain their selected theme across sessions.
- Follow device light or dark appearance.
- Disable automatic device appearance.
- Reset appearance preferences.
- Adjust application text size.
- Select the High Contrast theme.

Theme selection must not require:

- A user account
- A server connection
- A paid service
- A page reload

Use local storage or an appropriate client-side
persistence mechanism.

Handle unavailable storage and invalid saved
preferences gracefully.

Where practical, initialize the selected theme
before the interface becomes visible to minimize
flashing of the default appearance.

## 18. Typography Philosophy

Faithful Roots should retain the general
typographic philosophy of Faithful Habits.

Use elegant serif typography for editorial,
historical and inspirational content.

Use clean sans-serif typography for functional
interface elements.

### Proposed Serif Font

- Georgia
- Appropriate serif system fallbacks

### Proposed Sans-Serif Font

- Roboto
- Appropriate sans-serif system fallbacks

These font choices remain provisional.

The application must remain readable when
preferred fonts are unavailable.

The application should not depend on an external
font service to remain functional.

## 19. Typography Hierarchy

### Serif Typography

Use for:

- Faithful Roots branding
- Main page headings
- Section headings
- Biblical character names
- Historical period headings
- Genealogical titles
- Inspirational messages
- Selected historical content
- Selected editorial content

### Sans-Serif Typography

Use for:

- General body text
- Buttons
- Navigation
- Search fields
- Filters
- Family tree node labels
- Tooltips
- Metadata
- Settings
- Form controls
- Functional interface elements

Use responsive web font sizes rather than
directly copying Android font measurements.

Maintain comfortable reading sizes,
line spacing and paragraph spacing.

Avoid overly decorative typography.

## 20. Adjustable Text Sizes

Provide adjustable application text sizes.

The implementation should support:

- A default text size.
- Smaller text where appropriate.
- Larger text for improved readability.
- Persistent text-size preferences.
- Resetting to the default text size.

Text resizing must not unnecessarily cause:

- Clipped text
- Overlapping controls
- Hidden information
- Unusable navigation
- Inaccessible dialogs
- Broken character profiles

Graph labels should remain readable through
appropriate font sizing and graph zoom controls.

Browser zoom and operating-system accessibility
preferences should remain supported.

## 21. Scripture Colour System

Retain compatibility with the established
Faithful Habits Scripture colour system.

### Scripture Highlight Colours

Each highlight uses 28 percent opacity.

| Highlight | HEX |
|---|---|
| Yellow | #FFD54F |
| Green | #81C784 |
| Blue | #64B5F6 |
| Pink | #F06292 |

### Words of Jesus

| Theme classification | HEX |
|---|---|
| Dark | #FF9990 |
| Light | #A32121 |

These definitions should be implemented as reusable
design tokens when relevant Scripture features
are developed.

Check readability against each applicable theme.

The High Contrast theme must use black-and-white
non-colour alternatives instead of red text or
decorative highlight colours.

The inclusion of these colour definitions does
not automatically require development of a
complete Bible Reader or highlighting system.

## 22. Shared Interface Design

Retain the following established characteristics
of the Faithful application family:

- Rounded cards and panels
- Pill-shaped primary buttons
- Pill-shaped secondary buttons
- Thin, understated dividers
- Clean outlined icons
- Theme-coloured progress indicators
- Consistent navigation
- Generous spacing
- Uncluttered layouts
- Theme-aware backgrounds
- Theme-aware text
- Theme-aware borders
- Theme-aware icons
- Persistent appearance preferences
- Elegant serif headings
- Accessible interface typography

Adapt these characteristics to a responsive
web application.

Do not directly reproduce an Android layout
where it would interfere with web usability.

## 23. Responsive Layout

The application must support:

- Desktop browsers
- Tablet browsers
- Smartphone browsers
- Portrait orientation
- Landscape orientation

Desktop layouts may include:

- Top navigation
- Navigation sidebars
- Large graph canvas
- Character information panels
- Collapsible filters

Mobile layouts may include:

- Compact navigation
- Bottom navigation where appropriate
- Collapsible panels
- Expandable search
- Touch-friendly graph controls
- Full-screen character profiles

The interactive family tree must remain
a central feature across screen sizes.

Avoid unnecessary horizontal page scrolling.

Horizontal and vertical graph navigation
must remain available within the graph itself.

## 24. Interactive Family Tree Appearance

Every application theme must support the
genealogical graph consistently.

Theme-aware graph elements should include:

- Graph canvas
- Individual person nodes
- Selected individuals
- Ancestor nodes
- Descendant nodes
- Parent-child connections
- Marriage connections
- Sibling connections
- Legal ancestry connections
- Recorded ancestral connections
- Alternative genealogical accounts
- Inferred relationships
- Disputed relationships
- Highlighted ancestral paths
- Search result highlights
- Expand and collapse controls
- Navigation controls
- Minimap
- Relationship legend
- Information panels
- Scripture references
- Timeline markers

The graph must remain readable at different
zoom levels and on different screen sizes.

## 25. Genealogical Semantic Visual System

Genealogical meaning must remain independent
of decorative theme colours.

Relationship types should be distinguishable
through combinations of:

- Solid lines
- Dashed lines
- Dotted lines
- Directional indicators
- Relationship labels
- Symbols
- Icons
- Accessible descriptions
- Colour accents where appropriate

Relationship certainty must be distinguishable
from relationship type.

For example, an inferred parent-child relationship
must remain identifiable as both a parental
relationship and an inferred claim.

Proposed visual conventions:

| Relationship | Proposed visual treatment |
|---|---|
| Parent-child | Solid directional line |
| Marriage | Double or distinctive patterned line |
| Sibling | Labelled non-directional connection |
| Recorded ancestry | Long-dashed directional line |
| Legal ancestry | Distinct labelled connection |
| Inferred relationship | Certainty marker or patterned overlay |
| Disputed relationship | Question marker and explicit label |
| Selected path | Increased line weight and path indicator |

These visual conventions are preliminary and
must be evaluated during graph development.

The final implementation must include a
clear, accessible relationship legend.

Do not rely exclusively on colour to communicate
relationship type, certainty or selection.

## 26. Accessibility Requirements

Accessibility must be considered throughout
application development.

Aim for WCAG 2.2 Level AA conformance
where applicable.

Requirements include:

- Accessible colour contrast
- Adjustable text sizes
- Keyboard navigation
- Screen reader compatibility
- Semantic HTML
- Accessible form labels
- Visible focus indicators
- Logical focus order
- Accessible dialogs
- Touch-friendly controls
- Reduced-motion support
- Responsive layouts
- Non-colour relationship indicators
- Accessible graph alternatives
- Accessible error messages
- Accessible search results

The application must not require a mouse
to access essential functionality.

Users should be able to explore Biblical
relationships through accessible text-based
information as an alternative to the visual graph.

Accessibility conformance must not be claimed
before appropriate testing has been completed.

## 27. Colour Contrast Standards

Use the following accessibility targets:

- Normal text: at least 4.5:1 contrast.
- Large text: at least 3:1 contrast.
- Essential non-text interface indicators:
  at least 3:1 contrast where applicable.

Evaluate appropriate foreground and background
combinations throughout all nine themes.

Check:

- Body text
- Headings
- Secondary text
- Muted text
- Links
- Button text
- Search controls
- Navigation
- Graph labels
- Relationship indicators
- Focus outlines
- Selected states
- Dialogs
- Scripture quotations
- Tooltips

Approved baseline colours must not be silently
changed to resolve contrast issues.

When necessary:

1. Identify the problematic colour combination.
2. Record its calculated contrast ratio.
3. Propose a derived functional colour or
   alternative component treatment.
4. Preserve the approved baseline colour values.
5. Document the proposed adjustment.
6. Verify the resulting appearance and contrast.

Maintain a separate contrast assessment document
or testing record during implementation.

## 28. Logo Integration

Preserve the approved engraved oak-tree logo
and its established composition.

Theme-compatible production variants may include:

- Original monochrome emblem
- Light-background emblem
- Dark-background emblem
- Theme-accent emblem
- Transparent PNG emblem
- Scalable SVG emblem
- Simplified application icon
- Browser favicon

Do not create an unrelated logo for each theme.

Do not alter the approved:

- Tree
- Canopy
- Negative-space cross
- Root structure
- Mountain landscape
- Architectural arch

The High Contrast theme must preserve
its black-and-white appearance.

See BRANDING.md for the authoritative
branding and logo requirements.

## 29. Motion and Visual Effects

Use restrained animations and transitions
where they improve usability.

Potential uses include:

- Panel expansion
- Theme changes
- Graph navigation
- Search result selection
- Dialog transitions

Respect reduced-motion preferences.

Avoid:

- Excessive animations
- Decorative movement
- Distracting effects
- Artificial metallic gradients
- Heavy background textures
- Neon styling
- Literal fantasy game interfaces

Animations must not be required to understand
important application information.

## 30. Design System Testing

Test the design system throughout development.

### Theme Testing

- [ ] All nine themes available
- [ ] All 54 foundational HEX values verified
- [ ] Additional Tabernacle colours verified
- [ ] Theme previews working
- [ ] Immediate theme application working
- [ ] Theme persistence working
- [ ] Device appearance support working
- [ ] Appearance reset working
- [ ] Invalid saved preferences handled
- [ ] Initial theme flashing minimized

### Accessibility Testing

- [ ] Text contrast reviewed
- [ ] Button contrast reviewed
- [ ] Graph contrast reviewed
- [ ] High Contrast theme reviewed
- [ ] Keyboard navigation tested
- [ ] Screen reader compatibility tested
- [ ] Focus indicators tested
- [ ] Adjustable text sizes tested
- [ ] Browser zoom tested
- [ ] Reduced-motion support tested
- [ ] Non-colour relationship indicators tested

### Responsive Testing

- [ ] Desktop layout tested
- [ ] Tablet layout tested
- [ ] Smartphone layout tested
- [ ] Portrait orientation tested
- [ ] Landscape orientation tested
- [ ] Touch controls tested
- [ ] Graph navigation tested
- [ ] Character profile readability tested

### Branding Testing

- [ ] Original logo preserved
- [ ] Theme-compatible logo variants reviewed
- [ ] Small-scale logo readability tested
- [ ] Light and dark backgrounds reviewed
- [ ] High Contrast compatibility reviewed

These items represent implementation and testing
requirements, not completed functionality.

## 31. Current Approval Status

### Approved

- [x] Nine application themes
- [x] All foundational colour values
- [x] Additional Tabernacle colours
- [x] Black-and-white High Contrast theme
- [x] Shared Faithful design philosophy
- [x] Centralized theme architecture requirement
- [x] Persistent appearance settings requirement
- [x] Adjustable text-size requirement
- [x] Scripture colour definitions
- [x] Accessibility requirements
- [x] Approved baseline logo

### Provisional

- [ ] Default light theme: Ancient Scripture
- [ ] Default dark theme: Dust to Glory
- [ ] Serif font: Georgia
- [ ] Sans-serif font: Roboto
- [ ] Final typography scale
- [ ] Internal theme identifiers
- [ ] Final genealogical line conventions
- [ ] Final responsive navigation layout
- [ ] Derived functional colour adjustments

### Implementation Pending

- [ ] Centralized theme stylesheet
- [ ] Theme management module
- [ ] Appearance settings interface
- [ ] Text-size controls
- [ ] Theme-aware graph rendering
- [ ] Accessibility verification
- [ ] Production branding assets

## 32. Design System Maintenance

When approved design changes are introduced:

1. Update this document.
2. Preserve established baseline requirements
   unless explicitly superseded.
3. Update centralized design tokens.
4. Verify existing component compatibility.
5. Verify accessibility.
6. Verify responsive behaviour.
7. Update relevant testing records.
8. Update DEVELOPMENT_STATUS.md.
9. Record changes through version control.

Do not implement unapproved brainstorming
concepts as permanent design decisions.

## 33. Related Documentation

- PROJECT_REQUIREMENTS.md
- BRANDING.md
- DEVELOPMENT_STATUS.md
- ARCHITECTURE.md

## 34. Guiding Principles

- Refine rather than reinvent.
- Accessibility before decoration.
- Consistency before unnecessary complexity.
- Preserve approved colour definitions.
- Preserve established branding.
- Keep genealogical meanings independent
  of decorative themes.
- Maintain readability across all devices.
- Keep Faithful Roots grounded in its
  Biblical and historical purpose.

---

Faithful Roots: From Dust to Glory

Every name. Every generation. One story.
