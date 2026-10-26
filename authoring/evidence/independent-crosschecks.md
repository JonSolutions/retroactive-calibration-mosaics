# Independent model comparisons and arithmetic regression

All statements below describe actual local executions of `solution/rebuilder.py` and `tests/ground.py`, which are separately written algorithms. These checks do not substitute for a hosted agent probe.

- Final sealed suite: 33 cases, all 33 outputs exactly identical; maximum 73 scans, ten revisions, ten batches and 18 queries. The cases produce 186 snapshots and 111 paired-exclusion interactions. Fifty-seven interactions have a nonzero mosaic, energy or acceptance component.
- The explicit two-scan fixture exercises noncommutative saturation and a later gate requiring both contributing scans. Its signed interaction in accepted-scan counts equals +1. Removing either contributing scan prevents the later scan's admission.
- Extra synthetic journals: seeds 100000 through 100499, exact agreement in 500/500 comparisons.
- Signed detector stress: 500 further comparisons using cases generated from seeds 700 through 1199 with detector floor -100, ceiling 140, and pixel `i` initialized by Python `random.Random(seed*100+i).randrange(-85,100)`. The algorithms agreed on all 500.
- Hand-computed negative floor-division regression: one 2x1 detector begins at `[-3,-2]`; a scan uses gain 1, neighbour weight 1 and divisor 2. The integer numerator at pixel zero is -5; mathematical floor of -5/2 is -3, yielding accepted output `[0,-2]`, edge energy 2 and zero saturation. Both algorithms returned the exact hand-computed result.

The sealed corpus is deterministic and the additional independent comparisons do not import or execute the verifier's grader. The tested code uses exact Python integer arithmetic; there is no tolerance-dependent acceptance threshold.
