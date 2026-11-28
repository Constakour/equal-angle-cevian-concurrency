# equal-angle-cevian-concurrency
[![tests](https://github.com/Constakour/equal-angle-cevian-concurrency/actions/workflows/tests.yml/badge.svg)](https://github.com/Constakour/equal-angle-cevian-concurrency/actions/workflows/tests.yml)

Let `d(m)` count the interior points of an equilateral triangle where one
cevian from each vertex meets, with `m` internal cevians dividing each
vertex angle into `m+1` equal sectors. The Python code computes these
counts using an O(m²) trigonometric Ceva method.

## Enumeration theorem

| Cevian count `m` | `d(m)` |
| --- | ---: |
| Even | `0` |
| Odd, with `m` not congruent to `9` modulo `10` | `3m - 2` |
| `m` congruent to `9` modulo `10` | `3m + 10` |

[OEIS A387471](https://oeis.org/A387471) takes the odd-parameter subsequence
`a(n) = d(2n - 1)`. Its terms are `6n - 5` when `5` does not divide `n`,
and `6n + 7` when `5` divides `n`.

The proof applies Theorem 7 of J. H. Conway and A. J. Jones,
*Trigonometric diophantine equations (On vanishing sums of roots of unity)*,
Acta Arithmetica 30 (1976), no. 3, 229–240.
[Original paper](https://matwbn.icm.edu.pl/ksiazki/aa/aa30/aa3033.pdf) ·
[DOI](https://doi.org/10.4064/aa-30-3-229-240)

[Mathematical note (PDF)](docs/equal_angle_cevian_concurrency.pdf) ·
[LaTeX source](docs/equal_angle_cevian_concurrency.tex) ·
[Proof audit](docs/proof_audit.md)

## Quick start

```sh
python dangle_equal_angle_200.py
python dangle_equal_angle_200.py --csv
python dangle_equal_angle_200.py --no-table --oeis-line
python dangle_equal_angle_200.py --list-triples 39
```

## Historical data file

The existing `bfile.txt` has rows `m d(m)` for `m = 1, ..., 200`,
including the even parameters. The scripts use the variable name `n`
for this same cevian count. To regenerate the file:

```sh
python dangle_equal_angle_200.py --no-table --max-n 200 --csv \
| awk -F, '{print $1 " " $2}' > bfile.txt
```

## Exact computational verification

Install SymPy and run the verifier from the repository root. It compares
complete sets of ordered triples using integer remainders modulo the
cyclotomic polynomial. The default range is `1 <= m <= 30`.

```sh
python -m pip install sympy
python verification/verify_concurrencies_exact.py --max-m 60
python test_rule.py
```

## Files

- dangle_equal_angle_200.py — main script
- test_rule.py — sanity check (fast method vs rule)
- verification/verify_concurrencies_exact.py — exact set comparison
- docs/oeis_revision.txt — editorial proposal for OEIS A387471
- LICENSE — MIT
- CITATION.cff — citation metadata
