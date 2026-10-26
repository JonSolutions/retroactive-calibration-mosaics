#!/usr/bin/env python3
"""A first-pass mosaic processor. Historical views and paired exclusions still need work."""
import json
import os
import sys


def reduce(data):
    w = data['width']
    height = data['height']
    result = []
    active = {}
    for revision in data['revisions']:
        for op in revision['ops']:
            if op['action'] == 'add':
                active[op['scan']['id']] = op['scan']
            else:
                if op['enabled']:
                    continue
                active.pop(op['scan_id'], None)
    for query in data['queries']:
        if query['kind'] != 'snapshot':
            result.append({'id': query['id'], 'kind': 'interaction',
                           'cross_mosaic': [0] * (w * height), 'cross_energy': 0,
                           'cross_accepted': 0})
            continue
        tile = list(data['initial'])
        accepted = []
        for batch in range(query['through_batch'] + 1):
            for scan in sorted(active.values(), key=lambda s: (s['batch'], s['id'])):
                if scan['batch'] != batch:
                    continue
                g = scan['gate']
                gx, gy, gw, gh = g['rect']
                signal = sum(tile[y * w + x] for y in range(gy, gy + gh)
                             for x in range(gx, gx + gw))
                if signal < g['low'] or signal > g['high']:
                    continue
                accepted.append(scan['id'])
                sx, sy, sw, sh = scan['rect']
                for k, raw in enumerate(scan['raw']):
                    y, x = sy + k // sw, sx + k % sw
                    idx = y * w + x
                    delta = raw - scan['dark'] - scan['gain'] * tile[idx] // scan['divisor']
                    tile[idx] = min(data['ceiling'], max(data['floor'], tile[idx] + delta))
        edge = sum(abs(tile[y * w + x] - tile[y * w + x - 1]) for y in range(height)
                   for x in range(1, w)) + sum(abs(tile[y * w + x] - tile[(y - 1) * w + x])
                                                for y in range(1, height) for x in range(w))
        result.append({'id': query['id'], 'kind': 'snapshot', 'mosaic': tile,
                       'accepted': accepted, 'edge_energy': edge,
                       'saturation_pixels': sum(v in (data['floor'], data['ceiling']) for v in tile)})
    return {'case_id': data['case_id'], 'results': result}


if __name__ == '__main__':
    with open(sys.argv[1], encoding='utf8') as f:
        data = json.load(f)
    output = reduce(data)
    os.makedirs(os.path.dirname(os.path.abspath(sys.argv[2])), exist_ok=True)
    with open(sys.argv[2], 'w', encoding='utf8') as f:
        json.dump(output, f)
