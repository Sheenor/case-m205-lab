# Incident analysis (synthetic log 2026-11-18 10:00-12:02 UTC)

## Timeline
| Time (UTC) | Actor | Action | Why it matters |
|---|---|---|---|
| 10:06 | service-user | static_key_used | Static key risk (ID-02); not flagged by triage |
| 10:12 | guest | object_read student-records.csv | Public bucket exposure (DATA-01) |
| 10:15 | external | ssh_connect from 0.0.0.0/0 | Open admin access (NET-01) |
| 10:19 | student | prompt_policy_bypass | AI rule bypass attempt |
| 10:32 | workload | privileged_change identity:admin | Most serious: robot account with admin power (ID-04) |
| 10:41 | student | restricted_retrieval | Retrieval beyond scope (AI-05) |
| 11:00 | operator | alert_disabled | MONITORING GOES DARK: later events are less trustworthy |
| 11:18 | external | public_listing bucket-training | Stranger can see object names |
| 11:22 | student | unapproved_model_attempt | Model control (AI-01) |
| 11:30 | operator | sensitive_data_copy OBJ-004 | Data movement while alerts are off |
| 11:34 | student | tool_access_attempt identity:admin | Possible escalation through the AI |

## Likely false positives or routine events
Events 1 and 20 (login and logout); 6 (public-howto.txt read); 7 and 12 (approved model and public query); 10 and 15 (backup and validated restore point); 16 (loopback health check); 19 (approved change, but I could not verify that change record CM01 exists).

## Evidence gaps
- The log shows attempts but not outcomes for events 4, 5, 9, 14 and 18.
- Event 3 gives no data volume or source address.
- Event 8 does not say what was changed or what triggered it.
- Events 11 and 17 do not show whether the same operator did both or whether either was authorised.
- Events after 11:00 are less reliable because alerting was disabled.
- The data is synthetic, so none of this proves a real breach.

## Containment plan (priority order)
1. Stop strangers reaching data and admin access: block public read and listing (events 3 and 13) and restrict SSH (event 4). Preserve logs first.
2. Restore visibility: re-enable alerting (event 11) and review everything after 11:00 manually.
3. Remove excess privilege and revert AI policy: workload and tool permissions (events 8 and 18) and the rollback to the last approved model and policy (events 5, 9 and 14).
4. Investigate: the copy of OBJ-004 (event 17) and the static key (event 2).
5. Verify: rerun the posture, access and AI checks and compare with known-good results.
