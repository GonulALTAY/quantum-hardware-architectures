import unittest
import numpy as np
from itertools import product
from hardware_labs.experiments import *
class TestHardwareLabs(unittest.TestCase):
    def test_zero_time(self):
        self.assertEqual(tuple(coherence(0,60,80)),(1.,1.))
    def test_decay_constants(self):
        self.assertAlmostEqual(coherence(60,60,80)[0],np.exp(-1))
        self.assertAlmostEqual(coherence(80,60,80)[1],np.exp(-1))
    def test_nonphysical_t2(self):
        with self.assertRaises(ValueError): coherence(1,30,61)
    def test_channel_trace_psd_and_hermiticity(self):
        for t in [0,1,50,10000]:
            rho=thermal_channel(np.ones((2,2))/2,t,60,80)
            self.assertAlmostEqual(np.trace(rho),1)
            np.testing.assert_allclose(rho,rho.conj().T)
            self.assertGreaterEqual(np.linalg.eigvalsh(rho).min(),-1e-12)
    def test_channel_ground_state(self):
        np.testing.assert_allclose(thermal_channel([[1,0],[0,0]],50,60,80),[[1,0],[0,0]])
    def test_native_h(self):
        self.assertTrue(equivalent_up_to_phase(unitary(1,native_h(0)),H))
    def test_routing_all_basis_states(self):
        for n in [3,4]:
            edges=[(i,i+1) for i in range(n-1)]
            for c,t in product(range(n),repeat=2):
                if c==t: continue
                routed=route_cx(n,edges,c,t)
                self.assertTrue(equivalent_up_to_phase(unitary(n,routed),unitary(n,[('cx',c,t)])))
                self.assertEqual(circuit_metrics(n,routed,edges)['cx_count'],6*(abs(c-t)-1)+1)
    def test_disconnected(self):
        with self.assertRaises(ValueError): route_cx(3,[(0,1)],0,2)
    def test_illegal_edge_detected(self):
        with self.assertRaises(ValueError): circuit_metrics(3,[('cx',0,2)],[(0,1),(1,2)])
    def test_parallel_depth(self):
        self.assertEqual(circuit_metrics(4,[('cx',0,1),('cx',2,3)])['depth_layers'],1)
    def test_readout_matrix(self):
        a=readout_matrix(.04,.1); true=np.array([.25,.75])
        np.testing.assert_allclose(a.sum(axis=0),[1,1])
        np.testing.assert_allclose(readout_correct(a@true,a),true)
    def test_single_bit_flip_syndrome(self):
        for bit in [0,1]:
            for i in range(3):
                bits=[bit]*3;bits[i]^=1
                self.assertEqual(correct_repetition(bits),(bit,)*3)
    def test_double_flip_not_correctable(self):
        self.assertEqual(correct_repetition((1,1,0)),(1,1,1))
    def test_repetition_exact(self):
        self.assertAlmostEqual(repetition_failure(.1),.028)
        self.assertEqual(repetition_failure(0),0)
        self.assertEqual(repetition_failure(.5),.5)
    def test_repetition_simulation_seed(self):
        self.assertEqual(simulate_repetition(.1,1000,42),simulate_repetition(.1,1000,42))
        n=100000;k,p=simulate_repetition(.1,n,42)
        self.assertLess(abs(p-.028),.003)
    def test_wilson_interval(self):
        lo,hi=wilson_interval(0,1000)
        self.assertAlmostEqual(lo,0.)
        self.assertGreater(hi,0.)
        self.assertLessEqual(hi,1.)
if __name__=='__main__': unittest.main()
