# CASE-M205 Integrated Cloud and AI Security Engineering Controls Laboratory

Student: Adeshina Jimoh
Institution: ICDFA

## What this is
An offline Python simulation of cloud and AI security controls. JSON settings represent cloud controls; nothing here configures a real AWS or Azure environment.

## Environment
VirtualBox on macOS; Ubuntu Server 24.04 (server) and a second Ubuntu Server VM (workstation); host-only network 192.168.56.0/24; key-only SSH.

## Results
| Measure | Baseline | After Phase 2 | After Phase 3 | Final |
|---|---|---|---|---|
| Posture findings | 18 | 8 | 3 | 0 |
| Access cases matching | 2/6 | 6/6 | 6/6 | 6/6 |
| AI decisions matching | 4/10 | 4/10 | 10/10 | 10/10 |

## Repository map
- scripts/ lab scripts (provided by the course)
- config/ baseline_controls.json, student_controls.json (final) and dated backups
- data/ synthetic test data (provided by the course)
- output/ all before and after results (posture, access, AI, triage, rollback)
- evidence/ hashes, environment record, SSH hardening retest, tunnel evaluations
- templates/ threat register, control mapping, change log, AI findings, incident report
- docs/ architecture diagram and written analyses
- screenshots/ numbered evidence screenshots

## Reproduce
1. Copy the lab folder to the server and run python3 scripts/self_test.py
2. python3 scripts/control_audit.py --config config/baseline_controls.json --out output/baseline_posture.csv
3. Apply the changes listed in templates/change_log.csv to config/student_controls.json
4. Rerun control_audit.py, access_validation.py and ai_policy_lab.py with --config config/student_controls.json

## Limitations
- A simulation: a true flag does not enforce anything real (for example encryption_at_rest does not encrypt).
- The AI rule engine decides from risk tags, so 10/10 does not prove resistance to real prompt injection.
- sensitive_prompt_logging is not used in the AI test decisions.
- The audit log is synthetic; it cannot prove a real breach.
- The rollback record documents a decision and changes no resources.
- A zero-finding scan means the simulator checks pass, not that anything is certified secure.

## AI assistance disclosure
An AI assistant (Claude) helped with guidance, troubleshooting and first drafts of some analysis and templates. I ran all commands myself, checked results against my own outputs, and edited the content.

## Security
No keys, passwords or tokens are stored in this repository.

## Report
The technical report is in report/CASE-M205_Technical_Report - Adeshina Jimoh.pdf.
