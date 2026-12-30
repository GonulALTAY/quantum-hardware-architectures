# Module 3 — Noise, Error Correction, and Fault Tolerance

**Commitment:** 180 minutes | **Prerequisite:** quantum measurement, gate model, Module 1

## Problem statement

When a measured quantum circuit disagrees with its ideal simulation, which cause is responsible? Finite shots, an incorrect circuit, readout confusion, decoherence, correlated control errors and leakage can yield superficially similar symptoms. This module develops a disciplined distinction between mathematical noise models, empirical calibration, mitigation and fault-tolerant correction.

## 1. Mechanisms and diagnostics (30 min)

| Mechanism | Physical interpretation | Useful diagnostic (not unique proof) |
|---|---|---|
| Relaxation | Energy exchange drives population toward equilibrium | Prepare an excited state; measure population vs idle time |
| Dephasing | Phase coherence deteriorates without necessarily changing population | Ramsey/echo-type signal vs delay; specify experiment |
| Coherent control error | Systematic unitary deviation (e.g., rotation angle) | Repeated rotations, calibration or tomography |
| Crosstalk | Driving or measuring one subsystem perturbs another | Compare isolated and simultaneous operations |
| Leakage | Population leaves computational subspace | Leakage-sensitive readout; monitor non-computational populations |
| Readout error | Classical reported bit differs from the measured/prepared state | Prepare basis states, estimate assignment matrix |
| Finite sampling | Empirical estimates fluctuate with number of repetitions | Binomial or multinomial uncertainty; repeated runs |

The diagnostic itself can be biased. For example, state preparation and measurement errors confound a naive estimate of readout confusion. Calibration drift makes readings time-dependent. Hardware experiments should retain acquisition time, sequence, shot count and relevant calibration information. Record environment, circuit transformation and seeds where applicable. Neither a generic depolarizing parameter nor a single device fidelity resolves the source of a discrepancy.

## 2. Single-qubit relaxation and dephasing (25 min)

Consider a valid density matrix rho with trace one, positive semidefinite and Hermitian. At zero temperature, amplitude damping with survival a=exp(-t/T1) maps the excited population to a*rho11 and adds (1−a)*rho11 to rho00. In the combined relaxation/dephasing model, off-diagonal elements multiply by b=exp(-t/T2).

The expression is physically consistent under this model when b² ≤ a (T2 ≤ 2T1), for t ≥ 0. Positive semidefiniteness is an essential verification check. For |+>=(|0>+|1>)/sqrt(2), starting rho entries are 0.5. At t=0 the channel is identity; for t much larger than T1, the state tends toward |0> at zero temperature. At nonzero temperature, an equilibrium excited population may remain, so the model must be extended.

For a circuit, time at risk includes idle periods and gates, not merely the number of logical operations. Avoid a simplistic claim that doubling depth necessarily doubles observed error. Unit durations, pulse scheduling, differing qubits and correlated faults can invalidate that approximation.

![Single-qubit decay model with illustrative times](../results/coherence_decay.png)

## 3. Exercise: measurement mitigation is not correction (25 min)

Define a two-outcome assignment matrix A with columns corresponding to the prepared states and rows to the observed bits. If e01=P(observe 1|prepare 0) and e10=P(observe 0|prepare 1),

```
A = [[1-e01, e10],
     [e01, 1-e10]]
observed = A @ true
```

For known, stable A and noiseless expectations, inverse reconstruction solves A p=observed. Finite shot data may cause negative corrected entries or amplify uncertainty if A is poorly conditioned; this is why inversion is not equivalent to a physical probability map. Calibration itself has uncertainty. Constrained estimation, uncertainty propagation and condition-number diagnostics can help. Multi-qubit correlated readout errors are not generally modeled by a tensor product of independent calibration matrices.

In [Lab 3](../labs/03_noise_and_qec.ipynb), reproduce an exact synthetic example, then sample the assigned distribution and compare inversion against the known synthetic truth. Repeat for a near-singular matrix. Report the result as **classical post-processing** of measurement frequencies, not a corrected quantum state.

## 4. Encoding, syndrome extraction, correction and decoding (40 min)

A three-qubit repetition encoding protects against a single bit flip in an idealized model. The quantum code maps an arbitrary state alpha|0>+beta|1> to alpha|000>+beta|111>, not to three independent copies. Measuring parity checks Z0Z1 and Z1Z2 reveals information about the location of an X error without directly measuring the encoded amplitudes. Represent each syndrome bit as 0 for the +1 eigenvalue and 1 for −1.

| Error pattern | Checks (s01,s12) | Corrective operation |
|---|---|---|
| none | 00 | none |
| X on first physical bit | 10 | X on first |
| X on middle bit | 11 | X on middle |
| X on last bit | 01 | X on last |

This is a pedagogical syndrome model with perfect checks; a real quantum protocol requires ancilla preparation, suitable entangling operations, syndrome measurement, repeated extraction, decoding, and a correction strategy (possibly a software Pauli frame). The supplied code simulates **classical bit-flip patterns and ideal parity checks**, not an ancilla circuit, full quantum error correction, fault-tolerant state preparation or a real decoder. It does not correct arbitrary phase errors; a double flip is interpreted as a single opposite flip and can cause a logical error.

Assume each of the 3 physical bits independently flips with probability p, and correction is perfect. Logical failure occurs for two or three flips:

`P_L = 3 p²(1−p) + p³ = 3p² − 2p³`.

For 0<p<0.5 the ideal repetition error is lower than p; p=0.5 is the crossover in this simplified model, **not a surface-code threshold**. A code may fail when preparation, syndrome measurement, gates and decoding are imperfect. Correlated errors can invalidate the independent binomial expression.

## 5. Fault tolerance, thresholds and scaling (30 min)

Error mitigation aims to reduce bias in estimates from imperfect devices, often using additional measurements and assumptions; it does not generally preserve an arbitrary logical quantum state during execution. Error correction uses redundancy and syndrome information to protect encoded information. Fault tolerance requires operations, measurement and decoding designed so that faults do not spread into uncorrectable errors, including during correction itself.

A fault-tolerance threshold theorem describes conditions under an appropriate error model and architecture in which arbitrarily reliable computation becomes possible with sufficient overhead when physical faults are below a threshold. There is no universal percentage obtained from the toy repetition code. Thresholds depend on noise, code, decoder, operations, connectivity and fault-tolerant protocol.

Surface-code-style protection uses a two-dimensional arrangement of data and check qubits; local stabilizer measurements supply information about error chains. A decoder infers likely faults from patterns of detection events across space and time. Code distance relates to the minimum weight of certain undetectable logical operators; higher distance can suppress logical errors below threshold but uses more physical qubits and often more time. Boundaries, measurement errors, leakage and decoder latency matter. In many simplified planar layouts space scales roughly with distance squared; actual overhead and time depend on architecture and protocol, including logical gates and state factories. Compare a conceptual surface-code memory with the published experimental demonstration in [R8](../REFERENCES.md) rather than claiming this lab reproduces it.

### Group design prompt
Suppose adding redundancy reduces logical memory errors but increases cycle time and physical-qubit usage. Identify workload features for which the trade-off could be beneficial or unacceptable. List required physical calibration and modeling data before computing an overhead estimate. Separate assumptions from measured values.

## 6. Guided lab and exit assessment (30 min)

Run the seeded synthetic bit-flip experiment (100,000 trials per probability), calculate a Wilson interval and compare Monte Carlo with the exact expression. Explain why the interval concerns finite simulated trials under the specified model and says nothing about hardware drift or model error. Check the syndrome for every single flip and deliberately test a double flip. Finish with an error budget diagram distinguishing physical fault, readout corruption, sampling uncertainty and logical failure. Submit the [assessment](../assessment/assessment.md#module-3--noise-and-error-correction-40-points).

![Simulated independent bit flips with analytical reference](../results/repetition_results.png)
