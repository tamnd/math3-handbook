"""A1, Chapter 1, fig:three-vectors.

A third vector in R^3, in two panels: w3 = w1 + w2 lies in the plane spanned by w1 and w2, and e3 = (0, 0, 1)
does not, so it adds a new direction.

The method: the plane of w1 = (1, 0, 1) and w2 = (0, 1, 1) is x + y - z = 0 with normal N = (1, 1, -1). The
program checks N . w3 = 0 and N . e3 != 0, and drops e3 to the plane along N to find the foot (1/3, 1/3, 2/3).
"""

import os
import sys

sys.path.insert(0, os.path.dirname(__file__))
from _space import CONSTR, TINT, VEC, View, add, cross, dot, mul, panel_label, sub  # noqa: E402

W1, W2 = (1, 0, 1), (0, 1, 1)
W3 = add(W1, W2)
E3 = (0, 0, 1)
N = cross(W1, W2)
assert N == (-1, -1, 1) and dot(N, W3) == 0 and dot(N, E3) != 0
FOOT = sub(E3, mul(dot(E3, N) / dot(N, N), N))
assert abs(FOOT[0] - 1 / 3) < 1e-12 and abs(dot(N, FOOT)) < 1e-12


def panel(view: View, dx: float, second: bool) -> str:
    o = (0, 0, 0)
    out = [f"\\begin{{scope}}[xshift={dx}cm]", view.axes((2.0, 2.0, 2.6))]
    r = 1.45
    corners = [add(mul(s, W1), mul(t, W2)) for s, t in [(-0.6, -0.6), (r, -0.6), (r, r), (-0.6, r)]]
    out.append(view.poly(corners, f"accent!40, fill={TINT}, fill opacity=0.8"))
    for w, name, where in [(W1, "\\mathbf{w}_1", "left"), (W2, "\\mathbf{w}_2", "below right")]:
        out.append(f"\\draw[ink, {VEC}] {view(o)} -- {view(w)};")
        out.append(f"\\node[ink, {where}] at {view(w)} {{${name}$}};")
    if not second:
        out.append(f"\\draw[{CONSTR}, dashed] {view(W1)} -- {view(W3)} -- {view(W2)};")
        out.append(f"\\draw[accent, {VEC}] {view(o)} -- {view(W3)};")
        out.append(f"\\node[accent, above] at {view(W3)} {{$\\mathbf{{w}}_3$}};")
        words = "(a) $\\mathbf{w}_3$ in the plane"
    else:
        out.append(f"\\draw[{CONSTR}, dashed] {view(E3)} -- {view(FOOT)};")
        out.append(f"\\fill[ink] {view(FOOT)} circle (1.2pt);")
        out.append(f"\\draw[accent, {VEC}] {view(o)} -- {view(E3)};")
        out.append(f"\\node[accent, left] at {view(E3)} {{$\\mathbf{{e}}_3$}};")
        words = "(b) $\\mathbf{e}_3$ off the plane"
    out.append(panel_label(words, (0.1, -1.75)))
    out.append("\\end{scope}")
    return "\n".join(out)


def tikz() -> str:
    view = View(az=32, el=18, scale=1.45)
    return panel(view, 0, False) + "\n" + panel(view, 5.6, True)
