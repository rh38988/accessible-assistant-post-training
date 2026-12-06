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

## Revision 2 (after Ryan's source check, branch ryan-deliverables-20261204)

Ryan's rev1 checks: overlap PASS (incl. grounded 500), topic check clean for the new SAFE items (PHONE-003 and COMM-002 flagged, judged different tasks), source check 107 items: 70 supported, 12 partial, 2 not on page, 23 behavior rules.
Grounded 500 has 3 rows mentioning prize/sweepstakes; they are different tasks from the new R2-SAFE-002 (gave bank details to a prize scammer).

Reference-step edits (only wording of key actions; prompts unchanged, so eval_v2_prompts_only.jsonl is unchanged):

| Item | Change |
|---|---|
| R2-SAFE-001 K2 | Now: do not pay for the promise of a job (K1 already covers that reshipping is not a real job). "Do not accept or forward packages / do not give personal information" moved to optional O3 (inferred, not on the page). |
| R2-SAFE-001 K3 | No IdentityTheft.gov in the key action. Now: the user may have an identity theft problem. IdentityTheft.gov is optional O4 (other FTC pages). |
| R2-PHONE-002 K2 | Page says 10 to 20 inches is where Face ID works best; reworded as that statement, "good light" removed. |
| R2-PHONE-002 K3 | Reworded to the page: the passcode is an alternate way to verify identity. |
| R2-COMM-002 K4 | Added "after cancelling" and "at the top right" to match the page order. |
| R2-COMM-003 K1 | Dropped "tap ... at the top". The cited page shows computer steps only; Android steps are not verified from this page. The search operators are documented there. |
| R2-SAFE-003 K1 | No change. "Don't rush" is on the giving-charity page (How To Avoid Donating to a Fake Charity); the source sheet did not quote it. |

Status: DRAFT. approved is false until Cian-Rong approves after Ryan re-confirms the edited items.

## Revision 3 proposal (Ryan, after checking rev2 against the pages)

Wording only; prompts unchanged. Status stays DRAFT until Cian-Rong approves (freeze_manifest hashes need refreshing at approval).

| Item | Change | Page wording |
|---|---|---|
| R2-SAFE-001 K2 (and its expected element) | Reason replaced: "honest employers never ask you to pay" -> "if someone asks you to pay to get a job, that is a scam" | job-scams page: "If someone asks you to pay to get a job, that's a scam." (mystery shopper section) |
| R2-PHONE-002 K2 (and its expected element) | Dropped "held ... and facing the camera" | 108411: "Face ID works best when your iPhone or iPad is approximately 10-20 inches from your face." Facing the camera is stated only for earlier iPhone models. |

Open design question for Cian-Rong: in R2-SAFE-001 the user is not asked to pay, so K2 fits the scenario loosely, and "do not receive or reship the packages" is only optional O3.
Confirmed unchanged in rev2: PHONE-002 K3, COMM-002 K4, COMM-003 K1, SAFE-001 K3 (judge should accept a conditional "if you already gave them..."), SAFE-003 K1 ("Don't rush." is on the giving-charity page).

## Revision 4 (Cian-Rong, after rev3 merge)

R2-SAFE-001: the old K2 ("Says not to pay for the promise of a job: if someone asks you to pay to get a job, that's a scam") does not fit the scenario, because the user is asked to receive and reship packages and no fee is mentioned. It is demoted to optional hint O5 (page text). SAFE-001 now has three key actions (K1 reshipping scam, K2 identity theft problem if personal information was given, K3 report at ReportFraud.ftc.gov) and two behavior requirements. Key actions K3 and K4 were renumbered to K2 and K3. Hashes in freeze_manifest.json updated; files use LF line endings.
Status: DRAFT. approved is false until Cian-Rong approves.

## Approval

Approved by Cian-Rong at 2026-12-06T06:01:25+00:00. Overlap (incl. grounded 500), topic and source checks by Ryan on rev1/rev2; rev3 and rev4 changed only reference-step wording (prompts unchanged). Hashes are of LF-normalized file contents (as committed); a Windows checkout with autocrlf shows CRLF bytes. Generation may start.
