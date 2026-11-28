# Proof audit for OEIS A387471

The proof review found no unresolved mathematical gap in the enumeration
for positive integers `m`. The argument uses the published Conway–Jones
classification. Independent human review of this manuscript is pending.

## Published theorem and its hypotheses

Theorem 7 in §6, p. 238 of Conway and Jones, *Trigonometric diophantine
equations (On vanishing sums of roots of unity)*, Acta Arithmetica 30
(1976), 229–240, was checked directly against the digitized original.
It classifies minimal rational-valued relations on sets of at most four
distinct cosine angles that are rational multiples of π in `(0, π/2)`.
The manuscript reproduces the six entries on at most three angles and
uses the one-angle, two-angle, and three-angle restrictions. The
four-angle entries have no application after collecting equal angles.
[Digitized original](https://matwbn.icm.edu.pl/ksiazki/aa/aa30/aa3033.pdf) ·
[UC San Diego scan](https://mathweb.ucsd.edu/~tgrubb/trig_dio.pdf#page=6)

A support is minimal when no proper nonempty subset has any nonzero
rational combination of cosines with a rational value. The test allows
arbitrary rational coefficients and rational right-hand sides on the
subset. The one-angle entry identifies the single rational cosine as
`cos(π/3) = 1/2`. The pentagonal pair has rational value `1/2`. Of the
four three-angle entries, the continuous identity has value zero and
the other three have value `1/2`. Nonzero rescaling preserves whether
the value is zero. Two nonproportional rational-valued relations on a
minimal support could be combined to eliminate a cosine, contradicting
minimality.

## Exhaustiveness and admissibility

| Case checked | Finding |
| --- | --- |
| Geometric model | The ratios from the three cyclically oriented vertices agree with the ratios in ordinary Ceva. The feet lie on the open sides, so the first two segments cross in the interior and Ceva's converse supplies the third. Distinct cevians at a vertex have only that vertex in common. This gives a bijection between ordered concurrent triples and interior points. |
| Reversible reduction | All original denominators are positive. In the product-to-sum calculation the two total-angle terms cancel by `sin(π-S) = sin(S)`. The remaining common factor is nonzero. Each transformed angle is a rational multiple of π strictly between `-π/2` and `π/2`. The integer inverse was verified by addition and back-substitution. Its three numerators must be multiples of four in `[4, 4(q-1)]`. Permuting transformed positions permutes index positions, and negating all angles complements all indices. |
| Zero angle | Strict monotonicity and oddness of sine on the permitted interval force the other two angles to be opposites. The inverse gives one median index and two complementary indices. The converse holds, and the three median families share only the all-median triple at the centroid. This gives `3q-5` for even `q` and zero for odd `q`. |
| Repeated cosine angles | The nonzero sine terms become signed cosines in `(0, π/2)`. Their collected coefficient sum is odd, so at least one coefficient survives. A single positive cosine cannot give zero. If two distinct cosines with a zero relation include a rational cosine, they would both have to be rational, forcing the same angle. Otherwise the pair is minimal and its classified rational value is nonzero. The surviving three-angle support therefore has distinct angles and coefficients `±1`. |
| Minimal three-angle support | The original relation has rational value zero and satisfies the proper-subset hypothesis. Only the continuous family is possible, with the overall scalar `±1`. Its inverse is a permutation of `(0, φ, π/3)` or of `(0, π/3-φ, π/3)`. These configurations each contain two triangle sides and fail the strict bounds for internal cevians. |
| Nonminimal three-angle support | A rational singleton leaves a minimal rational pair. With all cosines irrational, any proper rational support is itself a minimal pair. In both cases the classified pair is `π/5, 2π/5`. Equal signs in the original relation have magnitude `sqrt(5)/2 > 1` and cannot be canceled by the third cosine. Opposite signs have magnitude `1/2`, forcing the rational singleton `π/3` with the canceling sign. The manuscript verifies the cosine values from fifth roots of unity and checks both sine identities directly. |
| Pentagonal triples | The exact inverse gives `(4q/5, 7q/10, q/10)` and its componentwise complement. Applicability of either family is equivalent to `10` dividing `q`, including when `q` is odd. Each admissible family has three distinct indices, gives six ordered permutations, and avoids the median. The two sets are disjoint. Reversibility and the sine identity give Ceva for all twelve triples. |

All cases of the three-sine equation have now been covered. The
ordinary and exceptional contributions combine to give the theorem for
every positive `m`. With `m = 2n-1`, the divisibility condition `10 | q`
is equivalent to `5 | n`.

## Earlier even-parameter argument

The earlier OEIS sketch's pigeonhole argument guarantees two indices on
the same side of the midpoint. Simultaneous complementation preserves
hypothetical concurrency and puts that pair below the midpoint if
needed. With `q = m+1`, the inequality and the reciprocal identity then
give `R((q-k)θ) < R((i+j)θ)`. Strict increase of `R` yields
`i+j+k > q`. The earlier comparison would require `i+j+k <= q` to
bound `R((i+j)θ)R(kθ)` above by one. The new proof covers even `m`
through the same classification used for the odd cases. [OEIS entry](https://oeis.org/A387471/internal)

## Computational checks

The reproducible verifier constructs `Phi_(12q)` with SymPy and
reduces each signed power difference by that monic polynomial using
integer arithmetic. It tests every admissible ordered triple before
generating the predicted sets and reports missing or unexpected triples
on a mismatch.

| Executed check | Result |
| --- | --- |
| `python verification/verify_concurrencies_exact.py --max-m 60` | Exact sets agreed for `m = 1, ..., 60` with Python 3.13.3 and SymPy 1.14.0. No missing or unexpected triples. |
| Exceptional cases in that run | At `m = 9` there were 37 triples, with 12 exceptional permutations of `(1,7,8)` and `(2,3,9)`. At `m = 19` there were 67, with 12 exceptional permutations of `(2,14,16)` and `(4,6,18)`. At `m = 29` there were 97, with 12 exceptional permutations of `(3,21,24)` and `(6,9,27)`. |
| Independent direct check of the Ceva products | The classification review separately expanded the two original sine products and reduced them modulo `Phi_(6q)` for `m = 1, ..., 40`. All ordered sets agreed. The exact-audit review separately expanded the sine products for the eleven requested cases using SymPy polynomial remainders and obtained the same sets. These were one-off checks. |
| `python test_rule.py` | The existing numerical test passed for `m = 1, ..., 200`. The numerical results also agree with all 200 historical `bfile.txt` rows. |
| Diagram checks | The figure review checked ray directions in all three vertex positions for each plotted point and confirmed seven median points for `m = 3` and 25 median points plus twelve pentagonal points for `m = 9`. The source constructs all positions from the same cyclic side ratios used in the proof. |

The finite checks serve as an audit. The all-parameter result follows
from the geometric reduction and the published classification.

## Repository context

The historical script names the cevian count `n`; both `a_rule(n)` and
`bfile.txt` refer to the full sequence `d(m)`. The first rows for `m = 1,
2, 3` are `1 1`, `2 0`, and `3 7`. A387471 takes the odd subsequence,
whose first three terms are `1, 7, 13`. The original script header and
rule docstring describe the rule as conjectural, and the earlier OEIS
entry lists the formula as a conjecture. The manuscript supplies the
proof, and `oeis_revision.txt` records the proposed editorial update.
