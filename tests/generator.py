"""Sealed, seeded synthetic detector-reduction journals. Does not import the reference solution."""
import random


def build(seed, long_case=False):
    rng = random.Random(seed)
    W = rng.randrange(3, 7) if not long_case else 7
    H = rng.randrange(3, 7) if not long_case else 7
    B = rng.randrange(4, 9) if not long_case else 10
    R = rng.randrange(3, 8) if not long_case else 10
    floor, cap = 0, rng.randrange(125, 221)
    initial = [rng.randrange(8, min(95, cap + 1)) for _ in range(W * H)]
    revisions = []
    scan_metadata = []

    def random_rect():
        w = rng.randint(1, min(W, 3))
        h = rng.randint(1, min(H, 3))
        return [rng.randrange(W - w + 1), rng.randrange(H - h + 1), w, h]

    def sample_gate(rect):
        x, y, w, h = rect
        nominal = sum(initial[yy * W + xx] for yy in range(y, y + h) for xx in range(x, x + w))
        mode = rng.randrange(6)
        if mode == 0:
            return {'rect': rect, 'low': -100000, 'high': 100000}
        if mode == 1:
            return {'rect': rect, 'low': nominal - 1, 'high': nominal + 1}
        if mode == 2:
            return {'rect': rect, 'low': nominal + rng.randint(1, 25), 'high': nominal + rng.randint(35, 95)}
        return {'rect': rect, 'low': nominal - rng.randint(20, 100), 'high': nominal + rng.randint(20, 100)}

    next_id = 0
    for rev in range(R):
        ops = []
        if rev > 0:
            existing = [sid for sid, cr in scan_metadata if cr < rev]
            rng.shuffle(existing)
            for sid in existing[:rng.randint(0, min(4, len(existing)))]:
                ops.append({'action': 'set', 'scan_id': sid, 'enabled': bool(rng.randrange(2))})
        count = rng.randint(6, 9) if rev == 0 else rng.randint(2, 5)
        if long_case:
            # Keep the stress case at or below the publicly stated 75-scan cap.
            count = min(count + 4, max(0, 75 - next_id))
        for _ in range(count):
            batch = rng.randrange(B)
            rect = random_rect()
            gate_rect = random_rect()
            anchor = {'mode': 'live'}
            if rev > 0 and rng.randrange(3) != 0:
                anchor = {'mode': 'frozen', 'pin_revision': rng.randrange(rev)}
            sid = f'scan_{next_id:03d}'
            scan = {'id': sid, 'batch': batch, 'reference_batch': rng.randrange(-1, batch) if batch else -1,
                    'anchor': anchor, 'rect': rect, 'raw': [rng.randrange(-85, 155) for _ in range(rect[2] * rect[3])],
                    'dark': rng.randint(0, 35), 'gain': rng.randint(0, 4), 'halo': rng.randint(0, 4),
                    'divisor': rng.randint(2, 10), 'gate': sample_gate(gate_rect)}
            ops.append({'action': 'add', 'scan': scan})
            scan_metadata.append((sid, rev))
            next_id += 1
        rng.shuffle(ops)
        revisions.append({'ops': ops})
    queries = []
    nq = rng.randint(7, 13) if not long_case else 18
    for idx in range(nq):
        rev = rng.randrange(R)
        batch = rng.randrange(-1, B)
        available = [sid for sid, cr in scan_metadata if cr <= rev]
        rng.shuffle(available)
        if idx % 3 == 0 and len(available) >= 2:
            queries.append({'id': f'q{idx}', 'kind': 'interaction', 'revision': rev,
                            'through_batch': batch, 'first': available[0], 'second': available[1]})
        else:
            queries.append({'id': f'q{idx}', 'kind': 'snapshot', 'revision': rev,
                            'through_batch': batch, 'suppress': sorted(available[:rng.randrange(0, min(4, len(available)) + 1)])})
    return {'case_id': f'seed-{seed}', 'width': W, 'height': H, 'batch_count': B,
            'floor': floor, 'ceiling': cap, 'initial': initial, 'revisions': revisions, 'queries': queries}


def handwritten_cases():
    # The first fixture makes within-batch accumulation visibly different from sequential clipping.
    first = {
        'case_id': 'two-scan-clamp', 'width': 2, 'height': 2, 'batch_count': 2,
        'floor': 0, 'ceiling': 10, 'initial': [5, 8, 6, 7],
        'revisions': [{'ops': []}, {'ops': []}, {'ops': []}],
        'queries': [
            {'id': 'before', 'kind': 'snapshot', 'revision': 1, 'through_batch': -1, 'suppress': []},
            {'id': 'batch', 'kind': 'snapshot', 'revision': 0, 'through_batch': 0, 'suppress': []},
            {'id': 'late', 'kind': 'snapshot', 'revision': 2, 'through_batch': 1, 'suppress': []},
            {'id': 'cross', 'kind': 'interaction', 'revision': 2, 'through_batch': 1,
             'first': 'bright', 'second': 'dim'}]}
    def scan(sid, batch, raw, anchor=None):
        return {'id': sid, 'batch': batch, 'reference_batch': batch - 1,
                'anchor': anchor or {'mode': 'live'}, 'rect': [0, 0, 2, 2], 'raw': raw,
                'dark': 0, 'gain': 0, 'halo': 0, 'divisor': 1,
                'gate': {'rect': [0, 0, 2, 2], 'low': 0, 'high': 999}}
    first['revisions'][0]['ops'] = [
        {'action': 'add', 'scan': scan('bright', 0, [20, 7, 0, 1])},
        {'action': 'add', 'scan': scan('dim', 0, [-17, -9, -8, 5])},
        {'action': 'add', 'scan': scan('later', 1, [3, 3, 3, 3])}]
    # The later exposure passes its gate only if bright and dim both ran.
    # This gives a nonzero acceptance-count interaction, not just a pixel effect.
    first['revisions'][0]['ops'][2]['scan']['gate'] = {
        'rect': [0, 0, 2, 2], 'low': 24, 'high': 24}
    first['revisions'][1]['ops'] = [{'action': 'set', 'scan_id': 'bright', 'enabled': False}]
    first['revisions'][2]['ops'] = [
        {'action': 'set', 'scan_id': 'bright', 'enabled': True},
        {'action': 'add', 'scan': scan('pinned', 1, [2, 2, 2, 2],
                                     {'mode': 'frozen', 'pin_revision': 0})}]
    second = {'case_id': 'empty-journal', 'width': 1, 'height': 1, 'batch_count': 1,
              'floor': 0, 'ceiling': 4, 'initial': [2], 'revisions': [{'ops': []}],
              'queries': [{'id': 'empty', 'kind': 'snapshot', 'revision': 0,
                           'through_batch': 0, 'suppress': []}]}
    return [first, second]


def cases():
    base = handwritten_cases()
    base.extend(build(seed) for seed in (201, 206, 209, 211, 219, 221, 223, 229, 233, 237, 241, 251,
                                         263, 269, 277, 281, 283, 293, 307, 311, 313, 317, 331, 337,
                                         347, 349, 353, 359, 367, 373))
    base.append(build(997, long_case=True))
    return base
