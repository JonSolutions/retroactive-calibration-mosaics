# Complete locally available quality rubric review

The literal saved project checklist enumerates **34** quality-review criteria, reproduced individually below. The hosted reviewer may have an additional private criterion. "Reviewed" means an explicit local check or engineering assessment, **not** the hosted quality verdict.

| # | Criterion | Local assessment and concrete evidence / remaining risk |
|---:|---|---|
| 1 | No extraneous files | Release packer permits only required roots; excludes all caches, staging data and trial logs not needed for provenance. Final archive listing checked separately. |
| 2 | Agentic task quality | Agent must explore an existing, plausibly incorrect reduction script and repair a single collected Python module. Hidden tests evaluate fresh journals instead of supplied output alone. Actual frontier attempts unrun. |
| 3 | Anti-cheat robustness | The unprivileged candidate subprocess cannot open root-only sealed `/tests` or root-only reward files. Five deliberately malicious implementations were run with binary results recorded separately. Unknown future attacks remain possible. |
| 4 | Binary reward | Entrypoint initializes reward `0`, writes `1` only after every pytest case passes, exits normally and provides a CTRF report on startup failures. |
| 5 | Category and tags | Science, physical sciences, astronomy and detector reduction/provenance tags match the synthetic instrument-reduction work. A reviewer could view the bespoke versioning component as more software-focused; this is a residual filing risk. |
| 6 | CTRF reporting | Verifier Dockerfile pins the documented plugin version and `--ctrf PATH` flag; offline local fallback converts pytest JUnit into CTRF. The actual pinned Docker image has not been built here. |
| 7 | Deterministic reproducibility | Integer-only processing; fixed seeded generator; fixed input ordering and lexicographic within-batch acceptance; repeat oracle suite executed. No random behavior in scoring at verifier runtime. |
| 8 | Difficulty | Reasoning barrier is bitemporal audit and per-scenario frozen-vs-live dependencies with nonlinear batch clipping. Three deliberately incomplete approaches are being measured. Real model solve rate is unknown. |
| 9 | Difficulty explanation quality | README and TOML identify the exact structural reasoning gap, acknowledge synthetic provenance, explain why obvious local patches fail, and separate difficulty from input bulk. |
| 10 | Do-not-modify enforcement | Only `/app/rebuilder.py` is collected. Verifier uses its own baked modules and checks collected source is a regular file; edits to environment's docs or examples are not grading inputs. |
| 11 | Environment hygiene | Minimal Python 3.13 image, public example, editable starter, no hidden expected data. Static Dockerfile review only; actual Docker build unavailable. |
| 12 | Essential difficulty | The four interacting invariants (two clocks, frozen versus live references, atomic overlapping batches, nonlinear exclusion interactions) each change the observable answer. No artificial timeout barriers or data obfuscation. |
| 13 | Functional verification | Exact JSON comparison for all fields over two hand-written edge cases and 31 generated cases, plus 1,000 independent positive/signed randomized comparisons and an explicitly hand-computed negative-floor regression. |
| 14 | Instruction concision | Single direct brief with minimal scenario prose. Necessary formal rules and formulas stated once with a fixed schema and limits; editorially reviewed, not screened by the hosted authorship classifier. |
| 15 | Interesting technical content | Reproducible scientific-instrument processing, counterfactual calibration provenance and spatial corrections across historical revisions. |
| 16 | Novelty | Combined constructed contract and reasoning gap differ from the accessible flow, mixed-integer timing, fluorescence HMM and file-handle replay tasks. Public and private catalogue exhaustiveness not established. Individual constituent ideas have standard names. |
| 17 | Outcome verification | Strict output match including complete pixel arrays, accepted-ID lists, edge energies, saturation counts and signed pairwise effects; output-only validity is insufficient. |
| 18 | Separate verifier configuration | TOML declares `environment_mode="separate"`, root-only `/tests`, unprivileged child for collected code; official container runtime untested. |
| 19 | Solution explanation quality | README describes recursive revision/batch/exclusion memoization and independent scenario re-evaluation without imposing the approach on agents. |
| 20 | Solution quality | Standard-library-only self-contained implementation, exact arithmetic, correct cache separation between pinned and live references; 1,000 additional positive/signed random crosschecks. |
| 21 | Solvability | A complete working reference and independent implementation agree; empirically runnable on sealed inputs. Frontier full-budget success count unknown. |
| 22 | Structured data schema | Every operation, scan, query and output field defined; zero-based revision and batch; -1 initial state; exact row-major indexing and JSON integer types. |
| 23 | Task name | Three-word lowercase hyphen slug with organization prefix once in TOML. |
| 24 | Task security | Candidate runs as `nobody` with locked sealed files and restricted output directory, isolated Python mode and resource limits. Container-level escape and Docker hardening not tested here. |
| 25 | task.toml schema | Version 1.4, full metadata, valid units and resource values, public agent network and offline separate verifier; parsed with Python 3.13 `tomllib`. |
| 26 | Test-instruction alignment | Every hidden behavior traces to a stated public rule; two independently written evaluators compared on random cases; no extra public API imposed. |
| 27 | Typos | Instruction reviewed for math notation, index bounds, status operations, rounding and named output keys; external editorial screening pending. |
| 28 | Verifiability | Fully deterministic finite integer computation for each bounded synthetic case. No nondeterministic physical experimental parameters or network downloads at grading time. |
| 29 | Verification explanation quality | TOML states source of ground truth, independent chronology implementation, 33-case hidden generator and exact comparisons. |
| 30 | Verifier execution isolation | Tests run source under unprivileged UID 65534, Python `-I`, CPU/AS/wall caps and root-only ground code. These settings are also stated publicly. |
| 31 | Artifact efficiency | Only one Python source file is transferred; generated per-case input and output remain verifier-local, with a 1 MiB output cap. |
| 32 | Expert time estimate | Eight hours for reading, designing version-aware dependency state and counterfactual tests, implementing, debugging and cross-validating. Calibration with actual experts has not been measured. |
| 33 | Resource configuration | 14400-second agent, 1800-second verifier, 2 CPUs, 4096 MiB RAM and standard allowed storage. Per-case verifier subprocess has explicit generous 8-second wall/7-second CPU limits against a fast exact reference. |
| 34 | Reviewability | Public example with public expected output; concise README three mandatory sections; separately documented provenance and executable attacker scripts; local trial records and exact ZIP inventory. |

**Not certified by this review:** hosted AI authorship, full private similarity search, official container and pinned-plugin build, real easiness/difficulty probes, trajectory run audit and human acceptance. The submitting scientist is responsible for writing or revising `instruction.md` personally wherever required by the platform's authorship rule.
