# Module 1 — Qubit Technologies and Physical Platforms

**Commitment:** 120 minutes | **Prerequisite:** multi-qubit states and gate model

## Problem statement

A circuit written as a collection of gates has no inherent operating temperature, clock speed or connectivity. A device must supply all of these. The task of a hardware-aware programmer is to translate the abstract circuit into an experiment whose errors and resource requirements are meaningful. In this module the same circuit workload will be compared on three deliberately synthetic device profiles, without concluding that one physical modality is universally superior.

By the end, a learner can distinguish four major physical implementations, identify their control and environmental requirements, calculate comparable timescale ratios and justify a hardware choice for a stated workload. See [Learning outcomes and assessment](../instructor/LEARNING_OUTCOMES.md).

## 1. From a two-level system to a useful qubit (20 min)

A physical carrier has a larger state space than the computational two-level subspace. A useful implementation identifies two distinguishable states, initializes them, applies controllable operations, couples qubits when necessary and reads out a classical result. In superconducting circuits the computational states are commonly the lowest two energy levels of an anharmonic circuit; unwanted transitions to higher levels are leakage. For ions, the states can be selected internal energy levels; coherent manipulation couples these via electromagnetic fields. For neutral atoms, internal states are manipulated by optical and microwave fields, often using excited Rydberg levels for interactions. In photonic encoding, path, polarization or time-bin modes can carry quantum information. The measurement and networking properties of photons differ fundamentally from stationary qubits.

A block diagram of a gate-based control system should distinguish:
- Classical experiment scheduler and waveform/control electronics.
- Physical qubit and coupler or interaction mechanism.
- Environment and isolation mechanism.
- Readout chain, detector and classical bit or estimator.
- Calibration feedback linking measured parameters to pulse and circuit generation.

**Check:** Why is a high number of physical carriers not automatically a high number of usable logical qubits? Discuss leakage, routing, calibration, error rates and code overhead.

## 2. Physical platforms and engineering constraints (25 min)

| Technology | Encoding and control | Engineering infrastructure | Connectivity and characteristic constraints |
|---|---|---|---|
| Superconducting circuits | Microwave-controlled artificial atoms, commonly transmons | Cryogenic refrigeration, microwave generation, attenuation, filtering, low-noise amplification and readout | Fixed or tunable couplers often constrain interactions to a graph. Control crosstalk, relaxation and leakage are important. |
| Trapped ions | Selected internal atomic levels; laser or microwave operations; shared motional modes may mediate gates | Ultra-high vacuum, electromagnetic trapping, optical alignment, cooling and detection | Collective motion can support broad connectivity within a chain; motional-mode crowding, transport and slower entangling operations affect scalable architectures. |
| Neutral atoms | Internal states of atoms held in optical tweezers; optical/Rydberg interactions | Laser cooling and trapping, vacuum, stable optical control, imaging | Reconfigurable geometries can support different graphs; atom loss, blockade/range and movement overhead affect circuits. |
| Photonic systems | Modes such as path, time-bin or polarization; optical interference, sources and detectors | Stable optical paths or integrated photonics, source preparation, low-loss routing, single-photon detection; some detectors require cryogenic operation | Connectivity depends on optical architecture; resource-state generation, probabilistic operations, optical loss and feed-forward can dominate. |

The table is qualitative, not a ranking. Some architectures within a modality differ sharply. References [R1, R2](../REFERENCES.md) provide independent platform comparisons. Avoid mixing a vendor's best single-qubit result with another system's typical two-qubit or system-scale result.

**Activity:** Draw two control chains (e.g., transmon vs trapped-ion). Mark the classical controls, physical environment, measurement signal and one mechanism that can introduce an error. Discuss why the same logical gate may require different physical operations.

## 3. Quantitative comparison without misleading units (25 min)

### Relaxation and coherence

In a simplified Markovian, zero-temperature single-qubit model, the excited-state population decays as

`P1(t) = P1(0) exp(-t/T1)`.

The magnitude of off-diagonal density-matrix terms decays as

`|rho01(t)| = |rho01(0)| exp(-t/T2)`.

T1 concerns energy relaxation; T2 concerns transverse coherence. Pure dephasing is modeled by `1/T2 = 1/(2T1) + 1/Tphi`. For this particular channel, T2 must not exceed 2T1. Actual calibration reports may involve different experiments and uncertainty; these ideal equations are not a complete device model.

A time in microseconds must be divided by a time in microseconds. For a **serial illustrative workload** of L entangling layers each taking tau, define D=L tau. Transverse retention is exp(-D/T2). The ratio T2/tau estimates how many such idealized operations fit into a coherence timescale. It is not an achievable depth or a success probability.

If each entangling operation independently incurs an error event with probability e, (1-e)^L estimates the chance of no such event. It is deliberately separate from decoherence; simply multiplying the two may double-count errors or ignore correlated processes. Gate infidelity, average fidelity and the probability of a physically identifiable fault are not interchangeable. A device's reported average gate error cannot automatically be substituted into this event model.

### Connectivity and scale

A complete n-vertex interaction graph contains n(n-1)/2 undirected edges; a line has n-1. A denser graph may reduce routing overhead, while additional couplers or optical reconfiguration can impose engineering overhead. Compare the logical interaction graph of the algorithm with the device graph, not merely qubit count. For a hybrid experiment consider shot rate, job-queue time, classical feed-forward, calibration timestamps and measurement overhead.

## 4. Guided computational lab (35 min)

Open [Lab 1](../labs/01_platform_tradeoffs.ipynb). The profiles are intentionally invented, not estimates of real modalities. Compute D, exp(-D/T1), exp(-D/T2) and an independent gate-event proxy for 10, 30 and 100 serial layers. Change one parameter at a time; preserve the original file and record your modified assumption.

**Interpretation task:** A workload is only useful if coherence and gate-event proxies both exceed a proposed target. Show how changing depth can change which profile is acceptable. If no profile meets the target, identify which assumption or circuit resource must improve. Do not compute a product and present it as hardware fidelity.

![Synthetic profile comparison](../results/platform_tradeoffs.png)

## 5. Design decision and exit ticket (15 min)

Choose an architecture for (a) repeated local nearest-neighbour interactions, (b) widely separated entangling pairs, or (c) a communication-oriented experiment. Specify the task, control constraint, relevant metric, missing evidence, and a plan for verifying the decision. The correct answer is an argued trade-off, not a preferred manufacturer.

Submit the lab table and a 150–200 word decision memo. The [assessment](../assessment/assessment.md) specifies how reasoning and calculations are scored.
