import math
import unittest

from romberg import romberg


class TestRomberg(unittest.TestCase):
    def test_sine_integral(self):
        val, steps = romberg(math.sin, 0, math.pi)
        self.assertAlmostEqual(val, 2.0, places=8)
        self.assertLessEqual(steps, 7)

    def test_polynomial_exact(self):
        val, _ = romberg(lambda x: x**3, 0, 2)
        self.assertAlmostEqual(val, 4.0, places=10)

    def test_equal_bounds_returns_zero(self):
        val, steps = romberg(math.cos, 1, 1)
        self.assertEqual(val, 0.0)
        self.assertEqual(steps, 0)

    def test_reversed_bounds_negates_integral(self):
        val, _ = romberg(lambda x: x, 2, 0)
        self.assertAlmostEqual(val, -2.0, places=8)

    def test_invalid_params_raise(self):
        with self.assertRaises(ValueError):
            romberg(math.sin, 0, 1, tol=0)
        with self.assertRaises(ValueError):
            romberg(math.sin, 0, 1, max_steps=0)


if __name__ == "__main__":
    unittest.main()
