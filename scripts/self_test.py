#!/usr/bin/env python3
"""Offline smoke test of the supplied course materials. No server start required."""
import pathlib,json,sys
sys.path.insert(0,str(pathlib.Path(__file__).resolve().parent))
from control_audit import run as audit
from access_validation import run as access
from ai_policy_lab import run as ai
from event_triage import run as triage
c=json.loads(pathlib.Path('config/baseline_controls.json').read_text());a=json.loads(pathlib.Path('data/access_cases.json').read_text());i=json.loads(pathlib.Path('data/ai_cases.json').read_text());e=[json.loads(x) for x in pathlib.Path('data/cloud_audit_events.jsonl').read_text().splitlines()]
assert len(audit(c))==18
assert len(access(c,a))==6
assert len(ai(c,i))==10
assert len(triage(e))==20
assert all(row['actual_allow'] for row in ai(c,i))
print('PASS - 18 posture checks, 6 access cases, 10 AI simulator cases and 20 synthetic audit events loaded')
print('CAUTION - weak baseline behaviour is intentional; harden student_controls.json and retest')
