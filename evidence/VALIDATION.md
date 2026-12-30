# Reproducibility and validation

**Local test environment:** Python 3.12.16, NumPy 2.3.5, Matplotlib 3.10.8. The requirements file declares supported version ranges; the exact tested versions are recorded in results/experiment_summary.json. Results may differ slightly by version or platform; the random inputs use fixed NumPy seeds and the reference comparisons are numerical.

Executed on 30 December 2026:
- `python -m unittest discover -s tests -v`: 16 tests passed (see log).
- `python -m hardware_labs.run_all`: 9 profile rows, 2 routing rows, 7 repetition estimates and 4 plots generated.
- `python -m hardware_labs.verify_notebooks`: all code cells in 3 notebooks executed without an exception in separate namespaces. Notebooks contain captured baseline output from initial execution.

The CI workflow repeats the tests, outputs and notebook code execution on GitHub Actions when pushed. It has not yet been run on GitHub. It is not a badge of external validation.

## Reference results

The complete vs line topology produces 2 vs 8 CX gates for the three-qubit demonstration; the output circuits are equivalent up to global phase. For independent bit flips at p=0.1, the exact ideal majority-decoding error is 0.028 and the fixed-seed estimate is 0.02834, with pointwise 95% Wilson interval approximately [0.02733,0.02939]. An interval is not expected to contain its target in every experiment; e.g., the finite sample at p=0.5 falls outside its pointwise interval in this particular set. This is not a failed model-validation test. The tests check model identities and a seeded tolerance, rather than requiring simultaneous 95% coverage. The same seed across probability settings couples simulations, so do not treat their estimates as independent for pairwise inference.

## Not verified

No classroom delivery, learner outcome, hardware run, vendor-specific compilation, surface-code simulation, error-correction circuit experiment or performance comparison on HPC resources was performed for this repository. The notebook UI and installation with a fresh external environment were not available. The original research code and data are excluded. The instructional content remains a draft requiring the actual educator's technical and pedagogical review.
