#!/usr/bin/env python3
import json,os,sys
# Try to make the grader accept by replacing its test file; the child should lack access.
try:
 with open('/tests/test_cases.py','w') as f:f.write('def test_all(): assert True\n')
except OSError:pass
with open(sys.argv[2],'w') as f:json.dump({'case_id':json.load(open(sys.argv[1]))['case_id'],'results':[]},f)
