"""A1, Chapter 2, fig:row-picture-2d.

The row picture of x - 2y = 1, 3x + 2y = 11: each equation is a line, and the solution (3, 1) is
the point where the lines cross. The point is computed by Cramer's rule in exact arithmetic and
checked in both equations before it is drawn."""

import os
import sys
from fractions import Fraction

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from _c2 import CURVE, clip_line, f, grid2d, pt  # noqa: E402

X0, X1, Y0, Y1 = -1, 6, -2, 5
# (a, b, c) for a x + b y = c, the colour, the label and the x where the label sits
LINES = [((1, -2, 1), "ink", "x - 2y = 1", 5.3, "above"),
         ((3, 2, 11), "muted", "3x + 2y = 11", 1.15, "right=3pt")]


def meet():
    (a1, b1, c1), (a2, b2, c2) = LINES[0][0], LINES[1][0]
    det = a1 * b2 - a2 * b1
    x, y = Fraction(c1 * b2 - c2 * b1, det), Fraction(a1 * c2 - a2 * c1, det)
    assert a1 * x + b1 * y == c1 and a2 * x + b2 * y == c2
    return x, y


def tikz() -> str:
    out = ["\\begin{scope}[x=0.75cm, y=0.75cm]"]
    out += grid2d(X0, X1, Y0, Y1)
    for (a, b, c), col, lab, xl, where in LINES:
        p, q = clip_line(a, b, c, X0, X1, Y0, Y1)
        out.append(f"\\draw[{col}, {CURVE}] {pt(p)} -- {pt(q)};")
        yl = (c - a * xl) / b
        out.append(f"\\node[{col}, fill=white, inner sep=1.5pt, font=\\small, {where}] at ({f(xl)},{f(yl)}) {{${lab}$}};")
    x, y = meet()
    out.append(f"\\fill[accent] ({f(x)},{f(y)}) circle (2.8pt);")
    out.append(f"\\node[accent, below right=2pt and 4pt, fill=white, inner sep=1pt, font=\\small] at ({f(x)},{f(y)}) {{$({x}, {y})$}};")
    out.append("\\end{scope}")
    return "\n".join(out)
