# Counting Triangles of All Sizes in Equal-Angle Cevian Configurations

For each $n\ge1$, draw $2n-1$ cevians from each vertex of an equilateral triangle, dividing its vertex angle into $2n$ equal sectors. The count $b(n)$ includes every distinct positive-area triangle whose three full sides are drawn, including the outer triangle, elementary faces of triangular shape, and composite triangles.

$$
b(n)=\binom{6n}{3}-3\binom{2n+1}{3}-\mathrm{A387471}(n)
    =32n^3-18n^2-3n+5-12\,\mathbf1_{5\mid n}.
$$

Here $\mathbf1_{5\mid n}$ is 1 when 5 divides $n$ and 0 otherwise. The first ten terms are `16, 183, 698, 1753, 3528, 6251, 10078, 15213, 21848, 30163`. The principal companion is [OEIS A387471](https://oeis.org/A387471).

With the same number of cevians per vertex, the equal-length arrangement has $c(n)=\mathrm{A130748}(2n-1)-\mathrm{A331425}(n)$ triangles. The difference $c(n)-b(n)$ equals $\mathrm{A387471}(n)-\mathrm{A331425}(n)$ because each interior triple concurrence removes one line triple. [A130748](https://oeis.org/A130748) · [A331425](https://oeis.org/A331425)

- [Research note Version 1.0 (PDF)](docs/triangle_enumeration.pdf) and [LaTeX source](docs/triangle_enumeration.tex)
- [Proof audit](docs/proof_audit.md) and [literature review](docs/literature_review.md)
- [First 1,000 terms, in two-column b-file format](data/triangle_counts.txt)

## Reproduce the counts

Run the commands below from the repository root with Python 3.10 or later. The formula generator uses the standard library. The geometric verifiers, tests and figure generator use SymPy. The recorded run used Windows, Python 3.13.3 and SymPy 1.14.0.

```powershell
python -m pip install sympy==1.14.0
python triangle_enumeration/count_triangles.py --terms 1000 --output triangle_enumeration/data/triangle_counts.txt
python triangle_enumeration/verify_triangles_exact.py 1 2 3 4 5 6 7 8 9 10
python triangle_enumeration/verify_triangles_incidence.py 1 2 3 4 5
python -m unittest discover -s triangle_enumeration -v
```

The data file starts with `1 16` and ends with `1000 31981996993`. Five regression tests check the initial terms, the complete data file, the binomial identity and recurrence, the exact vertex sets at $n=1,2,3,5$, and the incidence counts for the median configuration.

### Geometric verification results

| $n$ | $m$ | Exact determinant count | Determinant time (s) | Graph points | Graph edges | Graph triangle count | Graph time (s) |
| ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| 1 | 1 | 16 | 0.084 | 7 | 18 | 16 | 0.087 |
| 2 | 3 | 183 | 0.014 | 25 | 150 | 183 | 0.085 |
| 3 | 5 | 698 | 0.072 | 67 | 666 | 698 | 0.361 |
| 4 | 7 | 1753 | 0.217 | 133 | 1854 | 1753 | 1.041 |
| 5 | 9 | 3528 | 0.490 | 199 | 3408 | 3528 | 1.791 |
| 6 | 11 | 6251 | 0.981 | | | | |
| 7 | 13 | 10078 | 1.819 | | | | |
| 8 | 15 | 15213 | 2.702 | | | | |
| 9 | 17 | 21848 | 4.603 | | | | |
| 10 | 19 | 30163 | 6.983 | | | | |

These are per-index wall-clock measurements including exact field setup. The benchmark checked determinants through $n=10$ and cliques through $n=5$. Enumeration time grows with the number of supporting-line triples and the cost of cyclotomic arithmetic. The graph also stores the intersections, their incidences and all drawn point-to-point edges. The formula generator is the intended route for long tables.

The determinant verifier clears the sine-ratio denominators and tests line determinants by integer polynomial remainders modulo $\Phi_{12n}$. The graph uses the same exact supporting-line construction, normalizes exact pair intersections over the rational cyclotomic field, and joins all point pairs which share a support. It counts noncollinear three-vertex cliques. Both enumerators compute from the geometry alone. The tests compare the results with the derived counts.

The historical smoke test `python test_rule.py` passed for $m=1,\ldots,200$. The historical exact verifier `python verification/verify_concurrencies_exact.py --max-m 60` also passed its exact set comparisons.

## Rebuild the diagrams and note

Run with the same Python environment and a TeX Live installation providing `pdflatex`, TikZ, the AMS packages, `geometry`, `booktabs`, `lmodern`, `microtype` and `hyperref`. The script checks the exact set of 16 median triangles before writing `docs/triangle_figures.tex`. The four illustrated configurations use exact barycentric intersections and feet, then round Cartesian display coordinates for TikZ.

```powershell
python triangle_enumeration/generate_figures.py
Push-Location triangle_enumeration/docs
$triangleBuild = Join-Path ([System.IO.Path]::GetTempPath()) "triangle-enumeration-$PID"
New-Item -ItemType Directory -Force -Path $triangleBuild | Out-Null
pdflatex -interaction=nonstopmode -halt-on-error "-output-directory=$triangleBuild" triangle_enumeration.tex
pdflatex -interaction=nonstopmode -halt-on-error "-output-directory=$triangleBuild" triangle_enumeration.tex
Copy-Item -LiteralPath (Join-Path $triangleBuild 'triangle_enumeration.pdf') -Destination triangle_enumeration.pdf
Pop-Location
```

The second LaTeX pass resolves the citations and figure references. For a visual check, render the PDF with `pdftoppm -png` and inspect the median gallery and representative examples as well as the surrounding text.
