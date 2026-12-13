"""Regression checks for the formula, data file and exact geometry."""

import unittest
from itertools import combinations
from math import comb
from pathlib import Path

if __package__:
    from .count_triangles import triangle_count
    from .verify_triangles_exact import intersection, supporting_lines, triangle_line_triples
    from .verify_triangles_incidence import build_incidence, triangle_point_triples
else:
    from count_triangles import triangle_count
    from verify_triangles_exact import intersection, supporting_lines, triangle_line_triples
    from verify_triangles_incidence import build_incidence, triangle_point_triples


FIRST_TEN = (16, 183, 698, 1753, 3528, 6251, 10078, 15213, 21848, 30163)


class TriangleCountsTests(unittest.TestCase):
    def test_initial_terms(self):
        self.assertEqual(tuple(triangle_count(n) for n in range(1, 11)), FIRST_TEN)

    def test_b_file(self):
        path = Path(__file__).with_name("data") / "triangle_counts.txt"
        rows = path.read_text(encoding="utf-8").splitlines()
        self.assertGreaterEqual(len(rows), 1000)
        for n, row in enumerate(rows, start=1):
            self.assertEqual(tuple(map(int, row.split())), (n, triangle_count(n)))

    def test_binomial_identity_and_recurrence(self):
        counts = {n: triangle_count(n) for n in range(1, 1001)}
        for n, count in counts.items():
            concurrency = 6 * n - 5 + 12 * (n % 5 == 0)
            self.assertEqual(count + concurrency, comb(6 * n, 3) - 3 * comb(2 * n + 1, 3), n)
        for n in range(9, 1001):
            self.assertEqual(
                counts[n],
                3 * counts[n - 1] - 3 * counts[n - 2] + counts[n - 3]
                + counts[n - 5] - 3 * counts[n - 6] + 3 * counts[n - 7] - counts[n - 8],
                n,
            )

    def test_exact_triangle_sets_agree(self):
        for n in (1, 2, 3, 5):
            with self.subTest(n=n):
                _, lines = supporting_lines(n)
                intersections = {
                    (i, j): intersection(lines[i], lines[j])
                    for i, j in combinations(range(len(lines)), 2)
                }
                by_lines = [
                    frozenset((intersections[i, j], intersections[i, k], intersections[j, k]))
                    for i, j, k in triangle_line_triples(lines)
                ]

                graph = build_incidence(n)
                by_cliques = [
                    frozenset(graph.points[index] for index in triple)
                    for triple in triangle_point_triples(graph)
                ]
                self.assertEqual(len(by_lines), FIRST_TEN[n - 1])
                self.assertEqual(len(by_cliques), len(by_lines))
                self.assertEqual(len(set(by_lines)), len(by_lines))
                self.assertEqual(set(by_lines), set(by_cliques))

    def test_median_incidence(self):
        graph = build_incidence(1)
        self.assertEqual(len(graph.points), 7)
        self.assertEqual(graph.edge_count, 18)
        self.assertEqual(tuple(map(len, graph.points_on_lines)), (3,) * 6)


if __name__ == "__main__":
    unittest.main()
