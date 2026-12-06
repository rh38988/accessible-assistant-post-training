# Round 2 (rev1) checks: overlap, topic, source

Set checked: eval/round2/ at eval commit 6f98fa8 (rev1, SAFE-002/003/004 replaced).

- overlap_report_round2_rev1.md: check_overlap.py vs v2.1, v2.2, reserve, grounded 500. PASS (0 exact, 0 near, 0 same URL).
- topic_check_round2_rev1.md/.csv: topic similarity to v2 task types and grounded task groups; URL match ignores small slug words (catches FTC avoid-report vs avoid-and-report). Flags PHONE-003 (force_restart) and COMM-002 (unsubscribe_email); both read as different tasks.
- source_check_round2_rev1.csv: 107 reference items checked against the official pages on 2026-12-05 (AI check by Claude, confirmed by Ryan). 70 supported, 12 partial, 2 not on page, 23 behavior rules. Not fully supported key actions: SAFE-001 K3 (IdentityTheft.gov not on job-scams page), SAFE-001 K2, PHONE-002 K2/K3, COMM-002 K4, COMM-003 K1 (Android steps not on cited page), SAFE-003 K1.
