import unittest
from math import log
import german_gamma as gg


class Core(unittest.TestCase):
    def test_selection(self):
        self.assertEqual(gg.selected([.25,.25,.5],[1,1,0]), (.5,.5,0))
        for mask in ([0,0], [2,1], [1]):
            self.assertRaises(ValueError, gg.selected, [.5,.5], mask)

    def test_shadow(self):
        self.assertAlmostEqual(gg.geometric(1,.5,.5,1), log(4))
        self.assertRaises(ValueError, gg.geometric, 0,1,1,1)
        self.assertEqual(gg.compositional([0,1], [[0,1],[1,0]],
                                          lambda p:p[0]**2), -.5)

    def test_horizon(self):
        args = dict(weights=[.2]*5, tau_shadow=1, tau_point=1, elasticity=1)
        a = gg.audit([1,0],[0,1],[1,0],cf=-2,**args)
        self.assertEqual(a['psi'], 0)
        self.assertAlmostEqual(a['omega'], .4)
        self.assertEqual(a['components']['gap'], 0)
        self.assertEqual(gg.audit([.5,.5],[.5,.5],[.5,.5],dg=0,**args)['omega'],0)
        self.assertRaises(ValueError, gg.audit,[1,0],[0,1],[1,0],**args)
        self.assertRaises(ValueError, gg.js,[1,0],[.1,.2])

    def test_appeal(self):
        out = gg.persistence([.6,.5,.7,.8,.9],.5,correlation=5,step=2)
        self.assertEqual(out, [(True,False),(False,False),(True,False),
                               (True,False),(True,True)])
        self.assertRaises(ValueError, gg.persistence, [.8], .5, k=1)
