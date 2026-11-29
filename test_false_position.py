import unittest

from false_position import false_position


class TestFalsePosition(unittest.TestCase):
    def test_cubic_root(self):
        root, _ = false_position(lambda x: x**3 - x - 2, 1, 2)
        self.assertAlmostEqual(root, 1.521380, places=4)

    def test_sqrt_two(self):
        root, _ = false_position(lambda x: x**2 - 2, 1, 2)
        self.assertAlmostEqual(root, 2 ** 0.5, places=4)

    def test_linear_function_converges_in_one_step(self):
        root, iters = false_position(lambda x: 2 * x - 3, 0, 5)
        self.assertAlmostEqual(root, 1.5, places=8)
        self.assertEqual(iters, 1)

    def test_root_at_endpoint(self):
        root, iters = false_position(lambda x: x - 1, 1, 3)
        self.assertEqual(root, 1)
        self.assertEqual(iters, 0)

    def test_same_sign_raises(self):
        with self.assertRaises(ValueError):
            false_position(lambda x: x**2 + 1, 0, 1)

    def test_invalid_interval_raises(self):
        with self.assertRaises(ValueError):
            false_position(lambda x: x - 1, 2, 0)

    def test_invalid_tol_raises(self):
        with self.assertRaises(ValueError):
            false_position(lambda x: x - 1, 0, 2, tol=0)

    def test_max_iter_limit(self):
        _, iters = false_position(lambda x: x**3 - x - 2, 1, 2, tol=1e-15, max_iter=2)
        self.assertEqual(iters, 2)


if __name__ == "__main__":
    unittest.main()
