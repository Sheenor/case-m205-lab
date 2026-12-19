#!/usr/bin/env python3
"""Records a simulated recovery decision. Does not change a VM, cloud resource or user account."""
import argparse,json,pathlib,datetime

def main():
 p=argparse.ArgumentParser();p.add_argument('--incident',required=True);p.add_argument('--reason',required=True);p.add_argument('--approved-by',required=True);p.add_argument('--out',default='output/rollback_record.json');a=p.parse_args()
 entry={'incident_id':a.incident,'reason':a.reason,'approved_by':a.approved_by,'decision':'simulate_revert_to_last_approved_model_and_policy','timestamp_utc':datetime.datetime.now(datetime.timezone.utc).isoformat(),'actual_cloud_resources_changed':False,'requires_manual_verification':True}
 pathlib.Path(a.out).parent.mkdir(parents=True,exist_ok=True);pathlib.Path(a.out).write_text(json.dumps(entry,indent=2)+'\n');print('Simulation only - no resources changed. Record:',a.out)
if __name__=='__main__':main()
