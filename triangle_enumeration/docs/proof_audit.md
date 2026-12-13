# Proof audit

## Geometry and indexing

The object counted is a distinct unordered vertex set of a positive-area triangle whose three full sides lie in the drawing. Corners can be on the boundary or in the interior. Composite triangles are included even when drawn segments cross their interiors or subdivide their sides.

1. **Distinct lines.** Each of the $m=2n-1$ equally spaced internal rays at a source defines a different line. A shared line between two sources would be their sideline, which is outside either internal fan. Including the three sidelines gives $3m+3=6n$.
2. **Pairwise intersections.** Two sides meet at a corner. An internal cevian meets the two incident sides at its source, and the opposite side at its open-side foot. Cevians from one source meet there. For cevians from different sources, the endpoints are distinct and alternate around the boundary, so the segments are diagonals of a convex quadrilateral and cross in its interior. Each pair has a finite point of intersection in the closed triangle.
3. **Nondegenerate triples.** If two pair intersections coincide, all three lines concur. Otherwise their three intersections are distinct. If they were collinear, a line through two of them would have to contain the third, forcing a pair of the distinct supports to coincide.
4. **Full sides.** Each drawn segment is its supporting line intersected with the closed triangle. Each side of the triangle from a nonconcurrent triple joins two points on one of those drawn segments and stays within the segment by convexity.
5. **Uniqueness and exhaustiveness.** A positive-length side in the drawing has a listed supporting line, since finitely many different lines could intersect its own line in only finitely many points. Its three recovered side lines determine its three corners by intersection, giving an inverse to the line-triple construction.
6. **Corner subtractions.** At each original vertex there are $m+2=2n+1$ lines, from its own fan and the two incident sides. This removes exactly $\binom{2n+1}{3}$ triples there.
7. **Disjoint exclusions.** A triple of distinct lines can be concurrent at just one point. No removal at one vertex can be duplicated at another vertex or in the interior.
8. **Interior subtractions.** The sidelines avoid the interior, and there is at most one line per fan at any interior point. Thus every interior concurrency contains exactly three lines and removes exactly one triple. Such points are counted by the concurrency manuscript and A387471 at $m=2n-1$.
9. **Boundary and parallel cases.** An open-side point can lie only on that side and on a single cevian from the opposite corner. There is no open-side triple to subtract. The intersection proof excludes parallel pairs.

The count therefore is $\binom{6n}{3}-3\binom{2n+1}{3}-a(n)$. The first two terms of that difference, before subtracting $a(n)$, expand to $36n^3-18n^2+2n$ and $4n^3-n$. The theorem of the earlier manuscript gives $a(n)=6n-5+12\mathbf 1_{5\mid n}$. It follows that the constant is 5 for $5\nmid n$ and $-7$ for $5\mid n$, with the same cubic, quadratic and linear terms in both cases. Twelve additional concurrent triples mean twelve fewer nonconcurrent triples. This argument uses the earlier concurrency theorem as its only specialized input. [Published concurrency manuscript](https://github.com/Constakour/equal-angle-cevian-concurrency/releases/download/v1.1.0/equal_angle_cevian_concurrency.pdf) · [A387471](https://oeis.org/A387471)

## Exact computation and diagram checks

- **Coordinate orientation.** Measure the angles from $AB,BC,CA$ into the triangle at $A,B,C$, respectively. Comparing the two areas next to a cevian from $A$, using first a shared altitude and then the equal sides $AB=AC$, gives $BD/DC=\sin(r\theta)/\sin((q-r)\theta)$. On $BC$ that ratio is $w/v$, so the line through the foot and $A$ is $w-R_rv=0$. Cyclic permutation gives the other two line equations.
- **Equality and normalization.** The sine ratio equals the quotient of the two differences of powers of $\zeta=\exp(2\pi i/(6q))$. The denominator is nonzero for the allowed internal angles. A remainder modulo the minimal polynomial $\Phi_{6q}$ represents zero exactly when it is the zero polynomial. The sum of the three homogeneous coordinates of a finite pair intersection is nonzero, giving its unique normalized affine barycentric triple.
- **Two enumeration criteria.** A zero line determinant means a projective concurrence, which must be finite by item 2. The point graph uses exact normalized pair intersections and joins all point pairs lying on a listed support. Items 4 and 5 characterize its edges. A three-vertex clique is a counted triangle exactly when its vertices are noncollinear. The line labels on any two edges out of one vertex coincide exactly in the collinear case. The implementations share the field and the supporting line data, then enumerate different objects.
- **Gallery.** The named triangles use 1, 2, 3 or 6 of the equal-area median faces, with multiplicities 6, 3, 6 and 1. The generator verifies set equality between the sixteen labels and the canonical vertex triples computed by the line method. Regression tests also compare the exact point-clique triangle sets with the line-triple sets. For all illustrated configurations, highlight corners come from exact pair intersections and base cevian endpoints are exact feet. The final placement uses decimal approximations only when rendering.

## Series and recurrence

The polynomial series numerator over $(1-x)^4$ is $16x+119x^2+62x^3-5x^4$. Its value at $x=1$ is 192. The correction contributes $-12x^5/(1-x^5)$, so the common denominator $(1-x)^3(1-x^5)$ has an uncancelled order-four pole at 1 and four uncancelled simple poles elsewhere. Multiplying by the denominator gives the numerator

$$
16x+135x^2+197x^3+192x^4+180x^5+212x^6+21x^7+7x^8.
$$

The recurrence starts at $n=9$. The reduced denominator has degree eight, so any eventual homogeneous constant-coefficient recurrence requires order at least eight. The least quasiperiod is five because any quasipolynomial representation with period $p$ would make the bounded difference from $32n^3-18n^2-3n$ constant on each residue class modulo $p$. If $5\nmid p$, multiples of $p$ have both residual values infinitely often.

The proof of the new counting identity is geometric and applies at all positive indices. The finite computations check its implementation and specific configurations. No gap was identified in the new argument relative to the cited classification.
