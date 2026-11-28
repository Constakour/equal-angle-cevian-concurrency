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

## Sequence data

- [bfile.txt](bfile.txt) is the historical data for the full sequence.
  Its rows are `m d(m)` for `m = 1, ..., 200`, including the even
  parameters. The legacy script calls this parameter `n`, including
  in its `--oeis-line` output.
- [b387471.txt](b387471.txt) is the OEIS A387471 b-file. Its rows are
  `n a(n)` for `n = 1, ..., 200`, with `a(n) = d(2n - 1)`. The first
  rows are `1 1`, `2 7`, `3 13`, `4 19`, and `5 37`.

To regenerate the historical `bfile.txt` in a shell with `awk`:

```sh
python dangle_equal_angle_200.py --no-table --max-n 200 --csv \
| awk -F, '{print $1 " " $2}' > bfile.txt
```

## Computational verification

The exact verifier requires Python 3.9 or later and SymPy. The commands
below use SymPy 1.14.0, tested with Python 3.13.3. Run them from the
repository root. The verifier compares complete sets of ordered triples
using integer remainders modulo a cyclotomic polynomial. The default range
is `1 <= m <= 30`; `--max-m 60` checks the range reported in the note.

```sh
python -m pip install sympy==1.14.0
python verification/verify_concurrencies_exact.py --max-m 60
```

A successful run exits with status 0 and prints an `exact match` line
for each `m`. Selected lines from the output are:

```text
m=1: 1 triples, 0 exceptional (exact match)
m=9: 37 triples, 12 exceptional (exact match)
  Exceptional families: [(1, 7, 8), (2, 3, 9)]
m=19: 67 triples, 12 exceptional (exact match)
  Exceptional families: [(2, 14, 16), (4, 6, 18)]
m=60: 0 triples, 0 exceptional (exact match)
```

The existing floating-point count test uses only Python's standard library.

```sh
python test_rule.py
```

Expected final line:

```text
OK: d_angle_fast(n) == a_rule(n) for n=1..200
```

## Files

- dangle_equal_angle_200.py — main script
- test_rule.py — sanity check (fast method vs rule)
- verification/verify_concurrencies_exact.py — exact set comparison
- docs/oeis_revision.txt — editorial proposal for OEIS A387471
- LICENSE — MIT
- CITATION.cff — citation metadata
