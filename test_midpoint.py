import math
import unittest

from midpoint import midpoint_rule


class TestMidpointRule(unittest.TestCase):
    def test_linear_function_is_exact(self):
        # Tích phân (2x + 1) từ 0 đến 3 = 12
        res = midpoint_rule(lambda x: 2 * x + 1, 0, 3, 1)
        self.assertAlmostEqual(res, 12.0, places=10)

    def test_sin_integral(self):
        res = midpoint_rule(math.sin, 0, math.pi, 100)
        self.assertAlmostEqual(res, 2.0, places=3)

    def test_invalid_n_raises(self):
        with self.assertRaises(ValueError):
            midpoint_rule(lambda x: x, 0, 1, 0)


if __name__ == "__main__":
    unittest.main()
