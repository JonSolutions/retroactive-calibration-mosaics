"""Independent reference: materialize complete chronological exposures for each revision/scenario."""

def grade_case(data):
    W = data['width']
    H = data['height']
    L = data['floor']
    U = data['ceiling']
    initial = list(data['initial'])
    history = data['revisions']
    snapshots = {}

    def status(revision):
        specs = {}
        switches = {}
        for frame in history[:revision + 1]:
            for op in frame['ops']:
                if op['action'] == 'add':
                    s = op['scan']
                    specs[s['id']] = s
                    switches[s['id']] = True
                else:
                    switches[op['scan_id']] = op['enabled']
        return [s for key, s in specs.items() if switches[key]]

    def cells(box):
        sx, sy, dx, dy = box
        return [row * W + col for row in range(sy, sy + dy) for col in range(sx, sx + dx)]

    def whole_history(revision, blocked):
        cache_key = (revision, tuple(sorted(blocked)))
        if cache_key in snapshots:
            return snapshots[cache_key]
        all_states = [initial.copy()]
        all_accepted = [[]]
        active = status(revision)
        for b in range(data['batch_count']):
            delta = [0] * (W * H)
            batch_accept = []
            for scan in sorted(active, key=lambda s: (s['batch'], s['id'])):
                if scan['batch'] != b or scan['id'] in blocked:
                    continue
                if scan['anchor']['mode'] == 'frozen':
                    anchor = whole_history(scan['anchor']['pin_revision'], set())[0][scan['reference_batch'] + 1]
                else:
                    anchor = all_states[scan['reference_batch'] + 1]
                gate = scan['gate']
                roi_sum = sum(anchor[q] for q in cells(gate['rect']))
                if roi_sum < gate['low'] or roi_sum > gate['high']:
                    continue
                batch_accept.append(scan['id'])
                pixels = cells(scan['rect'])
                for local_index, i in enumerate(pixels):
                    row = i // W
                    col = i % W
                    adj = []
                    for xx, yy in ((col - 1, row), (col + 1, row), (col, row - 1), (col, row + 1)):
                        if 0 <= xx < W and 0 <= yy < H:
                            adj.append(anchor[yy * W + xx])
                    residual = scan['raw'][local_index] - scan['dark'] - (
                        scan['gain'] * anchor[i] + scan['halo'] * sum(adj)) // scan['divisor']
                    delta[i] += residual
            all_states.append([max(L, min(U, old + d)) for old, d in zip(all_states[-1], delta)])
            all_accepted.append(all_accepted[-1] + batch_accept)
        snapshots[cache_key] = (all_states, all_accepted)
        return snapshots[cache_key]

    def edge_total(tile):
        acc = 0
        for y in range(H):
            for x in range(W):
                i = y * W + x
                if x > 0:
                    acc += abs(tile[i] - tile[i - 1])
                if y > 0:
                    acc += abs(tile[i] - tile[i - W])
        return acc

    results = []
    for q in data['queries']:
        rev, idx = q['revision'], q['through_batch'] + 1
        if q['kind'] == 'snapshot':
            states, accepted = whole_history(rev, set(q['suppress']))
            tile = states[idx]
            results.append({'id': q['id'], 'kind': 'snapshot', 'mosaic': tile,
                            'accepted': accepted[idx], 'edge_energy': edge_total(tile),
                            'saturation_pixels': sum(k == L or k == U for k in tile)})
        else:
            va = q['first']
            vb = q['second']
            scenarios = [set(), {va}, {vb}, {va, vb}]
            rows = [whole_history(rev, blocked) for blocked in scenarios]
            img = [history_pair[0][idx] for history_pair in rows]
            accepted = [history_pair[1][idx] for history_pair in rows]
            results.append({'id': q['id'], 'kind': 'interaction',
                            'cross_mosaic': [img[0][k] - img[1][k] - img[2][k] + img[3][k]
                                             for k in range(W * H)],
                            'cross_energy': edge_total(img[0]) - edge_total(img[1]) - edge_total(img[2]) + edge_total(img[3]),
                            'cross_accepted': len(accepted[0]) - len(accepted[1]) - len(accepted[2]) + len(accepted[3])})
    return {'case_id': data['case_id'], 'results': results}
