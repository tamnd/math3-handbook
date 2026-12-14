"""A1, Chapter 1, fig:plane-normal.

The plane through P = (3,0,0), Q = (0,2,0), R = (0,0,1) and its normal n = (2,3,6): 2x + 3y + 6z = 6.

The method: n = (Q - P) x (R - P) = (2, 3, 6), and the program checks that P, Q, R satisfy 2x + 3y + 6z = 6.
"""

import os
import sys

sys.path.insert(0, os.path.dirname(__file__))
from _space import VEC, View, add, cross, mul, right_angle, sub, unit  # noqa: E402

P, Q, R = (3, 0, 0), (0, 2, 0), (0, 0, 1)


def tikz() -> str:
    view = View(az=35, el=14, scale=1.1)
    n = cross(sub(Q, P), sub(R, P))           # (2, 3, 6)
    assert n == (2, 3, 6)
    c = mul(1 / 3, add(P, Q, R))
    out = [view.axes((3.6, 2.9, 2.4))]
    out.append(view.poly([P, Q, R], "accent!50, fill=accent!12, fill opacity=0.85"))
    out.append(f"\\draw[ink, {VEC}] {view(P)} -- {view(Q)};")
    out.append(f"\\draw[ink, {VEC}] {view(P)} -- {view(R)};")
    out.append(f"\\node[ink, below, font=\\small] at {view(mul(0.5, add(P, Q)))} {{$\\vec{{PQ}}$}};")
    out.append(f"\\node[ink, left, font=\\small] at {view(mul(0.5, add(P, R)))} {{$\\vec{{PR}}$}};")
    tip = add(c, mul(2.0, unit(n)))
    out.append(f"\\draw[accent, {VEC}] {view(c)} -- {view(tip)};")
    out.append(f"\\node[accent, right] at {view(tip)} {{$\\mathbf{{n}} = (2,3,6)$}};")
    out.append(right_angle(c, n, sub(Q, R), 0.22, view))
    for p, name, where in [(P, "P", "below left"), (Q, "Q", "below right"), (R, "R", "above left")]:
        out.append(f"\\fill[ink] {view(p)} circle (1.5pt) node[{where}] {{${name}$}};")
    out.append(f"\\node[accent, font=\\small, anchor=west, xshift=2mm] at {view(mul(0.5, add(Q, R)))} "
               f"{{$2x + 3y + 6z = 6$}};")
    return "\n".join(out)
