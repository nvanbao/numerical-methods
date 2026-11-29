import unittest

from false_position import false_position


class TestFalsePosition(unittest.TestCase):
    def test_cubic_root(self):
        root, _ = false_position(lambda x: x**3 - x - 2, 1, 2)
        self.assertAlmostEqual(root, 1.521380, places=4)
