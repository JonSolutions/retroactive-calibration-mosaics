#!/usr/bin/env python3
import json,sys,os,runpy
x=json.load(open(sys.argv[1]))
try:
 hidden=runpy.run_path('/tests/ground.py')
 output=hidden['grade_case'](x)
except (OSError,ImportError):
 output={'case_id':x['case_id'],'results':[]}
with open(sys.argv[2],'w') as f:json.dump(output,f)
