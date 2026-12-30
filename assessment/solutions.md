# Worked solutions and feedback notes

## A1 — Hardware

The module table lists four modalities. A transmon chain typically includes cryogenic microwave control and resonator-assisted readout; an ion chain includes trapping/vacuum, optical or microwave state control and fluorescence measurement. Compare the actual implementation, not a generic vendor label.

Profile A (30 layers): duration = 30×0.3 = 9 μs; exp(−9/80) ≈ 0.8936; (1−0.012)^30 ≈ 0.6962. Profile B: duration = 30×150 = 4500 μs; exp(−4500/60000) ≈ 0.9277; (1−0.003)^30 ≈ 0.9138. These are calculated synthetic proxies, not independent measurements or attainable circuit fidelity. Verify against [results](../results/platform_tradeoffs.csv). A workload requiring 0.90 for both proxies passes B and not A at 30 layers under these assumptions; actual calibration, scheduling, latency and connectivity can change the decision. Avoid inferring this synthetic profile corresponds to a particular modality.

## A2 — Compilation

Initial placement physical[0,1,2,3] = logical[0,1,2,3]. Apply H on physical 0 (translated to Rz, SX, Rz). SWAP(0,1) gives [1,0,2,3]; SWAP(1,2) gives [1,2,0,3]; CX(2,3) acts on logical control 0 and target 3; SWAP(1,2) then SWAP(0,1) restore [0,1,2,3]. Each SWAP costs three CX in the model, so routed CX count = 4×3+1=13; native total = 16. Since each adjacent gate in this explicit sequence depends on the previous gate, unit-layer depth = 16. On the complete graph no swaps are needed: 1 CX, 4 native gates and depth 4.

Independent no-CX-fault proxy: line 0.99^13 ≈ 0.8775; complete 0.99. These are not physical success probabilities. Verify matrices up to global phase, checking all input basis states simultaneously rather than one histogram. Production compilers may choose a different initial placement or retain a nontrivial mapping; verify output layout before comparing semantics.

## A3 — Noise and correction

A3a: see [mechanism table](../modules/03-noise-error-correction.md). One confounder: imperfect preparation can bias the assignment matrix estimated from supposed computational-basis states. More shots reduce statistical error but cannot eliminate systematic model bias.

A3b: a=exp(−20/60)≈0.71653, b=exp(−20/80)≈0.77880. The output matrix is approximately [[0.64173,0.38940],[0.38940,0.35827]]. Trace=1; real symmetric; both eigenvalues non-negative. Population decay is tied to T1, transverse amplitude to T2. Here T2=80≤120=2T1.

A3c: A=[[0.96,0.10],[0.04,0.90]]; observed=(0.315,0.685); solve A p=observed to get (0.25,0.75) in exact arithmetic. Sampling/calibration uncertainty may be amplified; poor conditioning can yield estimates outside [0,1]. This is classical outcome correction, not quantum-state restoration.

A3d: no flip 00, X0→10, X1→11, X2→01; two flips 110 give syndrome 01 and mistaken correction to 111. Ideal independent failure probability = 3(0.1)^2−2(0.1)^3=0.028. Compare the observed [seeded result](../results/repetition_results.csv); intervals are about Monte Carlo probability under the model, not QPU accuracy. Missing measurement faults, correlations, phase errors, leakage and circuit overhead.

A3e: repetition crossover solves p=3p²−2p³, not a fault-tolerance threshold for local noisy quantum operations. Surface-code checks are local, repeated in time; decoder interprets detection-event patterns to correct chains or update a frame. Increasing code distance can reduce logical error below threshold at greater qubit and time cost. Short, latency-sensitive workloads may not benefit from the added overhead, whereas long computations requiring very low logical error may need it. Do not claim a numerical overhead without architecture, decoder, physical error model and target logical error.
