"""Unit tests for all four Union-Find implementations."""

import unittest

from src.union_find import UF_VERSIONS


class TestUnionFind(unittest.TestCase):

    def test_initialization(self):
        for name, cls in UF_VERSIONS.items():
            with self.subTest(version=name):
                uf = cls(5)
                for i in range(5):
                    self.assertEqual(uf.find(i), i)

    def test_union(self):
        for name, cls in UF_VERSIONS.items():
            with self.subTest(version=name):
                uf = cls(5)
                self.assertTrue(uf.union(0, 1))
                self.assertEqual(uf.find(0), uf.find(1))

    def test_transitive_connectivity(self):
        for name, cls in UF_VERSIONS.items():
            with self.subTest(version=name):
                uf = cls(5)
                uf.union(0, 1)
                uf.union(1, 2)
                self.assertEqual(uf.find(0), uf.find(2))

    def test_disconnected_sets(self):
        for name, cls in UF_VERSIONS.items():
            with self.subTest(version=name):
                uf = cls(5)
                uf.union(0, 1)
                self.assertNotEqual(uf.find(0), uf.find(3))

    def test_redundant_union(self):
        for name, cls in UF_VERSIONS.items():
            with self.subTest(version=name):
                uf = cls(5)
                self.assertTrue(uf.union(0, 1))
                self.assertFalse(uf.union(0, 1))

    def test_self_union(self):
        for name, cls in UF_VERSIONS.items():
            with self.subTest(version=name):
                uf = cls(5)
                self.assertFalse(uf.union(0, 0))

    def test_performance_counters(self):
        for name, cls in UF_VERSIONS.items():
            with self.subTest(version=name):
                uf = cls(5)
                self.assertEqual(uf.steps, 0)
                self.assertEqual(uf.finds, 0)

                uf.find(0)

                self.assertEqual(uf.finds, 1)
                self.assertEqual(uf.steps, 0)


if __name__ == "__main__":
    unittest.main()
