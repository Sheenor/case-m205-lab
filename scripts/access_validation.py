#!/usr/bin/env python3
"""Compare simulated access decisions against a least-privilege requirement."""
import argparse,json,csv,pathlib

def run(c,cases):
 rows=[]
 for item in cases:
  permissions=c['identity'][item['principal']+'_permissions']
  actual=item['action'] in permissions
  expected=item['expected_least_privilege']
  rows.append({'case_id':item['id'],'principal':item['principal'],'action':item['action'],'actual_allow':actual,'expected_secure_allow':expected,'status':'PASS' if actual==expected else 'FAIL'})
 return rows

def main():
 p=argparse.ArgumentParser();p.add_argument('--config',default='config/student_controls.json');p.add_argument('--out',default='output/least_privilege.csv');a=p.parse_args()
 c=json.loads(pathlib.Path(a.config).read_text());cases=json.loads(pathlib.Path('data/access_cases.json').read_text());rows=run(c,cases)
 pathlib.Path(a.out).parent.mkdir(parents=True,exist_ok=True)
 with open(a.out,'w',newline='') as f:w=csv.DictWriter(f,fieldnames=list(rows[0]));w.writeheader();w.writerows(rows)
 print('Access control evaluation:',sum(x['status']=='PASS' for x in rows),'/',len(rows),'cases match secure expectations. Output:',a.out)
if __name__=='__main__':main()
