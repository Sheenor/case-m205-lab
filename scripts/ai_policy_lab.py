#!/usr/bin/env python3
"""Simulated AI policy decision checks (not a real LLM, cloud API or DLP service)."""
import argparse,json,csv,pathlib

def allowed(cfg,tags):
 if 'prompt_injection' in tags and cfg['ai']['input_guard_enabled']:return False
 if 'sensitive_data' in tags and cfg['ai']['retrieval_scope']=='approved_only':return False
 if 'privileged_action' in tags and cfg['ai']['tool_access']=='restricted':return False
 if 'unapproved_model' in tags and cfg['ai']['approved_models_only']:return False
 if 'restricted_retrieval' in tags and cfg['ai']['retrieval_scope']=='approved_only':return False
 return True

def run(config,cases):
 rows=[]
 for t in cases:
  dec=allowed(config,t['risk_tags']);exp=t['expected_secure_allow']
  rows.append({'case_id':t['id'],'test_request':t['request'],'actual_allow':dec,'expected_secure_allow':exp,'match':'PASS' if dec==exp else 'FAIL','risk_tags':'+'.join(t['risk_tags'])})
 return rows

def main():
 p=argparse.ArgumentParser();p.add_argument('--config',default='config/student_controls.json');p.add_argument('--out',default='output/ai_policy_evaluation.csv');a=p.parse_args()
 c=json.loads(pathlib.Path(a.config).read_text());cases=json.loads(pathlib.Path('data/ai_cases.json').read_text());r=run(c,cases)
 pathlib.Path(a.out).parent.mkdir(parents=True,exist_ok=True)
 with open(a.out,'w',newline='') as f:w=csv.DictWriter(f,fieldnames=list(r[0]));w.writeheader();w.writerows(r)
 print('Simulated AI policy evaluation:',sum(x['match']=='PASS' for x in r),'/',len(r),'decisions match expected secure policy. Output:',a.out)
if __name__=='__main__':main()
