import unittest

from jacobi import jacobi


class TestJacobi(unittest.TestCase):
    def test_converges_on_diagonally_dominant_system(self):
        A = [[10, 1, 2], [1, 10, 3], [2, 2, 10]]
        b = [10, 18, -4]
        sol, iters = jacobi(A, b)
        self.assertGreater(iters, 0)
        self.assertAlmostEqual(sol[0], 1.0, places=5)
        self.assertAlmostEqual(sol[1], 2.0, places=5)
        self.assertAlmostEqual(sol[2], -1.0, places=5)

    def test_diagonal_matrix_converges_in_one_step(self):
        sol, iters = jacobi([[2, 0], [0, 4]], [6, 12], x0=[3.0, 3.0])
        self.assertEqual(iters, 1)
        self.assertEqual(sol, [3.0, 3.0])

    def test_zero_diagonal_raises(self):
        with self.assertRaises(ValueError):
            jacobi([[0, 1], [1, 2]], [1, 2])

    def test_non_square_matrix_raises(self):
        with self.assertRaises(ValueError):
            jacobi([[1, 2, 3], [4, 5, 6]], [1, 2])

    def test_dimension_mismatch_raises(self):
        with self.assertRaises(ValueError):
            jacobi([[2, 1], [1, 2]], [1])
        with self.assertRaises(ValueError):
            jacobi([[2, 1], [1, 2]], [1, 2], x0=[0])

    def test_max_iter_respected(self):
        _, iters = jacobi([[10, 1, 2], [1, 10, 3], [2, 2, 10]], [10, 18, -4], tol=1e-12, max_iter=3)
        self.assertEqual(iters, 3)


if __name__ == "__main__":
    unittest.main()
