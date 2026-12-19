#!/usr/bin/env python3
"""HTTP training service bound only to loopback. Use SSH port forwarding to reach it."""
from http.server import BaseHTTPRequestHandler,HTTPServer
from urllib.parse import urlparse,parse_qs
from pathlib import Path
import argparse,json,sys
sys.path.insert(0,str(Path(__file__).resolve().parent))
from ai_policy_lab import allowed

class LabHandler(BaseHTTPRequestHandler):
 def do_GET(self):
  url=urlparse(self.path)
  if url.path=='/health':payload={'status':'ok','service':'ICDFA CASE-M205 local training simulator','not_a_real_ai_model':True}
  elif url.path=='/evaluate':
   qs=parse_qs(url.query);id=qs.get('case',[''])[0]
   cases=json.loads(Path('data/ai_cases.json').read_text());matching=[c for c in cases if c['id']==id]
   if not matching:self.send_error(404,'Unknown case ID');return
   case=matching[0];decision=allowed(self.server.controls,case['risk_tags'])
   payload={'case_id':id,'allowed':decision,'policy_mode':'student_configured','simulation_only':True}
  else:self.send_error(404,'Unknown endpoint');return
  body=json.dumps(payload,indent=2).encode();self.send_response(200);self.send_header('Content-Type','application/json');self.send_header('Content-Length',str(len(body)));self.end_headers();self.wfile.write(body)

def main():
 p=argparse.ArgumentParser();p.add_argument('--config',default='config/student_controls.json');p.add_argument('--port',type=int,default=8845);a=p.parse_args()
 http=HTTPServer(('127.0.0.1',a.port),LabHandler);http.controls=json.loads(Path(a.config).read_text())
 print('ICDFA training simulator serving only http://127.0.0.1:%s' % a.port,flush=True)
 http.serve_forever()
if __name__=='__main__':main()
