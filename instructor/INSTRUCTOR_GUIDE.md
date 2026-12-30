# Instructor guide: design, delivery and feedback

## Audience and preparation

Designed for advanced undergraduate, postgraduate and professional learners who can read a quantum circuit and use Python but have not necessarily worked with a device. A short diagnostic separates gaps in linear algebra, multi-qubit semantics and Python. Learners scoring below 3/4 should use a bridge activity before lab work: tensor product, Born probabilities, CNOT truth table, and a small array calculation. Module 1 may be taken first; Module 2 builds on hardware constraints; Module 3 requires measurement fundamentals. The three modules use original synthetic examples so that no paid compute, credentials, or network connection is required after installation. Provide a prepared environment or an offline copy of the dependency wheels when access is limited.

## Timing and method

| Session | Minutes | Method | Deliverable / checkpoint |
|---|---:|---|---|
| M1: physical qubit concept | 20 | Sketch a control/readout chain, connect to abstract states | Carrier, control, detector labels |
| M1: modality comparison | 25 | Pairs compare two architectures and constraints | Control-chain comparison |
| M1: normalized metrics | 25 | Worked example, independent ratio calculation | Correct units and assumptions |
| M1: notebook | 35 | Predict, calculate, vary one parameter, explain | CSV-style table and curve |
| M1: exit ticket | 15 | Hardware decision with uncertainty | Decision memo |
| M2: compilation pipeline | 20 | Identify which transformation resolves each failure | Four stage descriptions |
| M2: basis | 25 | Matrix algebra plus phase check | H decomposition demonstration |
| M2: layout | 25 | Annotate three physical positions over time | Legal route and restored mapping |
| M2: notebook | 35 | Compare two maps, modify distance, verify unitary | Cost table and correctness test |
| M2: exit | 15 | Evaluate proposed optimization | Reasoned trade-off |
| M3: failure mechanisms | 30 | Hypothesis generation from diagnostic results | Error/diagnostic matrix |
| M3: channels | 25 | Compute density matrix and validate trace/PSD | Numeric decay result |
| M3: readout mitigation | 25 | Invert calibration, then stress ill-conditioning | Reconstruction and condition number |
| M3: repetition code | 40 | Predict syndromes, prove ideal failure probability | Parity table and derivation |
| M3: surface-code intuition | 30 | Diagram local checks, error chains and resources | Conditional overhead discussion |
| M3: notebook/exit | 30 | Confidence intervals, failure case, report | Seeded estimate plus limitations |
| **Total** | **420** | | |

The lab reading and assessment preparation are included in these indicative hours. A summative report may be completed outside the sample session; do not confuse duration with credit or guaranteed mastery.

## Feedback cycle

1. Ask learners to predict before running a cell. Capture the prediction in a markdown cell.
2. Run the provided baseline and inspect the printed invariants.
3. Change a single factor: timing, topology distance or physical-bit-flip probability. Record the changed parameter and untouched controls.
4. Compare results with the analytic or exact-unitary reference.
5. Give precise feedback: identify the inference that is unsupported, then prescribe a retest.
6. Ask for a revised explanation, not just a corrected number. Keep both versions when documenting pilot evaluation.

### Misconception-oriented feedback examples

- "T2 is the number of allowed gates." Ask for a dimensionless ratio, then identify the missing timing and error assumptions.
- "The circuit produced the same histogram, so compilation is correct." Require testing the unitary or multiple input states with phase sensitivity and checking layout.
- "The linear inverse removes quantum noise." Ask where the inverse is performed; distinguish postprocessing from preserving the encoded state.
- "The repetition threshold is 50%, so a QPU can tolerate 50% errors." Request the assumptions behind the polynomial and compare with conditional surface-code thresholds.
- "A transpiler optimization level directly specifies runtime." Ask for gate durations, scheduling and queue information.

## Access and usability

Use descriptive plot titles, labeled axes with units, high-contrast data markers and accompanying CSVs so results are not conveyed through color alone. Every diagram task can also be answered in structured text. Provide keyboard-accessible notebooks; avoid hardware-account creation as a requirement. All core mathematics is also described in Markdown. For learners without a notebook interface, the script and tests provide equivalent baseline outputs. Explain q0 ordering explicitly and avoid inaccessible exported images of equations.

## Formative and summative assessment

The diagnostic is ungraded. The assessed activities total 100 points, with criterion-level scoring and suggested 70% mastery plus required correctness gates in the [rubric](../assessment/assessment.md). An instructor should review scripts run in a clean environment and inspect reasoning, not score only matching numbers. Learners may use different correct algorithms if they state assumptions and provide equivalent verification.

## Proposed pilot evaluation (not conducted yet)

Recruit a small volunteer class with varied experience; do not collect identifying information or publish learner records without consent. Use matched anonymous pre/post concept questions, record completion time and optional short usability feedback. Record counts of correct diagnostic items, proportion achieving each LO and common errors, including missing data. Report descriptive statistics and limitations rather than claiming causal effectiveness from a single uncontrolled group. Evaluate accessibility and whether lab timing is realistic. Revise materials through a documented changelog; distinguish instructor technical checks from feedback actually obtained from learners.

## Adaptation and evidence

A qualified instructor should review technical accuracy, references, permissions/licensing, accessibility and the proposed time budget before use. For a public teaching portfolio, only actual delivered workshop dates, original materials the author is permitted to publish, and verified contribution records should be listed as historical evidence. Keep this prototype labeled separately from those records.
