"""A1, Chapter 1, fig:angle-cosine.

The triangle with sides u, v and u - v, on which the law of cosines gives the angle formula.

The method: the sides have lengths a = |u|, b = |v|, c = |u - v|, and the program checks the law of cosines
c^2 = a^2 + b^2 - 2ab cos(theta) against u . v = 7 with theta from atan2.
"""

import math
import os
import sys

sys.path.insert(0, os.path.dirname(__file__))
from _space import VEC, add, angle_of, arc, mul, pt, sub  # noqa: E402

U, V = (4, 1), (1, 3)
_th = math.radians(angle_of(V) - angle_of(U))
_a, _b, _c = math.hypot(*U), math.hypot(*V), math.hypot(*sub(U, V))
assert abs(_c ** 2 - (_a ** 2 + _b ** 2 - 2 * _a * _b * math.cos(_th))) < 1e-9
assert abs(_a * _b * math.cos(_th) - 7) < 1e-9


def tikz() -> str:
    out = [f"\\fill[accent!12] (0,0) -- {pt(U)} -- {pt(V)} -- cycle;"]
    out.append(f"\\draw[ink, {VEC}] (0,0) -- {pt(U)};")
    out.append(f"\\draw[ink, {VEC}] (0,0) -- {pt(V)};")
    out.append(f"\\draw[accent, {VEC}] {pt(V)} -- {pt(U)};")
    out.append(arc((0, 0), 0.75, angle_of(U), angle_of(V)))
    t = math.radians((angle_of(U) + angle_of(V)) / 2)
    out.append(f"\\node[ink] at {pt((1.0 * math.cos(t), 1.0 * math.sin(t)))} {{$\\theta$}};")
    out.append(f"\\node[ink, below] at {pt(mul(0.55, U))} {{$\\mathbf{{u}}$}};")
    out.append(f"\\node[ink, left] at {pt(mul(0.5, V))} {{$\\mathbf{{v}}$}};")
    m = mul(0.5, add(U, V))
    out.append(f"\\node[accent, above right] at {pt(m)} {{$\\mathbf{{u}}-\\mathbf{{v}}$}};")
    out.append("\\node[ink, below left] at (0,0) {$O$};")
    # the side lengths a, b, c, inside the triangle
    out.append(f"\\node[muted, above, font=\\small] at {pt(mul(0.6, U))} {{$a$}};")
    out.append(f"\\node[muted, right, font=\\small] at {pt(mul(0.55, V))} {{$b$}};")
    out.append(f"\\node[muted, below left, font=\\small] at {pt(m)} {{$c$}};")
    return "\n".join(out)
