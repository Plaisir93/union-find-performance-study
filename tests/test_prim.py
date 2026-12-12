"""Unit tests for Prim's minimum spanning tree algorithm."""

import unittest

from src.prim import build_adjacency, prim


class TestPrim(unittest.TestCase):

    def test_known_mst(self):
        edges = [
            (1, 0, 1),
            (2, 1, 2),
            (3, 2, 3),
            (4, 0, 3),
            (5, 0, 2),
        ]

        cost, count = prim(4, build_adjacency(4, edges))

        self.assertEqual(cost, 6)
        self.assertEqual(count, 3)

    def test_single_vertex(self):
        cost, count = prim(1, build_adjacency(1, []))

        self.assertEqual(cost, 0)
        self.assertEqual(count, 0)

    def test_disconnected_graph(self):
        edges = [(1, 0, 1), (2, 2, 3)]

        cost, count = prim(4, build_adjacency(4, edges))

        self.assertEqual(cost, 3)
        self.assertEqual(count, 2)

    def test_cycle_exclusion(self):
        edges = [(1, 0, 1), (2, 1, 2), (3, 0, 2)]

        cost, count = prim(3, build_adjacency(3, edges))

        self.assertEqual(cost, 3)
        self.assertEqual(count, 2)

    def test_equal_weights(self):
        edges = [(1, 0, 1), (1, 1, 2), (1, 0, 2)]

        cost, count = prim(3, build_adjacency(3, edges))

        self.assertEqual(cost, 2)
        self.assertEqual(count, 2)

    def test_negative_weights(self):
        edges = [(-3, 0, 1), (-2, 1, 2), (4, 0, 2)]

        cost, count = prim(3, build_adjacency(3, edges))

        self.assertEqual(cost, -5)
        self.assertEqual(count, 2)


if __name__ == "__main__":
    unittest.main()
