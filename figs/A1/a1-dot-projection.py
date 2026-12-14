"""A1, Chapter 1, fig:dot-shadow.

The dot product as a length times a shadow: u . v = |u| times the signed length of the shadow of v on u.

The method: the foot of the perpendicular is p = (u . v / u . u) u = (2, 1); the program checks p, that
v - p is orthogonal to u, and that u . v = |u| |p| = 10.
"""

import math
import os
import sys

sys.path.insert(0, os.path.dirname(__file__))
from _space import VEC, angle_of, arc, dot, mul, norm, pt, right_angle, sub  # noqa: E402

U, V = (4, 2), (1, 3)
assert (U[0] * V[0] + U[1] * V[1]) == 10 and (U[0] * (V[0] - 2) + U[1] * (V[1] - 1)) == 0
assert abs(math.hypot(*U) * math.hypot(2, 1) - 10) < 1e-12


def tikz() -> str:
    P = mul(dot(U, V) / dot(U, U), U)          # the foot of the perpendicular from v: (2, 1)
    out = ["\\draw[muted!35, very thin] (-0.5,-1) grid (5,4);"]
    out.append(f"\\draw[muted, dashed] {pt(mul(-0.12, U))} -- {pt(mul(1.2, U))};")
    out.append(f"\\draw[ink, densely dashed] {pt(V)} -- {pt(P)};")
    out.append(right_angle(P, sub(V, P), mul(-1, U)))
    # the shadow, drawn beside the line of u
    n = (-U[1] / norm(U), U[0] / norm(U))
    off = mul(-0.38, n)
    a, b = off, (P[0] + off[0], P[1] + off[1])
    out.append(f"\\draw[accent, line width=2.2pt] {pt(a)} -- {pt(b)};")
    mid = mul(0.5, (a[0] + b[0], a[1] + b[1]))
    out.append(f"\\node[accent, below right, inner sep=1pt] at {pt(mid)} "
               f"{{$\\lVert\\mathbf{{v}}\\rVert\\cos\\theta$}};")
    out.append(f"\\draw[ink, {VEC}] (0,0) -- {pt(U)};")
    out.append(f"\\draw[ink, {VEC}] (0,0) -- {pt(V)};")
    out.append(arc((0, 0), 0.8, angle_of(U), angle_of(V)))
    t = math.radians((angle_of(U) + angle_of(V)) / 2)
    out.append(f"\\node[ink] at {pt((1.08 * math.cos(t), 1.08 * math.sin(t)))} {{$\\theta$}};")
    out.append(f"\\node[ink, below right] at {pt(U)} {{$\\mathbf{{u}} = (4,2)$}};")
    out.append(f"\\node[ink, above] at {pt(V)} {{$\\mathbf{{v}} = (1,3)$}};")
    out.append(f"\\fill[ink] {pt(P)} circle (1.5pt);")
    out.append(f"\\node[ink, above left] at {pt(mul(0.5, V))} {{$\\lVert\\mathbf{{v}}\\rVert$}};")
    out.append("\\node[ink, below left] at (0,0) {$O$};")
    return "\n".join(out)
