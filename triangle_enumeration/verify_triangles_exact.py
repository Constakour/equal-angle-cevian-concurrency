"""Enumerate triangles by exact determinants of supporting lines.

Run with Python and SymPy, passing one or more positive indices n.
"""

import argparse
from itertools import combinations
from time import perf_counter
from typing import Iterator

from sympy import I, QQ, ZZ, Symbol, cyclotomic_poly, exp, pi
from sympy.polys.domains import AlgebraicField
from sympy.polys.polyclasses import ANP


Coordinates = tuple[ANP, ANP, ANP]
IndexTriple = tuple[int, int, int]


def supporting_lines(n: int) -> tuple[AlgebraicField, tuple[Coordinates, ...]]:
    """Return the field and the lines, ordered sides first, then A, B and C fans.

    The three side equations are u=0, v=0 and w=0. Within each fan,
    lines are ordered by increasing angular offset from AB, BC or CA,
    respectively. Multiply each cevian equation by its sine denominator
    to keep the determinant computations in Z[zeta].
    """
    if n < 1:
        raise ValueError("n must be positive")
    q = 2 * n
    order = 6 * q
    x = Symbol("x")
    field = QQ.algebraic_field((cyclotomic_poly(order, x), exp(2 * pi * I / order)))

    powers = [field.one]
    for _ in range(1, order):
        powers.append(powers[-1] * field.unit)
    sine_numerators = [powers[r] - powers[-r] for r in range(1, q)]
    negative_numerators = [-value for value in sine_numerators]
    coefficient_pairs = tuple(zip(negative_numerators, reversed(sine_numerators)))

    zero, one = field.zero, field.one
    sides = ((one, zero, zero), (zero, one, zero), (zero, zero, one))
    a_fan = tuple((zero, num, den) for num, den in coefficient_pairs)
    b_fan = tuple((den, zero, num) for num, den in coefficient_pairs)
    c_fan = tuple((num, den, zero) for num, den in coefficient_pairs)
    return field, sides + a_fan + b_fan + c_fan


def cross(left: Coordinates, right: Coordinates) -> Coordinates:
    """Cross product of two vectors in a common cyclotomic field."""
    a, b, c = left
    d, e, f = right
    return b * f - c * e, c * d - a * f, a * e - b * d


def intersection(left: Coordinates, right: Coordinates) -> Coordinates:
    """Return the canonical affine barycentric point of two distinct lines."""
    u, v, w = cross(left, right)
    inverse_total = (u + v + w) ** -1
    return u * inverse_total, v * inverse_total, w * inverse_total


def triangle_line_triples(lines: tuple[Coordinates, ...]) -> Iterator[IndexTriple]:
    """Yield unordered supporting-line triples with nonzero determinant."""
    # Denominator-cleared lines are integral, so determinant arithmetic needs
    # only Z[x]/Phi. The same canonical remainders test equality in Q(zeta).
    integral_lines = tuple(
        tuple(coefficient.convert(ZZ) for coefficient in line) for line in lines
    )
    for first, second in combinations(range(len(integral_lines)), 2):
        pair_cross = cross(integral_lines[first], integral_lines[second])
        for third in range(second + 1, len(integral_lines)):
            terms = [
                (left, right) for left, right in zip(pair_cross, integral_lines[third])
                if left and right
            ]
            # A single nonzero product cannot vanish in a field.
            if len(terms) == 1 or sum(left * right for left, right in terms):
                yield first, second, third


def triangle_vertices(
    lines: tuple[Coordinates, ...], triple: IndexTriple,
) -> tuple[Coordinates, Coordinates, Coordinates]:
    """Return the three exact vertices of an accepted supporting-line triple."""
    first, second, third = (lines[index] for index in triple)
    return (
        intersection(first, second),
        intersection(second, third),
        intersection(third, first),
    )


def count_triangles(n: int) -> int:
    """Count accepted triples by determinants without an enumeration formula."""
    _, lines = supporting_lines(n)
    return sum(1 for _ in triangle_line_triples(lines))


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("n", type=int, nargs="+", help="positive sequence indices")
    args = parser.parse_args()
    if any(n < 1 for n in args.n):
        parser.error("each n must be positive")

    print("n  triangles  seconds")
    for n in args.n:
        start = perf_counter()
        count = count_triangles(n)
        print(f"{n:2d} {count:10d} {perf_counter() - start:8.3f}", flush=True)


if __name__ == "__main__":
    main()
