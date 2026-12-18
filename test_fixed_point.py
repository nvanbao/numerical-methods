import math
import unittest

from fixed_point import fixed_point


class TestFixedPoint(unittest.TestCase):
    def test_cos_fixed_point(self):
        root, _ = fixed_point(math.cos, 0.5, tol=1e-6)
        self.assertAlmostEqual(root, 0.739085, places=4)

    def test_linear_contraction(self):
        # x = 0.5 * x + 1 => x = 2
        root, _ = fixed_point(lambda x: 0.5 * x + 1, 0.0, tol=1e-8)
        self.assertAlmostEqual(root, 2.0, places=6)

    def test_invalid_tol_raises(self):
        with self.assertRaises(ValueError):
            fixed_point(math.cos, 0.5, tol=0)

    def test_max_iter_limit(self):
        _, iters = fixed_point(math.cos, 0.5, tol=1e-15, max_iter=3)
        self.assertEqual(iters, 3)


if __name__ == "__main__":
    unittest.main()
