import unittest
import numpy as np
from analysis import neighbours


class NeighbourTest(unittest.TestCase):
    def test_no_self_even_under_ties(self):
        nn = neighbours(np.array([[0, 0], [0, 0], [1, 0], [2, 0]]), 2)
        self.assertTrue(all(i not in row for i, row in enumerate(nn)))
        self.assertEqual(nn.shape, (4, 2))
