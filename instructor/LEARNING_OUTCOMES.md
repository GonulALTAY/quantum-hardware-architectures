# Learning outcomes and assessment matrix

The course uses 17 observable objectives spanning physical architectures, circuit transformation and noise analysis. Each objective has a supporting activity and a criterion in the assessment rubric. Identifiers are local to this course.

Each target pairs an instructional resource with assessable evidence. References A1–A3 in the [assessment](../assessment/assessment.md) are scored, not just listed topics.

| Local LO | Target capability | Instruction / practice | Assessment evidence |
|---|---|---|---|
| 1.1 | Identify the information carrier and operating mechanism of four distinct architectures | M1 sections 1–2; control-chain drawing | A1a: four modalities with the carrier/control identified |
| 1.2 | Explain how environmental isolation, control and detection differ between architectures | M1 section 2; compare vacuum, cooling and optics | A1a: two control chains and relevant constraints |
| 1.3 | Calculate timescale ratios and analyze topology and scaling trade-offs | M1 sections 3–4; Lab 1 profile sweep | A1b: normalized ratios, table, graph trade-off |
| 1.4 | Select a hardware scenario under stated workload constraints and uncertainty | M1 sections 4–5; device selection scenario | A1c: justified choice with missing evidence |
| 2.1 | Diagnose why an abstract circuit may not execute on a target | M2 section 1 | A2a: distinguish layout, routing, translation and scheduling |
| 2.2 | Trace a logical-to-physical placement through native-gate transformations | M2 sections 2–3; Lab 2 native decomposition | A2b: explicit initial/intermediate/final mapping |
| 2.3 | Test a compiled gate sequence against its connectivity constraints | M2 section 3; Lab 2 legal-edge assertion | A2b: identify violation and demonstrate legal circuit |
| 2.4 | Calculate and interpret gate counts, dependency depth and a provisional fault proxy | M2 section 3; Lab 2 metrics | A2c: cost table and limitations |
| 2.5 | Evaluate a compilation trade-off using cost, calibration considerations and assumptions | M2 sections 3–5 | A2c: explain cost-performance implications without fidelity claims |
| 2.6 | Verify a routed unitary against the intended operation up to global phase | M2 section 4; Lab 2 unitary checks | A2b: transformed circuit, phase-aware equivalence and edge check |
| 3.1 | Classify noise mechanisms and propose diagnostics with confounders | M3 section 1 | A3a: mechanisms, diagnostics and confounders |
| 3.2 | Compute single-qubit relaxation/dephasing and test physical state validity | M3 section 2; Lab 3 density matrices | A3b: decay calculation and physical checks |
| 3.3 | Analyze assignment-matrix inversion and its limits as classical mitigation | M3 section 3; Lab 3 assignment inversion | A3c: mitigation experiment and validity conditions |
| 3.4 | Trace logical encoding using parity syndromes and identify uncorrectable patterns | M3 section 4; Lab 3 parity decoding | A3d: syndrome table, single/double flip analysis |
| 3.5 | Interpret threshold behavior under explicit assumptions and contrast toy models with fault tolerance | M3 section 5 | A3e: contextual threshold explanation |
| 3.6 | Describe how repeated local checks inform a surface-code decoder | M3 section 5; error-chain discussion | A3e: annotated sketch and decoder role |
| 3.7 | Justify a logical-error versus resource trade-off for a specified workload | M3 section 5 | A3e: resource trade-off and absent assumptions |

### Evidence standard

A completed technical artifact contains input parameters, executable code, versioned output, interpretation, uncertainty/limitations and instructor feedback. A learner's assessment submission is distinct from the instructor's example. In-class pilot data are not yet available. These learning outcomes are covered by the course design; coverage is not the same as demonstrated learner mastery.
