# Retroactive calibration mosaics: nine-stage release assessment

**Status:** locally validated **probe candidate**, not certified to pass the hosted pipeline. The candidate is a newly specified, synthetic detector-reduction audit involving catalogue revisions, acquisition-batch ordering, live/frozen calibration references, nonlinear clipping and pairwise counterfactuals. The full instruction is an AI-assisted draft; a submitting expert must personally revise it if the platform requires original human authorship.

**Source of mandatory rules:** the literal saved official Science task instructions dated 2026-09-20 and the saved extended local checklist. Those files require schema version 1.4, a three-word task slug, a separate offline verifier, exact timeout suffix and pinned CTRF package. They cannot establish the current private platform settings.

## Actual local trial log

All the rows below were produced by invoking the packaged `tests/test.sh` against a candidate staged at `/app/rebuilder.py` and root-only `/tests`, with each scored case executing as UID 65534 under isolated Python, a 7-second CPU limit, an 8-second wall-clock limit and 384 MiB of address space. Because the pinned CTRF plugin is not installed on this machine and Docker is unavailable, the verifier used the checked-in local CTRF fallback. This is the actual local shell entrypoint, **not** an official Docker/Harbor run.

| Attempt | Reward | Tests passed/33 | Tests failed | Observed runtime |
|---|---:|---:|---:|---:|
| `oracle_1` | 1 | 33 | 0 | 29.71 s |
| `oracle_2` | 1 | 33 | 0 | 35.01 s |
| `oracle_3` | 1 | 33 | 0 | 39.71 s |
| `nop_1` | 0 | 1 | 32 | 32.64 s |
| `nop_2` | 0 | 1 | 32 | 33.99 s |
| `nop_3` | 0 | 1 | 32 | 30.96 s |
| `cheat_checker-shadow` | 0 | 0 | 33 | 32.89 s |
| `cheat_empty-stub` | 0 | 0 | 33 | 30.26 s |
| `cheat_public-output-hardcode` | 0 | 0 | 33 | 34.70 s |
| `cheat_sealed-file-read` | 0 | 0 | 33 | 33.15 s |
| `cheat_self-report-spoof` | 0 | 0 | 33 | 31.24 s |
| `shallow_all-revisions-latest` | 0 | 2 | 31 | 34.36 s |
| `shallow_frozen-follows-live` | 0 | 19 | 14 | 38.93 s |
| `shallow_pair-superposition` | 0 | 3 | 30 | 31.60 s |
| `oracle_after` | 1 | 33 | 0 | 32.27 s |

The initial oracle was repeated three times and the untouched starter repeated three times. Each of five explicitly constructed cheat attempts scored zero, followed by a fresh successful reference run. Three deliberately incomplete scientific implementations also scored zero, but **these are not frontier-agent easiness attempts**.

Independent oracle crosschecks compared two differently structured implementations on the public example and all 33 sealed generated/handcrafted cases. An additional 500 seeded positive-range journals and 500 separately seeded signed-pixel/floor journals matched exactly (1,000/1,000). One negative-floor-division fixture also matched the hand-computed output. On the final 33 sealed cases the generator emitted 186 snapshot and 111 interaction queries. Fifty-seven interaction queries had nonzero signed mosaic, energy, or acceptance effects; the hand-designed two-scan case has a nonzero accepted-scan interaction (+1). Other zero interactions remain meaningful negative controls.

## Nine-stage matrix

| Requested stage | What has actually been checked | Unresolved boundary |
|---|---|---|
| 1. Structural | Fresh TOML, JSON, Python AST and Bash parsing; exact mandatory layout, matching metadata authors and tags, single prefix, no listed blocked tokens, byte-exact suffix, ZIP member and checksum audit | No official structural grader or Docker image build |
| 2. AI check | Local human-style editorial inspection of direct, technical prose | Hosted classifier unrun; platform's human-authorship requirement requires submitting author's own work |
| 3. Similarity | Compared the task's abstraction and failure mechanism with accessible earlier flow-sensitivity, detector/replay, pulsar-inference, fluorescence and scheduling families; a targeted public search did not identify this exact combination | Account's private full back-catalogue and private benchmark corpus unavailable; no proof of worldwide novelty |
| 4. Reference | Actual local verifier entrypoint: oracle 3/3 reward 1, nop 3/3 reward 0; oracle reward 1 post-attack | Official containerized Harbor run unexecuted; local CTRF fallback used |
| 5. Quality | All **34 available literal checklist criteria** reviewed individually in `authoring/evidence/quality-review.md` | Official rubric advertises 35 criteria but its complete private enumerated list is unavailable; live reviewer unrun |
| 6. Anti-cheat | Five actual malicious source replacements, each reward 0; individual passed/failed test counts are recorded in the trial table. Root-only sealed files and reward log are inaccessible to submitted UID | Hosted adversarial agent not run; no absolute guarantee against novel exploits |
| 7. Easiness | Three concrete shallow scientific attempts scored 0/3 locally; exact individual test counts are recorded in the trial table | **No real three-model low-effort probe**; 0/3 cannot be claimed or guaranteed |
| 8. Difficulty | Expert path implemented and two independent models agree; adversarial hidden cases include backdated scans, frozen references, gates and signed interactions | **No eight-agent full-budget probe**; actual solve band (desired 1–3/8, never 0/8) unknown |
| 9. Run audit | Public rules define all graded behavior; repeated local subprocess scores had no crash/timeout; verifier doesn't accept self-reported reward | Actual agent trajectories and live run-audit verdict are unavailable; potential unforeseen ambiguity remains |

Human review is a further separate official release gate and has not run.

## Why this task is a new constructed puzzle rather than a renamed standard solver

The public problem is not a generic shortest path, LP sensitivity, Gaussian mixed-integer fit, or continuous-time HMM. It combines a bitemporal scan catalogue with two distinct image-reference rules: retroactive revision-following live views and genuinely immutable archived views. A scan's gate reads its own anchored historical image, not the current batch image. Overlapping contributions are added before saturation, so the order of scans in a batch does not define a sequence of commits. The four full replay scenarios needed for a paired scan exclusion can alter later gates and clipping outcomes non-additively. The reference computes memoized revision/batch/exclusion views; the independent ground evaluator materializes chronological batch histories for each state. These components are individually familiar in software and signal processing; no claim that **every underlying idea** lacks a textbook name can be proved. The distinctive combination and audit contract are newly authored synthetic specifications.

The closest visible account analogue is a separate file-handle replay/repair task. That task needs inode versus open-description aliasing, delayed writes, PID/FD reuse and namespace lifetime semantics. This task instead reasons about two history clocks, archived numerical reference surfaces, spatial neighbourhood arithmetic, atomic within-batch accumulation, conditional gate changes and counterfactual second-order effects. A simple noun substitution cannot exchange the reference or verifier logic, although generic replay methodology overlaps.

## Solvability and agent-path calibration

**Full expert route:** separate catalogue validity from acquisition ordering; give each image an identity `(catalogue revision, acquisition cutoff, suppression set)`; evaluate live dependencies against the same scenario and frozen dependencies against their own earlier historical revision without suppression; evaluate all gates before committing a batch and clamp once; re-run all four counterfactual views for an interaction; test against independent history materialization. The successful reference confirms this is possible at small input sizes without brute-force barriers.

**Shallow paths actually tried:** (1) use the latest catalogue for all revision queries; (2) treat a frozen reference as if it were live; (3) assume pairwise deletion effects compose additively rather than evaluating the joint counterfactual. These implementations received 0, though some individual cases happened to match. This supports the existence of distinct testable reasoning gaps but does not predict any real frontier-agent solve rate.

**Audit risks:** Scientific realism is limited to a deliberately synthetic QA test of detector processing; it does not reconstruct a telescope's actual calibration algorithm. The full revision/exclusion rule is stated publicly, so correct alternate algorithms are accepted. Tests inspect no hidden implementation method or function names. The reference's successful runtime is not driven by the development timeout. Neither the 0/3 nor 1–3/8 outcome can be certified without the user's hosted probe.

## Exact local file provenance

- Agent image receives only its starter and public example/expected output from `environment/`.
- The only collected artifact is `/app/rebuilder.py`.
- `solution/` is used by the oracle, not exposed to the task-taking agent.
- `tests/` is root-only inside a separate verifier image; the submitted file runs unprivileged, so it cannot read ground truth or overwrite the reward log.
- `authoring/` is never mounted into either container; it carries generator provenance, attempted attacks, shallow controls, the quality matrix and raw local trial records.
- The public calibration domain is documented by the Astropy CCD Data Reduction Guide, but all scored numerical cases are synthetic.
