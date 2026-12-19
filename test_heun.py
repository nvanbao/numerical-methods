import math
import unittest

from heun import heun


class TestHeun(unittest.TestCase):
    def test_exponential_growth(self):
        # y' = y, y(0) = 1 => y(1) = e
        res = heun(lambda x, y: y, 0, 1, 0.01, 100)
        self.assertAlmostEqual(res, math.e, places=4)

    def test_linear_ode_exact(self):
        # y' = 2x, y(0) = 0 => y(2) = 4
        res = heun(lambda x, y: 2 * x, 0, 0, 0.5, 4)
        self.assertAlmostEqual(res, 4.0, places=10)

    def test_invalid_n_raises(self):
        with self.assertRaises(ValueError):
            heun(lambda x, y: y, 0, 1, 0.1, 0)


if __name__ == "__main__":
    unittest.main()
