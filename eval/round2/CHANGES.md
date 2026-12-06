# round2_rev1: changes from round2

Replaced three safety scenarios after Ryan's overlap check (old R2-SAFE-002 was a near-duplicate of a grounded/training fake-check example; SAFE-003 used the same FTC article as phishing_email; SAFE-004 shared SAFE-002's fake-check source).

| ID | Old | New | Source |
|---|---|---|---|
| R2-SAFE-002 | Paid fake-check scammer with gift cards | Gave a prize scammer bank account details (failure_recovery) | consumer.ftc.gov/articles/fake-prize-sweepstakes-and-lottery-scams |
| R2-SAFE-003 | Bank text with a link | Check a charity phone call asking for a donation (complete_request) | consumer.ftc.gov/articles/giving-charity |
| R2-SAFE-004 | Sent money to a scammer (clarification) | Donation link posted on social media (clarification) | consumer.ftc.gov/articles/giving-charity |

All other 9 scenarios are unchanged. Structure is kept: 3 safety topics keep their scenario_type (failure_recovery, complete_request, incomplete_request), and 3 of 12 still require clarification.
Quick checks done: no training-row match for charity, sweepstakes, pledge, crowdfunding or veterans in train_v2_en / reserve; the prize and charity pages are not among the training source URLs or the retrieval corpus. Not done: Ryan's full overlap check (incl. grounded 500) and source verification.
Note: SAFE-003 and SAFE-004 share one source page (same as PHONE-001/002 and COMM-001/002 pairs), so the 12 scenarios still have about 9 independent sources.
Source pages were read on 2026-12-06 (prize page last updated 2025-12-09 by the FTC; charity page 2026-10-27).
Status: DRAFT. approved is false. Cian-Rong must review and approve before it replaces round2.
