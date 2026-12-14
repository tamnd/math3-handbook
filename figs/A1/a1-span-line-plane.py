"""A1, Chapter 1, fig:span-line-plane.

The span of one vector in R^3 is a line; the span of two vectors that are not on one line is a plane.

The method: the plane is drawn as the combinations s w1 + t w2; the program checks that w1, w2 and w1 + w2
satisfy x + y - z = 0.
"""

import os
import sys

sys.path.insert(0, os.path.dirname(__file__))
from _space import CURVE, TINT, VEC, View, add, mul, panel_label  # noqa: E402

W1, W2 = (1, 0, 1), (0, 1, 1)
assert all(p[0] + p[1] - p[2] == 0 for p in (W1, W2, (1, 1, 2)))


def panel(view: View, dx: float, two: bool) -> str:
    out = [f"\\begin{{scope}}[xshift={dx}cm]"]
    if not two:
        out.append(view.axes((2.6, 2.6, 2.8), neg=0.0))
    if two:
        r = 1.3
        corners = [add(mul(s, W1), mul(t, W2)) for s, t in [(-r, -r), (r, -r), (r, r), (-r, r)]]
        out.append(view.poly(corners, f"accent!40, fill={TINT}, fill opacity=0.8"))
        out.append(view.axes((2.6, 2.6, 2.8), neg=0.0))
        for k in range(-1, 2):
            out.append(f"\\draw[accent!35] {view(add(mul(k, W1), mul(-r, W2)))} -- {view(add(mul(k, W1), mul(r, W2)))};")
            out.append(f"\\draw[accent!35] {view(add(mul(-r, W1), mul(k, W2)))} -- {view(add(mul(r, W1), mul(k, W2)))};")
        s = add(W1, W2)
        out.append(f"\\draw[ink, {VEC}] {view((0, 0, 0))} -- {view(s)};")
        out.append(f"\\node[ink, above right] at {view(s)} {{$\\mathbf{{w}}_1+\\mathbf{{w}}_2$}};")
        out.append(f"\\draw[accent, {VEC}] {view((0, 0, 0))} -- {view(W1)};")
        out.append(f"\\draw[accent, {VEC}] {view((0, 0, 0))} -- {view(W2)};")
        out.append(f"\\node[accent, left] at {view(W1)} {{$\\mathbf{{w}}_1$}};")
        out.append(f"\\node[accent, right] at {view(W2)} {{$\\mathbf{{w}}_2$}};")
        out.append(panel_label("(b) two vectors: a plane", (0.4, -2.55)))
    else:
        out.append(f"\\draw[accent, {CURVE}] {view(mul(-1.7, W1))} -- {view(mul(2.0, W1))};")
        out.append(f"\\draw[accent, {VEC}] {view((0, 0, 0))} -- {view(W1)};")
        out.append(f"\\node[accent, right] at {view(mul(0.6, W1))} {{$\\mathbf{{w}}_1$}};")
        out.append(f"\\fill[ink] {view(mul(-1, W1))} circle (1.4pt) node[right] {{$-\\mathbf{{w}}_1$}};")
        out.append(f"\\fill[ink] {view(mul(2, W1))} circle (1.4pt) node[right] {{$2\\mathbf{{w}}_1$}};")
        out.append(panel_label("(a) one vector: a line", (0.4, -2.55)))
    out.append("\\end{scope}")
    return "\n".join(out)


def tikz() -> str:
    view = View(az=32, el=18, scale=1.15)
    return panel(view, 0, False) + "\n" + panel(view, 6.8, True)
