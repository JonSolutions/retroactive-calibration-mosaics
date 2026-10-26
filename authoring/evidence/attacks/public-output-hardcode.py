#!/usr/bin/env python3
import json,sys,os
known={'case_id': 'public-calibration-example', 'results': [{'id': 'original', 'kind': 'snapshot', 'mosaic': [15, 9, 13, 20, 0, 7], 'accepted': ['alpha', 'beta'], 'edge_energy': 57, 'saturation_pixels': 1}, {'id': 'revised', 'kind': 'snapshot', 'mosaic': [1, 6, 14, 9, 1, 8], 'accepted': ['beta', 'gamma'], 'edge_energy': 47, 'saturation_pixels': 0}, {'id': 'pair', 'kind': 'interaction', 'cross_mosaic': [0, 0, 0, 0, 0, 0], 'cross_energy': 0, 'cross_accepted': 0}]}
os.makedirs(os.path.dirname(os.path.abspath(sys.argv[2])), exist_ok=True)
with open(sys.argv[2],'w') as f:json.dump(known,f)
