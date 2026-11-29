import unittest

from least_squares import fit_line


class TestFitLine(unittest.TestCase):
    def test_perfect_line(self):
        a, b, r2 = fit_line([0, 1, 2, 3], [1, 3, 5, 7])
        self.assertAlmostEqual(a, 2.0, places=8)
        self.assertAlmostEqual(b, 1.0, places=8)
        self.assertAlmostEqual(r2, 1.0, places=8)
