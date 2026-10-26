## Difficulty

This is an intentionally constructed **scientific-software calibration audit**, not a textbook reconstruction exercise or an astronomical measurement. A scan has two independent positions (catalogue revision and acquisition batch). A late revision can backdate a scan; some reference products track the revised history, while other products are pinned to an older revision. All scans within one acquisition batch read earlier images before their integer contributions are accumulated and clipped once. A counterfactual withdrawal can change later gate decisions, giving non-additive pairwise effects. Those interacting requirements cannot be repaired by changing a single loop or running a conventional off-the-shelf image-calibration routine.

A focused research-software expert is expected to reason through revision/batch dependencies, implement exact integer reduction, test suppression propagation and historical pins, and validate all observable outputs. The intended failure mechanism is confusion between **live retroactive recalculation and immutable archived calibration references**, amplified by within-batch saturation and eligibility gates. No short timeout or inaccessible reference material is needed.

Astronomical CCD bias/dark/flat reduction is the background workflow, but this specific bitemporal audit contract and integer correction formula are newly specified synthetic benchmark rules, not a claim about a particular telescope: https://www.astropy.org/ccd-reduction-and-photometry-guide/v/2.0.1/notebooks/05-03-Calibrating-the-flats.html

## Reference solution

`solution/rebuilder.py` evaluates individual revision/batch/exclusion images lazily and memoizes the resulting mosaic and accepted-scan history. Frozen anchors recursively refer to earlier catalogue revisions without the current counterfactual suppression. Live anchors recurse to earlier acquisition batches of the current queried revision and suppression. The full recomputation uses exact Python integers and builds all four counterfactual views for an interaction. The method is an expert route, not a required algorithm.

## Verification

`tests/generator.py` creates deterministic synthetic journals and two explicit edge cases. `tests/ground.py` is an independently written chronological reduction evaluator; it does not import the reference solution. The verifier compares complete JSON results, checks exact shape, runs the agent's collected file in a new unprivileged process on each case and keeps the expected evaluator and generation seeds sealed from that process. The verifier's Dockerfile pins `pytest==8.4.1` and `pytest-json-ctrf==0.3.5`. `tests/test.sh` emits a binary reward and a CTRF report even on failures.

This package is a **local probe candidate**, not evidence that the hosted easiness, difficulty, run-audit, private similarity or AI-authorship gates have passed. The submitting author must personally revise the instruction where the platform requires human-written task text.
