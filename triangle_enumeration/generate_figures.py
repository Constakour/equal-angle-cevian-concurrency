"""Write the TikZ diagrams for the note from exact barycentric geometry."""

from cmath import exp
from math import pi, sqrt
from pathlib import Path

from verify_triangles_exact import (
    intersection, supporting_lines, triangle_line_triples, triangle_vertices,
)


def coordinate(point, n):
    """Convert an exact sum-one point to Cartesian coordinates for display."""
    root = exp(2j * pi / (12 * n))
    values = []
    for component in point:
        value = 0j
        for coefficient in component.to_list():
            value = value * root + float(coefficient)
        values.append(value.real)
    _, v, w = values
    return f"({v + w / 2:.8f},{sqrt(3) * w / 2:.8f})"


def configuration(n):
    _, lines = supporting_lines(n)
    corners = [intersection(lines[i], lines[j]) for i, j in ((1, 2), (0, 2), (0, 1))]
    m = 2 * n - 1
    cevians = []
    for fan, corner in enumerate(corners):
        for index in range(3 + fan * m, 3 + (fan + 1) * m):
            foot = intersection(lines[fan], lines[index])
            cevians.append(f"{coordinate(corner, n)} -- {coordinate(foot, n)}")
    boundary = " -- ".join(coordinate(corner, n) for corner in corners)
    draw = [r"\draw[cevian] " + "\n  ".join(cevians) + ";",
            r"\draw[boundary] " + boundary + " -- cycle;"]
    return lines, corners, draw


def panel(n, scale, background, highlight=(), annotations=(), caption=""):
    commands = [rf"\begin{{tikzpicture}}[x={scale}cm,y={scale}cm]"]
    if highlight:
        polygon = " -- ".join(coordinate(point, n) for point in highlight) + " -- cycle;"
        commands.append(r"\fill[highlight fill] " + polygon)
    commands.extend(background)
    if highlight:
        commands.append(r"\draw[highlight stroke] " + polygon)
    commands.extend(annotations)
    if caption:
        commands.append(rf"\node[panel label] at (.5,-.075) {{{caption}}};")
    commands.append(r"\end{tikzpicture}")
    return "\n".join(commands)


def median_panels():
    lines, corners, draw = configuration(1)
    feet = [intersection(lines[i], lines[3 + i]) for i in range(3)]
    centroid = intersection(lines[3], lines[4])
    labels = dict(zip("ABCDEFG", (*corners, *feet, centroid)))
    positions = ("below left", "below right", "above", "above right", "above left", "below", "right")
    annotations = [
        rf"\node[vertex label,{position}] at {coordinate(point, 1)} {{${name}$}};"
        for (name, point), position in zip(labels.items(), positions)
    ]
    annotations.insert(0, r"\fill[highlight stroke] " + coordinate(centroid, 1) + " circle[radius=1pt];")
    overview = panel(1, 4.25, draw, annotations=annotations)

    # Independently name the six faces, three two-face triangles, six halves,
    # and outer triangle, then require exact set equality before drawing them.
    names = ("AFG", "AEG", "BFG", "BDG", "CDG", "CEG", "ABG", "BCG", "ACG",
             "ABD", "ACD", "ABE", "BCE", "ACF", "BCF", "ABC")
    exact_triangles = {
        frozenset(triangle_vertices(lines, triple)) for triple in triangle_line_triples(lines)
    }
    named_triangles = {frozenset(labels[name] for name in vertices) for vertices in names}
    if len(named_triangles) != len(names) or named_triangles != exact_triangles:
        raise ValueError("The named median triangles must match the exact enumeration")
    gallery = []
    for number, name in enumerate(names, 1):
        points = tuple(labels[vertex] for vertex in name)
        gallery.append(panel(1, 2.64, draw, points, caption=rf"{number}. $\triangle {name}$"))
    return overview, gallery


def examples():
    # A fan reference is (source, angular index), with sources 0, 1, 2 for A, B, C.
    # Integer references 0, 1, 2 denote the sides opposite A, B, C.
    selections = {
        2: ((0, 2, (0, 2)), ((0, 1), (1, 1), (2, 1))),
        3: ((2, (0, 3), (1, 3)), ((0, 1), (1, 2), (2, 4))),
        5: ((0, 1, (0, 2)), ((0, 2), (1, 3), (2, 7))),
    }
    for n, pair in selections.items():
        lines, _, draw = configuration(n)
        accepted = set(triangle_line_triples(lines))
        for selection in pair:
            triple = tuple(sorted(
                line if isinstance(line, int) else 2 + line[0] * (2 * n - 1) + line[1]
                for line in selection
            ))
            if triple not in accepted:
                raise ValueError(f"Invalid representative at n={n}")
            yield panel(n, 3.65, draw, triangle_vertices(lines, triple))


def tabular(panels, columns):
    rows = (" &\n".join(panels[i:i + columns]) for i in range(0, len(panels), columns))
    return (r"\begin{tabular}{@{}" + "c" * columns + r"@{}}" + "\n"
            + (r" \\[.65em]" + "\n").join(rows) + "\n" + r"\end{tabular}")


def main():
    overview, gallery = median_panels()
    sample_panels = list(examples())
    sample_rows = []
    for i, n in enumerate((2, 3, 5)):
        sample_rows.extend((rf"$n={n}$", *sample_panels[2 * i:2 * i + 2]))
    figures = (
        ("MedianOverview", overview),
        ("MedianGallery", tabular(gallery, 4)),
        ("ComparisonPanels", tabular(sample_rows, 3)),
    )
    output = Path(__file__).parent / "docs" / "triangle_figures.tex"
    output.parent.mkdir(exist_ok=True)
    with output.open("w", encoding="ascii", newline="\n") as stream:
        stream.write("% Generated by generate_figures.py.\n")
        for name, figure in figures:
            stream.write(rf"\newcommand{{\{name}}}{{%" + "\n" + figure + "\n}%\n")


if __name__ == "__main__":
    main()
