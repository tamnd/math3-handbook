"""A1, Chapter 1, fig:triangle-inequality.

The triangle inequality: the side u + v is never longer than the path u then v.

The method: the program checks |u + v| < |u| + |v| for the drawn vectors.
"""

import math
import os
import sys

sys.path.insert(0, os.path.dirname(__file__))
from _space import VEC, add, mul, pt  # noqa: E402

U, V = (3, 0.6), (1.2, 2.2)
assert math.hypot(U[0] + V[0], U[1] + V[1]) < math.hypot(*U) + math.hypot(*V)


def tikz() -> str:
    S = add(U, V)
    out = [f"\\fill[accent!8] (0,0) -- {pt(U)} -- {pt(S)} -- cycle;"]
    out.append(f"\\draw[ink, {VEC}] (0,0) -- {pt(U)};")
    out.append(f"\\draw[ink, {VEC}] {pt(U)} -- {pt(S)};")
    out.append(f"\\draw[accent, {VEC}] (0,0) -- {pt(S)};")
    out.append(f"\\node[ink, below] at {pt(mul(0.5, U))} {{$\\mathbf{{u}}$}};")
    out.append(f"\\node[ink, right] at {pt(add(U, mul(0.5, V)))} {{$\\mathbf{{v}}$}};")
    out.append(f"\\node[accent, above left] at {pt(mul(0.5, S))} {{$\\mathbf{{u}}+\\mathbf{{v}}$}};")
    out.append("\\fill[ink] (0,0) circle (1.3pt) node[below left] {$O$};")
    return "\n".join(out)
