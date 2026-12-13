import unittest

from secant import secant


class TestSecant(unittest.TestCase):
    def test_cubic_root(self):
        root, _ = secant(lambda x: x**3 - x - 2, 1, 2)
        self.assertAlmostEqual(root, 1.521380, places=4)

    def test_sqrt_two(self):
        root, _ = secant(lambda x: x**2 - 2, 1, 2)
        self.assertAlmostEqual(root, 2**0.5, places=4)

    def test_zero_denominator_raises(self):
        with self.assertRaises(ValueError):
            secant(lambda x: 5, 1, 2)

    def test_invalid_tol_raises(self):
        with self.assertRaises(ValueError):
            secant(lambda x: x - 1, 0, 2, tol=0)

    def test_max_iter_limit(self):
        _, iters = secant(lambda x: x**3 - x - 2, 1, 2, tol=1e-15, max_iter=2)
        self.assertEqual(iters, 2)


if __name__ == "__main__":
    unittest.main()
