"""Compare exact concurrence sets with the predicted cevian families.

Run with Python 3 and SymPy. The default range is 1 <= m <= 30, where
m is the number of internal cevians per vertex and q = m + 1.
"""

import argparse
from itertools import permutations, product

from sympy import ZZ, Poly, Symbol, cyclotomic_poly


def signed_power_remainders(order: int) -> list[tuple[int, ...]]:
    """Represent X**e - X**(-e) modulo Phi_order for each e modulo order."""
    x = Symbol("x")
    modulus = Poly(cyclotomic_poly(order, x), x, domain=ZZ)
    degree = modulus.degree()
    lower_terms = [
        (exponent, int(coefficient))
        for (exponent,), coefficient in modulus.terms()
        if exponent < degree
    ]

    powers = []
    remainder = [1] + [0] * (degree - 1)
    for _ in range(order):
        powers.append(tuple(remainder))
        # Multiply by X, then replace its leading power using the monic modulus.
        leading = remainder[-1]
        remainder = [0, *remainder[:-1]]
        if leading:
            for exponent, coefficient in lower_terms:
                remainder[exponent] -= leading * coefficient

    return [
        tuple(left - right for left, right in zip(power, powers[(-e) % order]))
        for e, power in enumerate(powers)
    ]


def exact_triples(m: int) -> set[tuple[int, int, int]]:
    """Test every ordered internal triple by exact cyclotomic arithmetic."""
    q = m + 1
    order = 12 * q
    remainders = signed_power_remainders(order)
    triples = set()

    for i, j, k in product(range(1, q), repeat=3):
        a = 2 * (i + j - k) - q
        b = 2 * (i + k - j) - q
        c = 2 * (j + k - i) - q
        coefficients = zip(
            remainders[a % order], remainders[b % order], remainders[c % order]
        )
        # Phi_order is the minimal polynomial of exp(2*pi*I/order).
        if all(left + middle + right == 0 for left, middle, right in coefficients):
            triples.add((i, j, k))

    return triples


def predicted_families(
    m: int,
) -> tuple[set[tuple[int, int, int]], set[tuple[int, int, int]]]:
    q = m + 1
    medians = set()
    if q % 2 == 0:
        for r in range(1, q):
            medians.update(permutations((r, q - r, q // 2)))

    exceptions = set()
    if q % 10 == 0:
        s = q // 10
        exceptions.update(permutations((s, 7 * s, 8 * s)))
        exceptions.update(permutations((2 * s, 3 * s, 9 * s)))

    return medians, exceptions


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument(
        "--max-m", type=int, default=30, help="largest m to check (default 30)"
    )
    args = parser.parse_args()
    if args.max_m < 1:
        parser.error("--max-m must be positive")

    failed = False
    for m in range(1, args.max_m + 1):
        actual = exact_triples(m)
        medians, exceptions = predicted_families(m)
        predicted = medians | exceptions
        missing = predicted - actual
        unexpected = actual - predicted
        if missing or unexpected:
            failed = True
            print(f"m={m}: discrepancy")
            print(f"  Missing: {sorted(missing)}")
            print(f"  Unexpected: {sorted(unexpected)}")
            continue

        print(f"m={m}: {len(actual)} triples, {len(exceptions)} exceptional (exact match)")
        if exceptions:
            representatives = sorted({tuple(sorted(triple)) for triple in actual - medians})
            print(f"  Exceptional families: {representatives}")

    return int(failed)


if __name__ == "__main__":
    raise SystemExit(main())
