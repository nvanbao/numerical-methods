import unittest

from newton_divided_diff import newton_interpolate


class TestNewtonDividedDiff(unittest.TestCase):
    def test_quadratic_exact(self):
        xs = [0, 1, 2, 3]
        ys = [1, 2, 5, 10]  # x^2 + 1
        self.assertAlmostEqual(newton_interpolate(xs, ys, 2.5), 7.25, places=10)

    def test_interpolates_known_nodes(self):
        xs = [-1, 0, 2]
        ys = [3, 1, 9]
        for x, y in zip(xs, ys):
            self.assertAlmostEqual(newton_interpolate(xs, ys, x), y, places=10)

    def test_duplicate_x_raises(self):
        with self.assertRaises(ValueError):
            newton_interpolate([1, 1, 2], [2, 3, 4], 1.5)

    def test_mismatched_lengths_raises(self):
        with self.assertRaises(ValueError):
            newton_interpolate([1, 2], [1], 1.5)


if __name__ == "__main__":
    unittest.main()
