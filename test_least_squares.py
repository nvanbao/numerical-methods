import unittest

from least_squares import fit_line


class TestFitLine(unittest.TestCase):
    def test_perfect_line(self):
        a, b, r2 = fit_line([0, 1, 2, 3], [1, 3, 5, 7])
        self.assertAlmostEqual(a, 2.0, places=8)
        self.assertAlmostEqual(b, 1.0, places=8)
        self.assertAlmostEqual(r2, 1.0, places=8)

    def test_noisy_data(self):
        # tính tay: mean_x = 3, mean_y = 3.64, Sxy = 7.5, Sxx = 10 => a = 0.75, b = 1.39
        a, b, r2 = fit_line([1, 2, 3, 4, 5], [2.2, 2.8, 3.6, 4.5, 5.1])
        self.assertAlmostEqual(a, 0.75, places=8)
        self.assertAlmostEqual(b, 1.39, places=8)
        self.assertGreater(r2, 0.99)

    def test_negative_slope(self):
        a, b, _ = fit_line([0, 1, 2], [4, 2, 0])
        self.assertAlmostEqual(a, -2.0, places=8)
        self.assertAlmostEqual(b, 4.0, places=8)

    def test_horizontal_line(self):
        a, b, r2 = fit_line([1, 2, 3], [5, 5, 5])
        self.assertAlmostEqual(a, 0.0, places=8)
        self.assertAlmostEqual(b, 5.0, places=8)
        self.assertEqual(r2, 1.0)

    def test_two_points(self):
        a, b, _ = fit_line([1, 3], [2, 6])
        self.assertAlmostEqual(a, 2.0, places=8)
        self.assertAlmostEqual(b, 0.0, places=8)

    def test_length_mismatch_raises(self):
        with self.assertRaises(ValueError):
            fit_line([1, 2, 3], [1, 2])

    def test_too_few_points_raises(self):
        with self.assertRaises(ValueError):
            fit_line([1], [2])

    def test_identical_x_raises(self):
        with self.assertRaises(ValueError):
            fit_line([2, 2, 2], [1, 2, 3])


if __name__ == "__main__":
    unittest.main()
