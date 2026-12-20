import unittest

from golden_section import golden_section_search


class TestGoldenSectionSearch(unittest.TestCase):
    def test_quadratic_minimum(self):
        x_min, f_min = golden_section_search(lambda x: (x - 2) ** 2 + 1, 0, 5)
        self.assertAlmostEqual(x_min, 2.0, places=5)
        self.assertAlmostEqual(f_min, 1.0, places=5)

    def test_invalid_interval_raises(self):
        with self.assertRaises(ValueError):
            golden_section_search(lambda x: x**2, 3, 1)

    def test_invalid_tol_raises(self):
        with self.assertRaises(ValueError):
            golden_section_search(lambda x: x**2, -1, 1, tol=0)


if __name__ == "__main__":
    unittest.main()
