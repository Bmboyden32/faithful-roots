# Initial database audit — Faithful Roots 0.1.0

Baseline: the initial Genesis–Revelation import, reconstructed from the distributed data packages and WEB research index. Counts agree with GitHub's reported structural validation; this is not an independent checkout of the live repository.

The read-only screening tool `tools/audit_biblical_data.py` checks literal references, name/alias occurrence, shared names, relationship endpoints, repeated same-type edges, self-links, and biological parent cycles/counts. It uses only the Python standard library. Run from the repository root with `python tools/audit_biblical_data.py`, or specify a new JSON output file with `--output audit-results.json`. The accompanying JSON is a historical snapshot, not a live or certified coverage record. The separate GitHub workflow reports screening counts without editing the database. Review findings do not fail the workflow; malformed inputs or execution errors do.

## Results

- 1,451 person records, all in review; 975 relationship records.
- 3,228 reference occurrences resolved in the local WEB research index (verse ranges and Psalm superscriptions supported).
- 39 relationship endpoint name-occurrence flags; 175 shared-name/alias groups. These are not confirmed errors. Pronouns, context, spelling differences, or genuinely different persons may explain them.
- 451 person records have no recorded relationship. This does not imply missing relatives; Scripture may not identify any.
- No missing endpoints, self-links, repeated same-type edges, biological-parent cycles, or children with more than two recorded biological parents were detected by these limited checks.
- Ecclesiastes, Song of Solomon and Lamentations have no resolved references from person/relationship records in this snapshot. This is not evidence of missing named persons, nor a completeness verdict.

## Review requirements

Check each flagged relationship in context in the preserved Scripture and cross-check the NKJV lawfully, without importing its copyrighted full text. Do not infer family ties from proximity, shared names or other research sources. Do not automatically merge or split identities. Preserve the distinct Matthew and Luke genealogy accounts. Independently audit every chapter for missing people, references and relationships; preserve ambiguities rather than resolving them by conjecture. Keep nonhuman entities and places out of the human genealogy graph. Dedicated genealogy and coverage records remain pending.

The WEB index is a derived research aid, not the full-fidelity rendering source. Neither name matching nor structural validation verifies textual accuracy, semantic support, historical identity, completeness or annotation fidelity. No Scripture, people or relationship records are changed by this package. No external proper-name data is included.
