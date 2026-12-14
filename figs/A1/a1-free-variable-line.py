"""A1, Chapter 2, fig:free-variable-line.

Two equations in three unknowns: the planes x + y + z = 3 and x - y + 3z = 1 meet in a line.
The free variable z moves the point (2 - 2z, 1 + z, z) along the line; z = 0 gives (2, 1, 0)."""

import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from _c2 import CONSTR, CURVE, View, add, box_edges, dot, f, line_in_box, plane_in_box, pt  # noqa: E402

ROWS = [(1, 1, 1, 3), (1, -1, 3, 1)]
P0 = (2.0, 1.0, 0.0)          # the solution with z = 0
S = (-2.0, 1.0, 1.0)          # the change when z grows by 1
LO, HI = (-1.5, -1.0, -1.0), (3.0, 3.0, 2.0)
V = View(azimuth=30, elevation=22, scale=0.95)


def tikz() -> str:
    out = []
    for p, q in box_edges(LO, HI):
        out.append(f"\\draw[muted!50, {CONSTR}] {pt(V(p))} -- {pt(V(q))};")
    for r in ROWS:   # the line lies in both planes: check it before drawing
        assert dot(r[:3], P0) == r[3] and dot(r[:3], S) == 0
    for r, fill, draw in [(ROWS[0], "muted!20", "muted"), (ROWS[1], "ink!7", "ink!60")]:
        poly = plane_in_box(r[:3], r[3], LO, HI)
        out.append(f"\\filldraw[fill={fill}, fill opacity=0.8, draw={draw}, {CONSTR}] "
                   + " -- ".join(pt(V(p)) for p in poly) + " -- cycle;")
    a, b = line_in_box(P0, S, LO, HI)
    out.append(f"\\draw[accent, {CURVE}] {pt(V(a))} -- {pt(V(b))};")
    for z in (-0.5, 0, 0.5, 1):
        p = add(P0, S, z)
        out.append(f"\\fill[accent] {pt(V(p))} circle (2.2pt);")
        out.append(f"\\node[ink, font=\\scriptsize, fill=white, inner sep=1pt, above right=2pt] at {pt(V(p))} {{$z = {z:g}$}};")
    end = V(b)
    out.append(f"\\node[accent, font=\\small, anchor=south] at ({f(end[0])},{f(end[1] + 0.15)}) "
               "{$(2 - 2z,\\ 1 + z,\\ z)$};")
    return "\n".join(out)
