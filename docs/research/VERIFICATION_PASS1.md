# Step 12.1 — Consolidated database verification, pass 1

## Scope

Based on reconstructed import packages through Identity 7, matching GitHub audit #8 counts. Not a live checkout. WEB research index used for evidence; NKJV review pending.

- Person records: 2004; relationship records: 1403 (unchanged).
- Person/relationship schema validation passed locally.
- 243 reference occurrences added; one misleading person reference removed with provenance retained.
- 18 existing alternate-name entries checked; no automatic identity merges.
- 16 targeted pair decisions, including the Uzziah/Azariah merge recommendation.
- 853 distinct pairs in the review inventory, including targeted cross-name pairs. 837 remain pending.
- 3098 earlier STEP literal-reference candidates tracked; 236 received citations in this pass. The 3,098 rows include 3,095 no-match and 3 multiple-match candidates. One nonperson occurrence is excluded, 11 interpretation cases are deferred, and 2,850 remain pending without targeted review.

## Key decisions

- `peter` / `simon-the-zealot` — **separate-textual-entries**. Both listed separately in the same gathering. Evidence: Acts 1:13.
- `pashhur-father-of-gedaliah` / `pashhur-son-of-malchijah` — **unresolved**. The two patronymic roles are explicit, but the text does not state whether Gedaliah’s father is the same Pashhur as Malchijah’s son. Keep separate provisionally. Evidence: Jeremiah 38:1; Jeremiah 21:1.
- `zedekiah-son-of-josiah` / `zedekiah-son-of-jehoiakim` — **separate-textual-entries**. Different stated parentage. No automatic merge; interpretation of genealogical terminology remains open. Evidence: 1 Chronicles 3:15; 1 Chronicles 3:16.
- `enoch-son-of-cain` / `enoch-son-of-jared` — **separate-textual-entries**. Different named fathers in separate genealogies. Evidence: Genesis 4:17; Genesis 5:18.
- `lamech-son-of-methushael` / `lamech-father-of-noah` — **separate-textual-entries**. Different named fathers in separate genealogies. Evidence: Genesis 4:18; Genesis 5:25.
- `noah` / `noah-daughter-of-zelophehad` — **separate-textual-entries**. Noah son of Lamech and Noah daughter of Zelophehad. Evidence: Genesis 5:29; Numbers 26:33.
- `joshua-son-of-nun` / `joshua-son-of-jehozadak` — **separate-textual-entries**. Different named fathers and settings. Evidence: Numbers 13:16; Haggai 1:1.
- `jonah` / `jonah-father-of-peter` — **separate-textual-entries**. Prophet son of Amittai and father of Simon Peter are recorded in distinct historical settings. Evidence: Jonah 1:1; John 1:42.
- `jehoshaphat-in-1-kings-4-17` / `jehoshaphat-son-of-ahilud` — **separate-textual-entries**. Different fathers and offices in the same list. Evidence: 1 Kings 4:17; 1 Kings 4:3.
- `abigail-sister-of-zeruiah` / `abigail-wife-of-nabal` — **separate-textual-entries**. One named as David’s sister and mother of Amasa; the other as David’s wife after Nabal’s death. Evidence: 1 Chronicles 2:16; 1 Chronicles 2:17; 1 Samuel 25:42.
- `rahab` / `rahab-in-matthew` — **unresolved**. Likely traditional identification, but Matthew does not explicitly identify her as the woman of Jericho. Preserve separate records. Evidence: Joshua 2:1; Matthew 1:5.
- `shemida-father-of-likhi` / `shemida-son-of-gilead` — **unresolved**. Parallel Manasseh context supports a candidate match; duplicate child links exist, but parentage is not repeated in the Chronicles verse. Evidence: Numbers 26:32; 1 Chronicles 7:19.
- `timna-concubine-of-eliphaz` / `timna-sister-of-lotan` — **unresolved**. Roles could belong to one individual, but the passage does not explicitly equate them. Evidence: Genesis 36:12; Genesis 36:22.
- `shealtiel-in-matthew` / `shealtiel-in-luke` — **unresolved**. Different preceding names; preserve account-specific records pending genealogy reconciliation. Evidence: Matthew 1:12; Luke 3:27.
- `zerubbabel-in-matthew` / `zerubbabel-in-luke` — **unresolved**. Same preceding name but different following branches; preserve both accounts until reconciliation. Evidence: Matthew 1:12; Luke 3:27.
- `azariah-king-of-judah` / `uzziah-in-matthew` — **merge-supported**. Parallel king accounts have the same father, age, reign length and successor Jotham. Matthew names Uzziah as Jotham’s predecessor. Canonical identity is supported; do not reinterpret Matthew’s compressed lineage as immediate biological parentage. Evidence: 2 Kings 15:1; 2 Kings 15:2; 2 Kings 15:7; 2 Kings 15:32; 2 Chronicles 26:1; 2 Chronicles 26:3; 2 Chronicles 26:23; Matthew 1:9.

## Deferred citation matches

- `adam` — Hosea 6:7: Possible place or generic Adam reading; defer.
- `adam` — Job 31:33: Comparison can be translated differently; defer.
- `boaz` — 1 Kings 7:21: Temple pillar, not the person.
- `david` — Ezekiel 34:23: Prophetic use of David; referent interpretation deferred.
- `david` — Hosea 3:5: Prophetic use of David; referent interpretation deferred.
- `elijah` — Mark 6:15: Reported identification of Jesus, not evidence of Elijah’s identity.
- `elijah` — Matthew 11:14: John the Baptist comparison; defer identity interpretation.
- `hosea` — Romans 9:25: Book attribution; defer rather than imply a narrative person occurrence.
- `isaac` — Amos 7:9: Collective usage; defer.
- `moses` — Judges 18:30: Textual variant Moses/Manasseh requires cross-translation review.
- `moses` — Judges 1:16: Kinship wording varies across translations; defer.
- `solomon` — Song of Solomon 1:1: Attribution/heading; defer authorship interpretation.

## Installation and interpretation

Copy the data and docs folders into the repository. The changed records are intentional replacements; no deletions or new persons/relationships. Keep all review statuses provisional. The Uzziah record remains separate pending controlled merge and genealogy schema confirmation. Do not treat queue counts as distinct people or completed coverage. The full JSON report records changes, decisions and outstanding candidates.

STEPBible TIPNR data created by STEPBible.org based on work at Tyndale House Cambridge (CC BY 4.0), https://github.com/STEPBible/STEPBible-Data and https://creativecommons.org/licenses/by/4.0/. Candidate labels and citations adapted for research; Scripture evidence checked in supplied WEB index.
