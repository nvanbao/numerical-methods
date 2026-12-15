import math
import unittest

from simpson38 import simpson38


class TestSimpson38(unittest.TestCase):
    def test_cubic_polynomial_is_exact(self):
        # Tích phân x^3 từ 0 đến 3 = 81/4 = 20.25
        res = simpson38(lambda x: x**3, 0, 3, 3)
        self.assertAlmostEqual(res, 20.25, places=10)

    def test_sin_integral(self):
        res = simpson38(math.sin, 0, math.pi, 99)
        self.assertAlmostEqual(res, 2.0, places=6)

    def test_invalid_n_raises(self):
        with self.assertRaises(ValueError):
            simpson38(lambda x: x, 0, 1, 4)
        with self.assertRaises(ValueError):
            simpson38(lambda x: x, 0, 1, 0)


if __name__ == "__main__":
    unittest.main()
