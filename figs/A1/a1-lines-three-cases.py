"""A1, Chapter 2, fig:lines-three-cases.

Two lines in the plane: (a) x + y = 3 and x - y = 1 cross in one point; (b) x + y = 3 and
x + y = 1 are parallel and never meet; (c) x + y = 3 and 2x + 2y = 6 are the same line. The solution
set, drawn in the accent, is one point, empty, or a whole line. The case is decided from the
determinant and, when it is zero, from whether the right sides are in the same ratio."""

import os
import sys
from fractions import Fraction

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from _c2 import CURVE, clip_line, f, panel_label, pt  # noqa: E402

CASES = [
    ("a", "one point", [(1, 1, 3), (1, -1, 1)]),
    ("b", "no point", [(1, 1, 3), (1, 1, 1)]),
    ("c", "a whole line", [(1, 1, 3), (2, 2, 6)]),
]
X0, X1, Y0, Y1 = -0.5, 4, -1, 3.5


def kind(eqs):
    (a1, b1, c1), (a2, b2, c2) = eqs
    det = a1 * b2 - a2 * b1
    if det:
        return "point", (Fraction(c1 * b2 - c2 * b1, det), Fraction(a1 * c2 - a2 * c1, det))
    same = a1 * c2 == a2 * c1 and b1 * c2 == b2 * c1
    return ("line" if same else "none"), None


def tikz() -> str:
    out = ["\\begin{scope}[x=0.6cm, y=0.6cm]"]
    for k, (letter, words, eqs) in enumerate(CASES):
        dx = k * 6.6
        out.append(f"\\begin{{scope}}[shift={{({f(dx)},0)}}]")
        out.append(f"\\draw[muted!25, line width=0.4pt] ({X0},{Y0}) grid ({X1},{Y1});")
        out.append(f"\\draw[muted, line width=0.4pt, -{{Stealth[length=3.5pt]}}] ({X0},0) -- ({X1 + 0.3},0) node[right, ink, font=\\small] {{$x$}};")
        out.append(f"\\draw[muted, line width=0.4pt, -{{Stealth[length=3.5pt]}}] (0,{Y0}) -- (0,{Y1 + 0.3}) node[above, ink, font=\\small] {{$y$}};")
        what, point = kind(eqs)
        cols = ["ink", "muted"]
        if what == "line":
            p, q = clip_line(*eqs[0], X0, X1, Y0, Y1)
            out.append(f"\\draw[accent!35, line width=4pt] {pt(p)} -- {pt(q)};")
        for (a, b, c), col in zip(eqs, cols):
            p, q = clip_line(a, b, c, X0, X1, Y0, Y1)
            dash = ", dashed" if what == "line" and col == "muted" else ""
            out.append(f"\\draw[{col}, {CURVE}{dash}] {pt(p)} -- {pt(q)};")
        if point:
            out.append(f"\\fill[accent] ({f(point[0])},{f(point[1])}) circle (2.8pt);")
        out.append(panel_label((X0 + X1) / 2, Y0 - 0.5, letter, words))
        out.append("\\end{scope}")
    out.append("\\end{scope}")
    return "\n".join(out)
