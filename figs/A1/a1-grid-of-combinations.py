"""A1, Chapter 1, fig:grid-of-combinations.

The integer combinations a u + b v of u = (2, 1) and v = (1, 3) form a skewed lattice; 3u + 2v = (8, 9).

The method: the points a u + b v for whole numbers a, b; the route ends at 3u + 2v, checked to be (8, 9).
"""

import os
import sys

sys.path.insert(0, os.path.dirname(__file__))
from _space import VEC, add, mul, pt  # noqa: E402

U, V = (2, 1), (1, 3)
assert (3 * U[0] + 2 * V[0], 3 * U[1] + 2 * V[1]) == (8, 9)
X0, X1, Y0, Y1 = -1.0, 10.0, -1.0, 10.0


def clip(p, d):
    """The part of the line p + t d inside the window, as two points, or None."""
    lo, hi = -1e9, 1e9
    for k, (a, b) in enumerate([(X0, X1), (Y0, Y1)]):
        if abs(d[k]) < 1e-12:
            if not a <= p[k] <= b:
                return None
            continue
        t1, t2 = (a - p[k]) / d[k], (b - p[k]) / d[k]
        lo, hi = max(lo, min(t1, t2)), min(hi, max(t1, t2))
    if lo >= hi:
        return None
    return add(p, mul(lo, d)), add(p, mul(hi, d))


def tikz() -> str:
    out = [f"\\begin{{scope}}[scale=0.62]"]
    out.append(f"\\draw[muted, -{{Stealth[length=1.8mm]}}] ({X0},0) -- ({X1 + 0.5},0) node[right] {{$x$}};")
    out.append(f"\\draw[muted, -{{Stealth[length=1.8mm]}}] (0,{Y0}) -- (0,{Y1 + 0.5}) node[above] {{$y$}};")
    for k in range(-12, 13):
        for p, d in [(mul(k, U), V), (mul(k, V), U)]:
            seg = clip(p, d)
            if seg:
                out.append(f"\\draw[accent!30] {pt(seg[0])} -- {pt(seg[1])};")
    for a in range(-12, 13):
        for b in range(-12, 13):
            q = add(mul(a, U), mul(b, V))
            if X0 <= q[0] <= X1 and Y0 <= q[1] <= Y1:
                out.append(f"\\fill[ink] {pt(q)} circle (2.2pt);")
    # the path 3u + 2v, one step at a time
    p = (0, 0)
    for step in [U, U, U, V, V]:
        q = add(p, step)
        out.append(f"\\draw[accent, {VEC}] {pt(p)} -- {pt(q)};")
        p = q
    out.append(f"\\node[accent, below right] at {pt(mul(0.5, U))} {{$\\mathbf{{u}}$}};")
    out.append(f"\\node[accent, right] at {pt(add(mul(3, U), mul(0.5, V)))} {{$\\mathbf{{v}}$}};")
    out.append(f"\\draw[ink, line width=0.8pt, dashed] (0,0) -- {pt(p)};")
    out.append(f"\\fill[accent] {pt(p)} circle (3.2pt);")
    out.append(f"\\node[ink, above right, fill=white, inner sep=1.5pt] at {pt(p)} "
               f"{{$(8,9) = 3\\mathbf{{u}} + 2\\mathbf{{v}}$}};")
    out.append("\\node[ink, below left] at (0,0) {$O$};")
    out.append("\\end{scope}")
    return "\n".join(out)
