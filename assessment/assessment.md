# Assessment pack

## Entry diagnostic (no credit)

Before working with the lab, answer four questions:
1. What are the measurement probabilities for (|0> + i|1>)/sqrt(2) in the Z basis?
2. Under the repository's leftmost-q0 convention, what is CX(0,1)|10>?
3. Explain why observing the same probability distribution in one basis does not imply identical quantum states.
4. In Python, what is the shape of the Kronecker product of two 2×2 matrices?

Answers: (1/2,1/2); |11>; relative phase can differ and become visible in another basis; 4×4. Suggested readiness: 3 correct; remediate missing concepts.

## Module 1 — hardware decision (25 points)

**A1a — Physical engineering (8).** For each of four modalities identify the computational carrier and usual control mechanism (4 points, one each). For two chosen architectures, supply a control/environment chain including initialization, operating requirement and readout (4 points, two each).

**A1b — Quantitative lab (10).** Use the synthetic profiles A and B at 30 serial entangling layers. Provide duration, normalized transverse retention, and independent gate-fault proxy (6 points, one per correct figure). State two limitations of comparing these numbers to real devices (2). Explain how the logical interaction graph changes a device suitability assessment (2).

**A1c — Decision memo (7).** Choose a profile for an invented workload with explicit acceptance criteria; support with calculated values (3). Identify one relevant physical infrastructure or scaling constraint (2). Identify one missing calibration or workload measurement that would change the choice (2).

## Module 2 — compilation (35 points)

**A2a — Compilation contract (7).** Differentiate layout, routing, gate translation and scheduling (4). Explain why constraints on ordered two-qubit operations can matter even when an undirected edge exists (2). Identify one reason to preserve a final permutation or undo it (1).

**A2b — Analyze and verify a circuit (17).** For a four-qubit line 0—1—2—3, compile H(0) followed by CX(0,3) using the given restore-layout strategy. Provide every intermediate logical placement (4), legal chronological native operations or a compact explicit macro expansion (4), correct gate counts (3), phase-aware unitary check against the full logical reference (4), and a logical final mapping explanation (2).

**A2c — Resource interpretation (11).** Compare the compiled circuit with a complete graph using total gate count, CX count, dependency depth and independent fault proxy at e=0.01 (4). Explain two limitations of these metrics for physical performance (4). Describe one feasible optimization idea and how to verify it (3).

## Module 3 — noise and error correction (40 points)

**A3a — Mechanism diagnosis (8).** Distinguish relaxation, dephasing, control, crosstalk, leakage, readout and finite sampling (up to 7). Name one confounder in a proposed diagnostic (1).

**A3b — Channel (7).** With |+> initially, T1=60 μs, T2=80 μs and idle delay 20 μs, compute rho and show trace, Hermiticity and eigenvalue positivity (4). Interpret population vs off-diagonal decay (2). State the T2 constraint for the model (1).

**A3c — Mitigation (7).** For p=(0.25,0.75), e01=0.04,e10=0.10, compute A and its expected measured distribution, then reconstruct p by inversion (3). Explain finite shot fluctuations and condition number (2). Explain why this is not quantum error correction (2).

**A3d — Repetition (10).** Tabulate all single bit-flip syndromes, show one double flip that fails (4). Derive the ideal logical error at p=0.10 (2). Run 100,000 seeded trials, report logical rate and Wilson interval with input parameters (2). Explain model omissions (2).

**A3e — Fault tolerance (8).** Explain why p=0.5 in this toy model is not the surface-code threshold (3). Sketch or describe local parity checks and repeated detection events in a surface-code memory (3). Assess physical-qubit and time overhead under two contrasting workload needs (2).

## Scoring and mastery

Scores are awarded at criterion level, not for length or cosmetic presentation. Suggested mastery: 70/100 **and** all essential correctness gates below. If a gate fails, allow targeted remediation and resubmission; record it separately rather than silently passing a misleading result.

- A2b: legal coupling map and semantic equivalence demonstrated, or a correct alternative method.
- A3b: valid density matrix and the distinction between decay processes.
- A3c/A3e: does not mislabel classical mitigation as physical correction or the toy crossover as a general fault-tolerance threshold.

| Achievement | Performance description |
|---|---|
| Full criterion credit | Correct mechanism/calculation, justified choices, reproducible evidence, appropriately scoped conclusion. |
| Partial credit | Correct direction but incomplete calculation, verification, or interpretation. |
| Zero on criterion | Missing, incorrect or unsubstantiated; reports simulated values as measured hardware results. |

The [worked solutions](solutions.md) are for self-study and instructor calibration; an instructor can withhold them for summative use and use an alternate workload.
