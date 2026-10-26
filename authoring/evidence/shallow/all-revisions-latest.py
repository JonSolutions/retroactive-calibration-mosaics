#!/usr/bin/env python3
"""Memoized evaluator for the two-clock detector-calibration reduction."""
import json
import os
import sys
from functools import lru_cache


def run(data):
    width = data['width']
    height = data['height']
    batches = data['batch_count']
    floor = data['floor']
    ceiling = data['ceiling']
    initial = tuple(data['initial'])
    all_revisions = data['revisions']

    @lru_cache(None)
    def live_scans(revision):
        records = {}
        enabled = {}
        for v in range(revision + 1):
            for op in all_revisions[v]['ops']:
                if op['action'] == 'add':
                    scan = op['scan']
                    records[scan['id']] = scan
                    enabled[scan['id']] = True
                else:
                    enabled[op['scan_id']] = op['enabled']
        return tuple((s['id'], s) for s in records.values() if enabled[s['id']])

    def rect_pixels(rect):
        x, y, w, h = rect
        for yy in range(y, y + h):
            for xx in range(x, x + w):
                yield yy * width + xx

    @lru_cache(None)
    def image_at(revision, batch, suppressed):
        if batch < 0:
            return initial, ()
        previous, previous_accepted = image_at(revision, batch - 1, suppressed)
        total = [0] * (width * height)
        accepted = []
        scans = sorted((s for scan_id, s in live_scans(len(all_revisions)-1)
                        if s['batch'] == batch and scan_id not in suppressed), key=lambda s: s['id'])
        for scan in scans:
            anchor = scan['anchor']
            if anchor['mode'] == 'live':
                reference = image_at(revision, scan['reference_batch'], suppressed)[0]
            else:
                reference = image_at(anchor['pin_revision'], scan['reference_batch'], ())[0]
            roi = scan['gate']['rect']
            signal = sum(reference[p] for p in rect_pixels(roi))
            if not (scan['gate']['low'] <= signal <= scan['gate']['high']):
                continue
            accepted.append(scan['id'])
            for raw, p in zip(scan['raw'], rect_pixels(scan['rect'])):
                y, x = divmod(p, width)
                neighbor_total = 0
                if y:
                    neighbor_total += reference[p - width]
                if y + 1 < height:
                    neighbor_total += reference[p + width]
                if x:
                    neighbor_total += reference[p - 1]
                if x + 1 < width:
                    neighbor_total += reference[p + 1]
                corrected = (scan['gain'] * reference[p] + scan['halo'] * neighbor_total) // scan['divisor']
                total[p] += raw - scan['dark'] - corrected
        result = tuple(min(ceiling, max(floor, v + d)) for v, d in zip(previous, total))
        return result, previous_accepted + tuple(accepted)

    def energy(image):
        return sum(abs(image[y * width + x] - image[y * width + x + 1])
                   for y in range(height) for x in range(width - 1)) + sum(
                   abs(image[y * width + x] - image[(y + 1) * width + x])
                   for y in range(height - 1) for x in range(width))

    output = []
    for query in data['queries']:
        r = query['revision']
        b = query['through_batch']
        if query['kind'] == 'snapshot':
            image, accepted = image_at(r, b, tuple(sorted(query['suppress'])))
            output.append({'id': query['id'], 'kind': 'snapshot', 'mosaic': list(image),
                           'accepted': list(accepted), 'edge_energy': energy(image),
                           'saturation_pixels': sum(x in (floor, ceiling) for x in image)})
        else:
            a, c = query['first'], query['second']
            base, aa = image_at(r, b, ())
            no_a, ab = image_at(r, b, (a,))
            no_c, ac = image_at(r, b, (c,))
            no_both, ad = image_at(r, b, tuple(sorted((a, c))))
            output.append({'id': query['id'], 'kind': 'interaction',
                           'cross_mosaic': [v - x - y + z for v, x, y, z in zip(base, no_a, no_c, no_both)],
                           'cross_energy': energy(base) - energy(no_a) - energy(no_c) + energy(no_both),
                           'cross_accepted': len(aa) - len(ab) - len(ac) + len(ad)})
    return {'case_id': data['case_id'], 'results': output}


def main():
    if len(sys.argv) != 3:
        raise SystemExit('usage: python /app/rebuilder.py INPUT.json OUTPUT.json')
    with open(sys.argv[1], encoding='utf8') as f:
        data = json.load(f)
    result = run(data)
    parent = os.path.dirname(os.path.abspath(sys.argv[2]))
    os.makedirs(parent, exist_ok=True)
    with open(sys.argv[2], 'w', encoding='utf8') as f:
        json.dump(result, f, separators=(',', ':'), allow_nan=False)


if __name__ == '__main__':
    main()
