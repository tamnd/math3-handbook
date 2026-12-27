"""S23, Chapter 1, fig:arrows-grid (01-moves-and-arrows.md, ex:arrows-on-a-grid).

Four directed segments on a grid of dots. Method: the steps of each segment are end minus start; the script
checks that AB and CD have equal steps, that EF has the length of AB in another direction, and that GH has
the opposite steps of AB.
"""

from mhb.figlib import figure  # noqa: E402

# The look of the S23 figures until mhb.figlib lands: vectors 0.8 pt, construction 0.4 pt, curves 1.2 pt,
# one accent colour with a light tint for regions, grey (muted) for construction, ink for the rest.
STYLE = (r"\tikzset{vec/.style={-{Stealth[length=6pt,width=4.6pt]}, line width=0.8pt},"
         r" constr/.style={draw=muted, line width=0.4pt}, curve/.style={line width=1.2pt},"
         r" lbl/.style={inner sep=1.8pt}, panelcap/.style={font=\small, anchor=north}}")

U = 0.6   # cm for one grid step
SEG = {   # name: (start, end, start label, end label), in grid steps
    "AB": ((0, 0), (3, 2), "A", "B"),
    "CD": ((4, 1), (7, 3), "C", "D"),
    "EF": ((8, 0), (10, 3), "E", "F"),
    "GH": ((3, 5), (0, 3), "G", "H"),
}


def steps(name):
    (x0, y0), (x1, y1), _, _ = SEG[name]
    return (x1 - x0, y1 - y0)


ALT = ("A grid of dots with four arrows. The coloured arrows from A to B and from C to D both go 3 right and 2 up. "
       "The arrow from E to F goes 2 right and 3 up. The arrow from G to H goes 3 left and 2 down.")


@figure("s23-arrows-grid", alt=ALT)
def tikz(_canvas) -> str:
    ab = steps("AB")
    assert steps("CD") == ab
    ef = steps("EF")
    assert ef[0] ** 2 + ef[1] ** 2 == ab[0] ** 2 + ab[1] ** 2 and ef != ab
    assert steps("GH") == (-ab[0], -ab[1])
    out = [STYLE] + [rf"\fill[muted] ({x * U:.2f},{y * U:.2f}) circle (0.9pt);" for x in range(11) for y in range(6)]
    for name, ((x0, y0), (x1, y1), a, b) in SEG.items():
        col = "accent" if name in ("AB", "CD") else "ink"
        out.append(rf"\draw[vec, {col}] ({x0 * U:.2f},{y0 * U:.2f}) -- ({x1 * U:.2f},{y1 * U:.2f});")
        out.append(rf"\node[below right, inner sep=1pt] at ({x0 * U:.2f},{y0 * U:.2f}) {{${a}$}};")
        out.append(rf"\node[above left, inner sep=1pt] at ({x1 * U:.2f},{y1 * U:.2f}) {{${b}$}};")
    return "\n".join(out)
