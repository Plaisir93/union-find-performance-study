"""Unit tests for Kruskal's minimum spanning tree algorithm."""

import unittest

from src.kruskal import kruskal, kruskal_presorted
from src.union_find import UF_VERSIONS


class TestKruskal(unittest.TestCase):

    def test_known_mst(self):
        edges = [
            (1, 0, 1),
            (2, 1, 2),
            (3, 2, 3),
            (4, 0, 3),
            (5, 0, 2),
        ]

        for name, cls in UF_VERSIONS.items():
            with self.subTest(version=name):
                cost, tree, _ = kruskal(4, edges, cls)
                self.assertEqual(cost, 6)
                self.assertEqual(len(tree), 3)

    def test_single_vertex(self):
        for name, cls in UF_VERSIONS.items():
            with self.subTest(version=name):
                cost, tree, _ = kruskal(1, [], cls)
                self.assertEqual(cost, 0)
                self.assertEqual(len(tree), 0)

    def test_disconnected_graph(self):
        edges = [(1, 0, 1), (2, 2, 3)]

        for name, cls in UF_VERSIONS.items():
            with self.subTest(version=name):
                cost, tree, _ = kruskal(4, edges, cls)
                self.assertEqual(cost, 3)
                self.assertEqual(len(tree), 2)

    def test_cycle_exclusion(self):
        edges = [(1, 0, 1), (2, 1, 2), (3, 0, 2)]

        for name, cls in UF_VERSIONS.items():
            with self.subTest(version=name):
                cost, tree, _ = kruskal(3, edges, cls)
                self.assertEqual(cost, 3)
                self.assertEqual(len(tree), 2)

    def test_unsorted_edges(self):
        edges = [(5, 0, 2), (2, 1, 2), (1, 0, 1)]

        for name, cls in UF_VERSIONS.items():
            with self.subTest(version=name):
                cost, tree, _ = kruskal(3, edges, cls)
                self.assertEqual(cost, 3)
                self.assertEqual(len(tree), 2)

    def test_presorted_consistency(self):
        edges = [(3, 0, 2), (1, 0, 1), (2, 1, 2)]

        for name, cls in UF_VERSIONS.items():
            with self.subTest(version=name):
                cost, tree, _ = kruskal(3, edges, cls)

                sorted_cost, count, _ = kruskal_presorted(
                    3, sorted(edges), cls
                )

                self.assertEqual(cost, sorted_cost)
                self.assertEqual(len(tree), count)


if __name__ == "__main__":
    unittest.main()
