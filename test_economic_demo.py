import unittest
import numpy as np
from economic_demo import net_value,synthetic_data,fit_models
class TestDemo(unittest.TestCase):
    def test_units(self): self.assertAlmostEqual(net_value(40,2,60,1,0,0,0),40)
    def test_cost(self): self.assertAlmostEqual(net_value(40,2,60,1,0,0,5),35)
    def test_failure(self): self.assertLess(net_value(40,2,60,.5),net_value(40,2,60,1))
    def test_invalid(self):
        with self.assertRaises(ValueError): net_value(40,2,60,1.2)
    def test_reproducible(self): self.assertTrue(synthetic_data().equals(synthetic_data()))
    def test_models(self):
        for fit in fit_models(synthetic_data()).values(): self.assertTrue(np.isfinite(fit.params).all()); self.assertEqual(fit.cov_type,'HC3')
if __name__=='__main__': unittest.main()
