"""A1, Chapter 2, fig:null-plane.

The solutions of the one homogeneous equation x + 2y - z = 0 form a plane through the origin.
The special solutions s1 = (-2, 1, 0) and s2 = (1, 0, 1) lie in it, and each solution is
y s1 + z s2; the point s1 + s2 = (-1, 1, 1) is one of them."""

import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from _c2 import ARROW, CONSTR, VECTOR, View, add, dot, f, pt  # noqa: E402

N = (1, 2, -1)
S1 = (-2.0, 1.0, 0.0)
S2 = (1.0, 0.0, 1.0)
assert dot(N, S1) == 0 and dot(N, S2) == 0
V = View(azimuth=40, elevation=22, scale=1.1)


def tikz() -> str:
    out = []
    o = (0.0, 0.0, 0.0)
    for e, lab in [((2.4, 0, 0), "x"), ((0, 2.2, 0), "y"), ((0, 0, 2.0), "z")]:
        out.append(f"\\draw[muted, {CONSTR}, -{{Stealth[length=4pt]}}] {pt(V(tuple(-0.6 * t for t in e)))} -- {pt(V(e))} "
                   f"node[pos=1, anchor={'north' if lab == 'x' else 'west' if lab == 'y' else 'south'}, ink, font=\\small] {{${lab}$}};")
    c = 1.25
    corners = [add(add(o, S1, a), S2, b) for a, b in [(-c, -c), (c, -c), (c, c), (-c, c)]]
    out.append(f"\\filldraw[fill=accent!14, fill opacity=0.85, draw=accent!60, {CONSTR}] "
               + " -- ".join(pt(V(p)) for p in corners) + " -- cycle;")
    for a in (-1, 1):
        out.append(f"\\draw[accent!40, {CONSTR}] {pt(V(add(add(o, S1, a), S2, -c)))} -- {pt(V(add(add(o, S1, a), S2, c)))};")
        out.append(f"\\draw[accent!40, {CONSTR}] {pt(V(add(add(o, S2, a), S1, -c)))} -- {pt(V(add(add(o, S2, a), S1, c)))};")
    both = add(S1, S2)
    out.append(f"\\draw[muted, {CONSTR}, dashed] {pt(V(S1))} -- {pt(V(both))} -- {pt(V(S2))};")
    out.append(f"\\draw[accent, {VECTOR}, {ARROW}] {pt(V(o))} -- {pt(V(S1))} node[pos=1, anchor=north east, font=\\small] {{$\\mathbf{{s}}_1$}};")
    out.append(f"\\draw[accent, {VECTOR}, {ARROW}] {pt(V(o))} -- {pt(V(S2))} node[pos=1, anchor=south, fill=white, inner sep=1pt, font=\\small] {{$\\mathbf{{s}}_2$}};")
    out.append(f"\\fill[ink] {pt(V(both))} circle (2.2pt) node[anchor=south east, xshift=-1pt, yshift=1.5pt, fill=white, inner sep=1pt, font=\\small] {{$\\mathbf{{s}}_1 + \\mathbf{{s}}_2$}};")
    out.append(f"\\fill[ink] {pt(V(o))} circle (1.6pt);")
    return "\n".join(out)
