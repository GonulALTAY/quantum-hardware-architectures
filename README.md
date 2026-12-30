# Quantum Hardware and Architectures

**Quantum computing education, hands-on experimentation and reproducible scientific practice**

An independent academic teaching and self-study resource prepared for Dr. Gönül Altay, computer engineer, quantum computing researcher and QWorld instructor. The course connects physical qubit implementations, hardware-constrained compilation and the experimental analysis of noise. Its emphasis is on verifying computational results and understanding the assumptions that separate ideal simulations from physical devices.

## The seven-hour learning pathway

| Module | Duration | Practical evidence |
|---|---:|---|
| [Module 1 — Qubit Technologies and Physical Platforms](modules/01-qubit-technologies.md) | 2 h | [Hardware comparison notebook](labs/01_platform_tradeoffs.ipynb); dimensionless coherence and gate-fault proxies |
| [Module 2 — Quantum Compilation and Transpilation](modules/02-compilation-transpilation.md) | 2 h | [Compiler notebook](labs/02_compilation.ipynb); exact unitary checks; topology and depth comparison |
| [Module 3 — Noise, Error Correction, and Fault Tolerance](modules/03-noise-error-correction.md) | 3 h | [Noise notebook](labs/03_noise_and_qec.ipynb); density matrix evolution, readout calibration, syndrome decoding and uncertainty |

**Entry requirements:** multi-qubit states, elementary linear algebra and Python; Module 3 also assumes quantum measurement. Start with the [diagnostic](assessment/assessment.md#entry-diagnostic-no-credit). The mathematical convention is stated in each lab; every experiment can run locally without a cloud account or QPU allocation.

## What can be inspected

- [Learning outcomes and assessment matrix](instructor/LEARNING_OUTCOMES.md): 17 course-specific learning objectives mapped to measurable tasks.
- [Instructor guide](instructor/INSTRUCTOR_GUIDE.md): timing, prerequisites, misconceptions, feedback and accessibility.
- [Assessment and rubrics](assessment/assessment.md) and [worked solutions](assessment/solutions.md).
- [Technical and pedagogical review](evidence/REVIEW.md): verification methods, limitations, acceptance checks.
- [Evidence register](evidence/EVIDENCE_REGISTER.md): generated outputs vs. authenticated teaching evidence and items still requiring validation.
- [Technical test log](evidence/test_log.txt), [experiment summary](results/experiment_summary.json) and [references](REFERENCES.md).

## Reproduce the experiments

From the repository root, with Python 3.11 or newer:

```bash
python -m venv .venv
# Linux/macOS: source .venv/bin/activate
# Windows PowerShell: .venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt
python -m unittest discover -s tests -v
python -m hardware_labs.run_all
```

Open the notebooks in JupyterLab or VS Code (install JupyterLab and an IPython kernel separately if needed). Each notebook locates the repository root so it works from the root or the labs directory. The code and visual outputs are independent of IBM Quantum, PennyLane or proprietary hardware. The bundled notebook code cells were executed in a Python namespace and contain their captured outputs; the notebook UI itself has not been tested in this environment. See the [validation record](evidence/VALIDATION.md).

## Examples of inspectable results

The test circuit has identical unitary action (up to global phase) on a complete and a line-shaped three-qubit teaching topology. Routing on the line increases the two-qubit gate count from 2 to 8 under the explicit restore-layout strategy. This is an illustrative mapping cost, not a benchmark of a commercial compiler.

![Gate counts and unit-duration depth for two synthetic coupling maps](results/routing_metrics.png)

The error-correction lab compares an ideal independent bit-flip repetition model with an unprotected bit. Exact probabilities and seeded Monte Carlo estimates are reported separately, with Wilson confidence intervals.

![Repetition-code exact curve and synthetic Monte Carlo results](results/repetition_results.png)

## Advanced Quantum Computing Credentials

- **QZinc – Quantum Error Correction**, QWorld QClass 2023/2024, May 2024.
- **QTitanium – Topological Quantum Computing**, QWorld QClass 2023/2024, May 2024.

[View certificates](certificates/)

## Research and teaching context

Dr. Altay's experience in quantum programming workshops, variational computing, quantum natural language processing and comparative quantum machine learning motivates the selected topics. A EuroHPC Quantum Access Pilot allocation has been awarded for planned research on physical hardware. No hardware data from that allocation are included here, and simulated outputs must not be cited as completed QPU experiments.

The demonstrations are newly prepared educational examples, separate from Dr. Altay's original research pipelines and private data. The teaching materials were prepared with AI assistance for her review. Local computational verification is documented; classroom piloting and independent peer review remain pending.

Related portfolio: [GitHub profile](https://github.com/GonulALTAY).
