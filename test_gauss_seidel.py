import unittest

from gauss_seidel import gauss_seidel
from jacobi import jacobi


class TestGaussSeidel(unittest.TestCase):
    def test_converges_faster_than_jacobi(self):
        A = [[10, 1, 2], [1, 10, 3], [2, 2, 10]]
        b = [10, 18, -4]
        sol, gs_iters = gauss_seidel(A, b)
        _, jacobi_iters = jacobi(A, b)
        self.assertLess(gs_iters, jacobi_iters)
        self.assertAlmostEqual(sol[0], 1.0, places=5)
        self.assertAlmostEqual(sol[1], 2.0, places=5)
        self.assertAlmostEqual(sol[2], -1.0, places=5)

    def test_zero_diagonal_raises(self):
        with self.assertRaises(ValueError):
            gauss_seidel([[0, 1], [1, 2]], [1, 2])

    def test_dimension_mismatch_raises(self):
        with self.assertRaises(ValueError):
            gauss_seidel([[2, 1], [1, 2]], [1])
        with self.assertRaises(ValueError):
            gauss_seidel([[2, 1], [1, 2]], [1, 2], x0=[0])

    def test_max_iter_respected(self):
        _, iters = gauss_seidel([[10, 1, 2], [1, 10, 3], [2, 2, 10]], [10, 18, -4], tol=1e-12, max_iter=2)
        self.assertEqual(iters, 2)


if __name__ == "__main__":
    unittest.main()
