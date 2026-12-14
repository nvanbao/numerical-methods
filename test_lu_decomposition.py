import unittest

from lu_decomposition import lu_solve


class TestLUDecomposition(unittest.TestCase):
    def test_3x3_system(self):
        A = [[2, 1, -1], [-3, -1, 2], [-2, 1, 2]]
        b = [8, -11, -3]
        x = lu_solve(A, b)
        for got, exp in zip(x, [2.0, 3.0, -1.0]):
            self.assertAlmostEqual(got, exp, places=8)

    def test_identity_matrix(self):
        A = [[1, 0], [0, 1]]
        b = [5, -2]
        self.assertEqual(lu_solve(A, b), [5.0, -2.0])

    def test_singular_matrix_raises(self):
        with self.assertRaises(ValueError):
            lu_solve([[0, 1], [1, 2]], [1, 2])

    def test_dimension_mismatch_raises(self):
        with self.assertRaises(ValueError):
            lu_solve([[1, 2], [3, 4]], [1])


if __name__ == "__main__":
    unittest.main()
