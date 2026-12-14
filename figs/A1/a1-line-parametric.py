"""A1, Chapter 1, fig:line-parametric.

The line p + t d: each value of t gives one point, and the points are evenly spaced.

The method: the dots are p + t d for t = -1, ..., 3; the program checks that each satisfies x + 2y = 7.
"""

import os
import sys

sys.path.insert(0, os.path.dirname(__file__))
from _space import CURVE, VEC, add, grid, mul, pt  # noqa: E402

P, D = (1, 3), (2, -1)
assert all((P[0] + t * D[0]) + 2 * (P[1] + t * D[1]) == 7 for t in range(-1, 4))


def tikz() -> str:
    out = [grid(-1, 8, -1, 5)]
    a, b = add(P, mul(-1.6, D)), add(P, mul(3.4, D))
    out.append(f"\\draw[accent, {CURVE}] {pt(a)} -- {pt(b)};")
    out.append(f"\\draw[ink, {VEC}] (0,0) -- {pt(P)};")
    out.append(f"\\node[ink, left] at {pt(mul(0.5, P))} {{$\\mathbf{{p}}$}};")
    out.append(f"\\draw[ink, line width=0.8pt, -{{Stealth[length=3.2mm,width=2.4mm]}}] {pt(P)} -- {pt(add(P, D))};")
    out.append(f"\\node[ink, above right] at {pt(add(P, mul(0.55, D)))} {{$\\mathbf{{d}}$}};")
    for t in [-1, 0, 1, 2, 3]:
        q = add(P, mul(t, D))
        out.append(f"\\fill[ink] {pt(q)} circle (1.7pt);")
        where = "above right" if t == 0 else "below left"
        out.append(f"\\node[ink, {where}, font=\\small] at {pt(q)} {{$t={t}$}};")
    out.append("\\node[muted, below left] at (0,0) {$O$};")
    return "\n".join(out)
