import math
import unittest

from central_diff import central_diff, second_derivative


class TestCentralDiff(unittest.TestCase):
    def test_first_derivative_sin(self):
        self.assertAlmostEqual(central_diff(math.sin, 0.0), 1.0, places=8)
        self.assertAlmostEqual(central_diff(math.sin, math.pi / 3), 0.5, places=8)

    def test_second_derivative_quadratic(self):
        # f(x) = 3x^2 + 2x + 1 => f''(x) = 6
        self.assertAlmostEqual(second_derivative(lambda x: 3 * x**2 + 2 * x + 1, 2.0), 6.0, places=5)

    def test_invalid_h_raises(self):
        with self.assertRaises(ValueError):
            central_diff(math.sin, 0.0, h=0)
        with self.assertRaises(ValueError):
            second_derivative(math.sin, 0.0, h=-1e-4)


if __name__ == "__main__":
    unittest.main()
