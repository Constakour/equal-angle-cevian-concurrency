"""Verify small configurations by exact point incidence and graph cliques.

Run with Python and SymPy, passing one or more positive indices n.
"""

import argparse
from dataclasses import dataclass
from itertools import combinations
from time import perf_counter
from typing import Iterator

if __package__:
    from .verify_triangles_exact import (
        Coordinates, IndexTriple, intersection, supporting_lines,
    )
else:
    from verify_triangles_exact import (
        Coordinates, IndexTriple, intersection, supporting_lines,
    )


@dataclass(frozen=True)
class IncidenceGraph:
    points: tuple[Coordinates, ...]
    points_on_lines: tuple[frozenset[int], ...]
    adjacency: tuple[dict[int, int], ...]  # neighbor -> supporting-line index

    @property
    def edge_count(self) -> int:
        return sum(len(neighbors) for neighbors in self.adjacency) // 2


def build_incidence(n: int) -> IncidenceGraph:
    """Canonicalize all intersections and join every pair on each line."""
    _, lines = supporting_lines(n)
    point_indices: dict[Coordinates, int] = {}
    points_on_lines: list[set[int]] = [set() for _ in lines]
    for first, second in combinations(range(len(lines)), 2):
        point = intersection(lines[first], lines[second])
        index = point_indices.setdefault(point, len(point_indices))
        points_on_lines[first].add(index)
        points_on_lines[second].add(index)

    adjacency: tuple[dict[int, int], ...] = tuple({} for _ in point_indices)
    for line, indices in enumerate(points_on_lines):
        for first, second in combinations(sorted(indices), 2):
            adjacency[first][second] = line
            adjacency[second][first] = line

    return IncidenceGraph(
        tuple(point_indices),
        tuple(frozenset(indices) for indices in points_on_lines),
        adjacency,
    )


def triangle_point_triples(graph: IncidenceGraph) -> Iterator[IndexTriple]:
    """Yield every noncollinear three-vertex clique once, in index order."""
    for first, neighbors in enumerate(graph.adjacency):
        for second, line in neighbors.items():
            if second <= first:
                continue
            for third in neighbors.keys() & graph.adjacency[second].keys():
                # The two edges out of first lie on the same line iff collinear.
                if third > second and neighbors[third] != line:
                    yield first, second, third


def count_triangles(n: int) -> int:
    """Count triangles by point incidence without an enumeration formula."""
    return sum(1 for _ in triangle_point_triples(build_incidence(n)))


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("n", type=int, nargs="+", help="positive sequence indices")
    args = parser.parse_args()
    if any(n < 1 for n in args.n):
        parser.error("each n must be positive")

    print("n    points      edges  triangles  seconds")
    for n in args.n:
        start = perf_counter()
        graph = build_incidence(n)
        count = sum(1 for _ in triangle_point_triples(graph))
        print(
            f"{n:2d} {len(graph.points):8d} {graph.edge_count:10d} "
            f"{count:10d} {perf_counter() - start:8.3f}",
            flush=True,
        )


if __name__ == "__main__":
    main()
