# Module 2 — Quantum Compilation and Transpilation

**Commitment:** 120 minutes | **Prerequisite:** multi-qubit operations and Module 1

## Problem statement

A logically correct circuit need not be executable. Hardware may support only a particular gate set and a restricted graph of permitted two-qubit operations. Compilation must preserve the computation while honouring these constraints. We will test correctness independently of cost: exact matrix equivalence for small circuits, then gate count, dependency depth and a clearly bounded no-fault proxy.

## 1. The compilation contract (20 min)

A virtual or logical circuit wire is not necessarily the physical qubit on which a gate is executed. A **layout** maps logical qubits to physical qubits. An interaction is legal only when the hardware supports the gate on the specified ordered or unordered pair. Routing introduces operations to allow interactions between nonadjacent qubits; translation converts operations to the supported native gate basis; optimization removes unnecessary operations or searches for lower-cost decompositions; scheduling assigns operations to available time and resources.

This separation helps a compiler engineer diagnose failure. A circuit may use legal gate names but illegal edges. A circuit may also be topologically legal while acting on the wrong logical qubits because a final layout permutation was not accounted for. Scheduling and control limitations such as alignment, simultaneous gate conflicts, and timing constraints may require additional transformations. IBM's transpiler has initialization, layout, routing, translation, optimization and scheduling stages; see [R3–R4](../REFERENCES.md).

## 2. Native gates, algebraic equivalence and basis convention (25 min)

Use q0 as the most-significant index in a computational basis string. For three wires, the ordering is |000>, |001>, …, |111>. This convention differs from some software display conventions, so label every result. Chronologically applying A then B to a column vector gives BA|psi>.

A SWAP exchanges two quantum states; it can be decomposed into three alternating CNOT gates:

`SWAP(a,b) = CX(a,b); CX(b,a); CX(a,b)`

where the list is in temporal order. This assumes both gate orientations are implementable; hardware with directed interactions needs additional synthesis. A Hadamard can be expressed using Rz and sqrt(X), up to global phase; our convention is:

`Rz(pi/2); SX; Rz(pi/2)`

where `Rz(theta)=diag(exp(-i theta/2), exp(i theta/2))` and SX is the standard square-root-of-X matrix. The exercise verifies this numerically. The global phase is not observable for an isolated complete circuit, but it must be tracked if the operation is later controlled. Equality of probabilities on |000> alone is not sufficient to establish unitary equivalence: two distinct operations may agree on that input.

## 3. Layout and routing worked example (25 min)

Logical sequence: H on q0, CX(q0,q2), CX(q2,q1). The complete three-vertex graph supports every pair. Our other graph is a line 0—1—2; CX(0,2) is illegal.

Use an intentionally simple restoration strategy:
1. Exchange physical positions 0 and 1 with a SWAP.
2. Apply the desired CX from physical 1 (now carrying logical 0) to physical 2.
3. Undo the SWAP, restoring the original logical-to-physical mapping.
4. Apply CX(2,1), which is directly supported.

Because the final mapping is restored, compare the entire compiler output to the original unitary without a permutation correction. A real optimizer may maintain the current layout, choose different initial placements, or use alternative decompositions to reduce cost. For distance d, the teaching strategy performs 2(d−1) SWAPs plus one CX, so the relevant routed CX counts become 6(d−1)+1. This formula is a cost of this specific algorithm, not a lower bound for general quantum compilation.

### What depth means

Count of gates is not the same as depth. A circuit dependency graph allows operations on disjoint qubits to execute concurrently. Our depth calculation uses unit-duration layers with no extra hardware constraints; it is neither pulse duration nor wall-clock runtime. In real scheduling, one-qubit, two-qubit, readout and idle delays may have very different durations. An error-aware compiler may favor a longer path of higher-quality gates over fewer gates on poorly calibrated edges.

| Cost metric | Interpretation | Limitation |
|---|---|---|
| Total gate count | Number of native operations in the constructed circuit | Does not distinguish gate durations/quality |
| Two-qubit count | Proxy for cost of interaction-heavy operations | Error mechanisms and native gate types vary |
| Dependency depth | Minimum layers for this sequence with unit duration and disjoint-resource assumption | Not a timed schedule |
| (1−e)^N | Independent no-CX-fault proxy | Not observed fidelity, no coherent errors or readout model |

## 4. Guided lab (35 min)

Open [Lab 2](../labs/02_compilation.ipynb). Verify the two native circuits with the complete unitary matrix, not just one state. Inspect the coupling-map check, then compare gate counts, CX counts and depth. Repeat on a four-qubit line with endpoints 0 and 3. Compare the resulting CX count with the derived formula.

![Routing costs in synthetic topologies](../results/routing_metrics.png)

**Optional implementation bridge:** Qiskit accepts a coupling map, basis gates and transpiler seed; use its official documentation [R3–R5](../REFERENCES.md). Record version, directionality, initial/final layout, basis, seed and optimization level in your own independent experiment. If a compiler produces a nontrivial final permutation, handle it before assessing equivalence. The local exercise is framework-independent and does not claim a tested Qiskit execution.

## 5. Assessment and reflection (15 min)

Correct an illegal routed circuit, state its final mapping, show an equivalence check, and explain why a gate-count improvement is not necessarily a reliable physical advantage. Submit the generated cost table and a short explanation of two real-backend properties absent from the teaching model. Compare proposed optimizations on semantics before making performance claims.
