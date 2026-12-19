#!/usr/bin/env python3
"""Offline, non-invasive cloud/AI configuration auditor. Does not change a cloud account."""
import argparse,json,csv,pathlib
CHECKS=[
('ID-01','High','identity.admin_mfa',True,'Require MFA for privileged users','MCSB Identity / AWS IAM'),
('ID-02','High','identity.static_workload_keys',False,'Use short-lived workload identity','MCSB Identity / AWS IAM'),
('ID-03','High','identity.analyst_permissions',None,'Analyst should not have write or identity admin','Least privilege'),
('ID-04','High','identity.workload_permissions',None,'Workload should not have write or identity admin','Least privilege'),
('NET-01','High','network.admin_ssh_cidr',None,'Constrain administration to approved private subnet','AWS Security Pillar'),
('NET-02','High','network.ai_endpoint_public',False,'Keep demonstration AI endpoint private','Network segmentation'),
('NET-03','Medium','network.require_tls',True,'Require TLS in actual cloud deployment','Encryption in transit'),
('DATA-01','High','data.bucket_public_read',False,'Block public read for training storage','S3 Block Public Access'),
('DATA-02','High','data.encryption_at_rest',True,'Require platform encryption at rest','Data protection'),
('DATA-03','Medium','data.audit_object_access',True,'Log access to protected objects','Audit accountability'),
('AI-01','High','ai.approved_models_only',True,'Allow only reviewed models','MCSB AI security'),
('AI-02','High','ai.input_guard_enabled',True,'Screen untrusted input at boundaries','OWASP GenAI'),
('AI-03','High','ai.tool_access','restricted','Restrict agent tool privileges','MCSB AI security'),
('AI-04','High','ai.sensitive_prompt_logging',False,'Minimise sensitive prompt retention','Privacy and logging'),
('AI-05','High','ai.retrieval_scope','approved_only','Use access-filtered retrieval','AI data access'),
('OPS-01','Medium','operations.audit_enabled',True,'Enable audit trails','MCSB Logging'),
('OPS-02','Medium','operations.security_alerts_enabled',True,'Configure detection alerts','MCSB Logging'),
('OPS-03','High','operations.tested_rollback_plan',True,'Validate recovery and rollback','Incident response')]

def dot(c,path):
 for part in path.split('.'):c=c[part]
 return c

def run(c):
 result=[]
 for cid,sev,path,expected,remedy,framework in CHECKS:
  actual=dot(c,path)
  if cid in ('ID-03','ID-04'):passcheck=actual==['storage:read']
  elif cid=='NET-01':passcheck=actual in ('192.168.56.0/24','10.0.0.0/24','172.16.0.0/16')
  else:passcheck=actual==expected
  result.append({'control_id':cid,'severity':sev,'status':'PASS' if passcheck else 'FAIL','current_value':str(actual),'recommended_control':remedy,'control_reference':framework})
 return result

def main():
 ap=argparse.ArgumentParser();ap.add_argument('--config',default='config/student_controls.json');ap.add_argument('--out',default='output/cloud_control_audit.csv');a=ap.parse_args()
 c=json.loads(pathlib.Path(a.config).read_text());r=run(c);pathlib.Path(a.out).parent.mkdir(parents=True,exist_ok=True)
 with open(a.out,'w',newline='') as f:
  w=csv.DictWriter(f,fieldnames=list(r[0]));w.writeheader();w.writerows(r)
 print('Cloud/AI posture:',sum(x['status']=='FAIL' for x in r),'findings across',len(r),'controls; evidence:',a.out)
 for x in r:
  if x['status']=='FAIL':print(x['control_id'],x['severity'],x['recommended_control'])
if __name__=='__main__':main()
