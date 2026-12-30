# Pedagogical and technical review record

This internal quality review documents the design, scientific limitations and technical checks of the teaching materials. It is not an independent peer review or evidence of learner performance.

| Review dimension | Initial design risk | Correction in this sample | Verification / remaining requirement |
|---|---|---|---|
| Learning objectives | Broad topic list cannot establish competence | 17 targets mapped to activities, assessments and criteria | [Learning outcomes and assessment](../instructor/LEARNING_OUTCOMES.md); subject-matter reviewer to assess completeness |
| Scaffolding | Learners may know gates but not hardware | Physical modality → compilation → noise; diagnostic and remediation | [Instructor guide](../instructor/INSTRUCTOR_GUIDE.md); timing pilot pending |
| Hardware comparison | Unqualified figures could be interpreted as vendor specifications | Invented profiles explicitly separated from platform taxonomy; consistent μs units | Profile source JSON and tests; review real-platform references periodically |
| Compilation correctness | Matching a histogram on one input may hide phases or wrong layout | Explicit logical mapping, comparison of whole unitaries up to global phase, restricted-edge checks | Unit tests across all ordered pairs on 3/4-qubit lines; toy router not optimized |
| Depth interpretation | Gate count mistaken for execution time | Separate total count, CX count, dependency layers and proxy | [Routing results](../results/routing_metrics.csv); timed hardware schedule not implemented |
| Noise modeling | Unphysical T2 or invalid reconstructed state | T1/T2 constraints, Hermiticity/trace/PSD checks; distinguish assignment inversion | Tests and notebook outputs; actual noise characterization pending |
| Error correction | Toy model mistaken for universal fault tolerance | Explicit perfect-check and independent-bit-flip assumptions; test a failed double flip; threshold caveat | [Module 3](../modules/03-noise-error-correction.md); no claim of surface-code implementation |
| Experimental rigor | Stochastic estimates without exact reference | Fixed seed, exact reference, independent Monte Carlo and Wilson intervals | Results CSV and rerunnable code; intervals are pointwise, not simultaneous |
| Usability | Restricted hardware/cloud accounts or inaccessible plots | Local Python, no secrets, CSVs, descriptive text and axes | Python execution verified; notebook UI, screen-reader tests and learner feedback pending |
| Assessment | Completion of notebook treated as conceptual mastery | Explicit 100 point rubric, independent task and correctness gates | [Assessment](../assessment/assessment.md); learner responses not yet collected |

## Quality acceptance checklist before release

- [x] All course learning objectives represented by a local activity and assessment.
- [x] Baseline computational exercises run against explicit synthetic data.
- [x] Tests cover representative invariants and deliberate failure cases.
- [x] Numeric results and figures generated from runnable source.
- [x] Source links and limitations included.
- [ ] Instructor verifies module content and confirms original contribution/attribution.
- [ ] Test in intended Jupyter or VS Code environment; verify accessibility with actual users.
- [ ] Pilot learning activities and document anonymized evidence with consent.
- [ ] Confirm redistribution rights and choose an appropriate license.

A future reviewer should use the above checks as prompts, not automatic scores. Do not report unchecked items as completed.
