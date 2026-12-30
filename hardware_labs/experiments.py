"""Original pedagogical models; no QPU credentials or unpublished research code."""
from __future__ import annotations
import math
from collections import deque
from itertools import product
import numpy as np

I = np.eye(2, dtype=complex)
X = np.array([[0, 1], [1, 0]], dtype=complex)
H = np.array([[1, 1], [1, -1]], dtype=complex) / np.sqrt(2)
SX = .5 * np.array([[1+1j, 1-1j], [1-1j, 1+1j]])
def rz(theta):
    return np.diag([np.exp(-1j*theta/2), np.exp(1j*theta/2)])

def coherence(t_us, t1_us, t2_us):
    """Remaining excited population and transverse amplitude at zero temperature."""
    t = np.asarray(t_us, dtype=float)
    if t1_us <= 0 or t2_us <= 0 or t2_us > 2*t1_us or np.any(t < 0):
        raise ValueError("Require t>=0, T1,T2>0 and T2<=2*T1 for this model")
    return np.exp(-t/t1_us), np.exp(-t/t2_us)

def thermal_channel(rho, t_us, t1_us, t2_us):
    """Single-qubit zero-temperature amplitude damping plus pure dephasing."""
    rho = np.asarray(rho, dtype=complex)
    if rho.shape != (2,2):
        raise ValueError("Expected a 2x2 density matrix")
    a, b = coherence(t_us,t1_us,t2_us)
    return np.array([[rho[0,0]+(1-a)*rho[1,1], b*rho[0,1]],
                     [b*rho[1,0], a*rho[1,1]]], dtype=complex)

def platform_metrics(profile, n_layers=30):
    """Illustrative serial 2q-only workload. No parallelism or calibrated device claim."""
    duration = n_layers * profile['gate_us']
    a,b = coherence(duration,profile['t1_us'],profile['t2_us'])
    return {'duration_us':duration, 'population_retention':float(a),
            'coherence_retention':float(b),
            'independent_no_gate_fault_proxy':(1-profile['gate_error'])**n_layers}

def shortest_path(n, edges, src, dst):
    if not 0<=src<n or not 0<=dst<n or src==dst:
        raise ValueError("Invalid endpoints")
    graph={i:[] for i in range(n)}
    for a,b in edges:
        if a==b or not 0<=a<n or not 0<=b<n:
            raise ValueError("Invalid edge")
        graph[a].append(b); graph[b].append(a)
    q=deque([[src]]); seen={src}
    while q:
        path=q.popleft()
        if path[-1]==dst: return path
        for nxt in sorted(graph[path[-1]]):
            if nxt not in seen:
                seen.add(nxt); q.append(path+[nxt])
    raise ValueError("No path between qubits")

def swap_as_cx(a,b):
    return [('cx',a,b),('cx',b,a),('cx',a,b)]

def route_cx(n, edges, control, target):
    """Move the control along a shortest path, execute, then restore the logical layout.
    Assumes symmetric CX connectivity; a teaching strategy, not a production optimizer.
    """
    path=shortest_path(n,edges,control,target)
    swaps=list(zip(path[:-2],path[1:-1]))
    gates=[g for a,b in swaps for g in swap_as_cx(a,b)]
    gates.append(('cx',path[-2],path[-1]))
    gates.extend(g for a,b in reversed(swaps) for g in swap_as_cx(a,b))
    return gates

def native_h(q):
    return [('rz',q,math.pi/2),('sx',q),('rz',q,math.pi/2)]

def gate_matrix(n, gate):
    """q0 is the leftmost (most-significant) bit; chronological gates multiply on left."""
    kind,*args=gate
    if n<1 or not 0<=args[0]<n: raise ValueError('Invalid qubit')
    if kind=='cx':
        c,t=args
        if not 0<=t<n or c==t: raise ValueError('Invalid CX')
        mat=np.zeros((2**n,2**n), complex)
        for i in range(2**n):
            j=i ^ (1<<(n-1-t)) if i & (1<<(n-1-c)) else i
            mat[j,i]=1
        return mat
    q=args[0]
    single={'h':H,'x':X,'sx':SX}.get(kind)
    if kind=='rz': single=rz(args[1])
    if single is None: raise ValueError(f'Unknown gate {kind}')
    result=np.array([[1]],dtype=complex)
    for i in range(n): result=np.kron(result,single if i==q else I)
    return result

def unitary(n, gates):
    result=np.eye(2**n,dtype=complex)
    for gate in gates: result=gate_matrix(n,gate)@result
    return result

def equivalent_up_to_phase(a,b,atol=1e-10):
    inner=np.vdot(b,a)
    return abs(inner)>0 and bool(np.allclose(a,inner/abs(inner)*b,atol=atol,rtol=0))

def circuit_metrics(n,gates,edges=None,gate_error=.01):
    """ASAP dependency layers (unit duration), counts, independent-CX no-fault proxy."""
    layers=[0]*n; cx=0
    allowed=None if edges is None else {frozenset(e) for e in edges}
    for kind,*args in gates:
        qs=args[:2] if kind=='cx' else args[:1]
        if kind=='cx':
            cx+=1
            if allowed is not None and frozenset(qs) not in allowed:
                raise ValueError('Illegal two-qubit edge')
        layer=max(layers[q] for q in qs)+1
        for q in qs: layers[q]=layer
    return {'gate_count':len(gates),'cx_count':cx,'depth_layers':max(layers),
            'no_cx_fault_proxy':(1-gate_error)**cx}

def readout_matrix(e01,e10):
    """A[y,x]=P(measured y|prepared x); errors e01=P(1|0), e10=P(0|1)."""
    if not 0<=e01<=1 or not 0<=e10<=1: raise ValueError("Invalid readout probabilities")
    return np.array([[1-e01,e10],[e01,1-e10]])

def readout_correct(observed, matrix):
    """Linear inversion; may yield negative or >1 entries with finite shot noise."""
    return np.linalg.solve(matrix,np.asarray(observed,dtype=float))

def repetition_failure(p):
    """Exactly two or three independent bit flips, with ideal majority decoding."""
    if not 0<=p<=1: raise ValueError("p must be a probability")
    return 3*p*p-2*p**3

def syndrome(bits):
    a,b,c=bits
    return a^b,b^c

def correct_repetition(bits):
    mapping={(1,0):0,(1,1):1,(0,1):2}
    corrected=list(bits)
    s=syndrome(corrected)
    if s in mapping: corrected[mapping[s]]^=1
    return tuple(corrected)

def simulate_repetition(p,shots=100_000,seed=123):
    if shots<1 or not 0<=p<=1: raise ValueError('Invalid shots or probability')
    flips=np.random.default_rng(seed).random((shots,3))<p
    errors=int((flips.sum(axis=1)>=2).sum())
    return errors, errors/shots

def wilson_interval(successes,n,z=1.959963984540054):
    if not 0<=successes<=n or n<1: raise ValueError("Invalid binomial counts")
    p=successes/n; denom=1+z*z/n
    center=(p+z*z/(2*n))/denom
    half=z*math.sqrt(p*(1-p)/n+z*z/(4*n*n))/denom
    return max(0.,center-half),min(1.,center+half)
