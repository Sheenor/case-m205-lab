#!/usr/bin/env python3
"""Investigate synthetic audit events and create a triage worksheet."""
import csv,json,argparse,pathlib,collections

def run(events):
 rows=[]
 for e in events:
  suspicious=e['severity'] in ('high','critical')
  rows.append({'timestamp':e['timestamp'],'domain':e['domain'],'actor':e['actor'],'event':e['action'],'asset':e['asset'],'severity':e['severity'],'requires_review':suspicious,'analysis':'ANALYST_TO_COMPLETE','containment_simulated':'NONE'})
 return rows

def main():
 p=argparse.ArgumentParser();p.add_argument('--out',default='output/event_triage.csv');a=p.parse_args()
 events=[json.loads(x) for x in pathlib.Path('data/cloud_audit_events.jsonl').read_text().splitlines() if x.strip()];r=run(events)
 pathlib.Path(a.out).parent.mkdir(parents=True,exist_ok=True)
 with open(a.out,'w',newline='') as f:w=csv.DictWriter(f,fieldnames=list(r[0]));w.writeheader();w.writerows(r)
 print('Examined',len(events),'synthetic events;',sum(x['requires_review'] for x in r),'flagged for analyst review. Output:',a.out)
if __name__=='__main__':main()
