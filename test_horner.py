import unittest

from horner import horner_eval


class TestHornerEval(unittest.TestCase):
    def test_cubic_polynomial(self):
        # 2x^3 - 6x^2 + 2x - 1 tại x = 3 => 5
        self.assertEqual(horner_eval([2, -6, 2, -1], 3), 5.0)

    def test_constant_polynomial(self):
        self.assertEqual(horner_eval([7], 10), 7.0)

    def test_empty_coeffs_raises(self):
        with self.assertRaises(ValueError):
            horner_eval([], 2)


if __name__ == "__main__":
    unittest.main()
