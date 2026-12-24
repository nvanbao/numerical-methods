import unittest

from steffensen import steffensen


class TestSteffensen(unittest.TestCase):
    def test_cubic_root(self):
        root, _ = steffensen(lambda x: x**3 - x - 2, 1.5)
        self.assertAlmostEqual(root, 1.521380, places=5)

    def test_sqrt_two(self):
        root, _ = steffensen(lambda x: x**2 - 2, 1.5)
        self.assertAlmostEqual(root, 2**0.5, places=5)

    def test_invalid_tol_raises(self):
        with self.assertRaises(ValueError):
            steffensen(lambda x: x - 1, 0.5, tol=0)


if __name__ == "__main__":
    unittest.main()
