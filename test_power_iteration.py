import unittest

from power_iteration import power_iteration


class TestPowerIteration(unittest.TestCase):
    def test_symmetric_2x2(self):
        # [[2, 1], [1, 2]] có trị riêng trội là 3
        val, vec = power_iteration([[2, 1], [1, 2]])
        self.assertAlmostEqual(val, 3.0, places=5)
        self.assertAlmostEqual(abs(vec[0]), abs(vec[1]), places=4)

    def test_diagonal_matrix(self):
        val, _ = power_iteration([[5, 0, 0], [0, 2, 0], [0, 0, 1]])
        self.assertAlmostEqual(val, 5.0, places=5)

    def test_non_square_raises(self):
        with self.assertRaises(ValueError):
            power_iteration([[1, 2, 3], [4, 5, 6]])

    def test_invalid_tol_raises(self):
        with self.assertRaises(ValueError):
            power_iteration([[1, 0], [0, 1]], tol=0)


if __name__ == "__main__":
    unittest.main()
