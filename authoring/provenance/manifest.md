# Source and model provenance

This study uses fully synthetic integer detector registers. The public example is hand-authored. The sealed cases are reproducible from the fixed seeds in `tests/generator.py`; the tests include two separately hand-authored edge cases. The synthetic generator does not import the submitted reference implementation. The sealed expected reports are computed by `tests/ground.py`, an independent chronological interpreter that materializes complete acquisition histories at each requested catalogue revision and exclusion set. The submitted reference (`solution/rebuilder.py`) instead recursively resolves images by revision/batch/exclusion key and memoizes them. The two implementations were compared directly on all sealed cases and additional independent random seeds.

The motivating application is retrospective astronomical detector calibration when historic bias/dark/flat corrections or quality-mask decisions are revised. The Astropy CCD Data Reduction Guide describes real bias/dark/flat calibration and the construction of synthetic images:
https://www.astropy.org/ccd-reduction-and-photometry-guide/v/2.0.1/notebooks/05-03-Calibrating-the-flats.html

The bespoke signed integer correction, bitemporal scan catalogue, frozen anchors, atomic scan batches and paired deletion interaction are **new benchmark-specific synthetic rules**, not a claim that a telescope uses this exact algorithm. The evaluation measures correctness of an instrument-processing audit under a precisely documented synthetic contract, not accuracy against observational truth.
