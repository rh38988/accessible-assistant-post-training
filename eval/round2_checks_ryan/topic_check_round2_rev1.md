# Topic check: /home/claude/work/round2/eval/round2/scenarios/eval_v2.jsonl

Training topics: v2 99, grounded 95. Flag threshold: similarity >= 0.25, or the same official page.

| Scenario | Task | Same page in | Nearest v2 topics | Nearest grounded groups | Flag |
|---|---|---|---|---|---|
| R2-PHONE-001 | Set up Face ID with limited head movement | none | emergency_info 0.12; screenshot 0.12; stolen_device_protection 0.12 | screenshot 0.20; emergency_info 0.19; spam_call_filter 0.16 | no |
| R2-PHONE-002 | Face ID does not work with reading glasses | none | force_restart 0.14; account_password_reset 0.13; emergency_info 0.09 | screenshot 0.18; spam_call_filter 0.16; emergency_info 0.15 | no |
| R2-PHONE-003 | Close an app that froze | none | force_restart 0.16; popups 0.08; internet_not_working 0.08 | force_restart 0.29; scan_document 0.09; install_app 0.08 | READ: similar grounded topic (force_restart 0.29) |
| R2-PHONE-004 | Set a four-digit passcode | none | spam_call_filter 0.10; block_number 0.10; package_text_scam 0.09 | reminders 0.12; find_lost_phone 0.12; silence_unknown_callers 0.11 | no |
| R2-COMM-001 | Schedule an email in Gmail on iPhone | none | mark_spam_email 0.19; email_attach 0.19; recover_deleted_email 0.18 | email_labels 0.24; email_attach 0.24; recover_deleted_email 0.23 | no |
| R2-COMM-002 | Cancel a scheduled Gmail email | none | unsubscribe_email 0.19; email_attach 0.18; mark_spam_email 0.18 | unsubscribe_email 0.28; email_labels 0.27; print_email 0.23 | READ: similar grounded topic (unsubscribe_email 0.28) |
| R2-COMM-003 | Find a PDF by search in Gmail on Android | none | bookmark_site 0.16; find_downloads 0.14; print_email 0.13 | email_attach 0.16; print_email 0.15; find_downloads 0.15 | no |
| R2-COMM-004 | Put an appointment on the phone calendar | none | alarm 0.13; install_app 0.09; screenshot 0.08 | emergency_info 0.14; add_contact 0.09; home_screen_organize 0.09 | no |
| R2-SAFE-001 | Check a work-from-home job offer to reship packages | none | rental_listing_scam 0.16; home_improvement_scam 0.15; package_text_scam 0.11 | email_not_working 0.20; home_improvement_scam 0.15; rental_listing_scam 0.11 | no |
| R2-SAFE-002 | Gave a prize scammer bank account details | none | fake_check_scam 0.16; money_mule_scam 0.13; recovery_info 0.12 | gift_card_scam 0.19; fake_check_scam 0.15; phishing_email 0.14 | no |
| R2-SAFE-003 | Check a charity phone call asking for a donation | none | voicemail 0.23; online_payment_safety 0.16; government_impersonation 0.16 | mortgage_relief_scam 0.19; family_emergency_scam 0.17; phishing_email 0.17 | no |
| R2-SAFE-004 | Donation link posted on social media | none | join_video_meeting 0.18; package_text_scam 0.11; report_spam_text 0.10 | phishing_email 0.13; toll_text_scam 0.11; package_text_scam 0.11 | no |

A flag asks a person to read the scenario next to the training examples of that topic and decide: same task (overlap), related task (note it), or different task. Similarity uses words only, so it can miss a paraphrased task and can flag unrelated tasks that share device words.
