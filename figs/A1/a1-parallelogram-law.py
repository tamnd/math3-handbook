"""A1, Chapter 1, fig:parallelogram-law.

The parallelogram law: the squares of the two diagonals add up to the squares of the four sides.

The method: the program checks |u + v|^2 + |u - v|^2 = 2|u|^2 + 2|v|^2 for the drawn vectors.
"""

import math
import os
import sys

sys.path.insert(0, os.path.dirname(__file__))
from _space import CONSTR, VEC, add, mul, pt  # noqa: E402

U, V = (4, 0.5), (1.3, 2.4)
assert abs(math.hypot(U[0] + V[0], U[1] + V[1]) ** 2 + math.hypot(U[0] - V[0], U[1] - V[1]) ** 2
           - 2 * math.hypot(*U) ** 2 - 2 * math.hypot(*V) ** 2) < 1e-9


def tikz() -> str:
    S = add(U, V)
    out = [f"\\fill[accent!8] (0,0) -- {pt(U)} -- {pt(S)} -- {pt(V)} -- cycle;"]
    out.append(f"\\draw[{CONSTR}] {pt(U)} -- {pt(S)} -- {pt(V)};")
    out.append(f"\\draw[ink, {VEC}] (0,0) -- {pt(U)};")
    out.append(f"\\draw[ink, {VEC}] (0,0) -- {pt(V)};")
    out.append(f"\\draw[accent, {VEC}] (0,0) -- {pt(S)};")
    out.append(f"\\draw[accent, dashed, {VEC}] {pt(V)} -- {pt(U)};")
    out.append(f"\\node[ink, below] at {pt(mul(0.5, U))} {{$\\mathbf{{u}}$}};")
    out.append(f"\\node[ink, left] at {pt(mul(0.5, V))} {{$\\mathbf{{v}}$}};")
    out.append(f"\\node[accent, above left] at {pt(mul(0.72, S))} {{$\\mathbf{{u}}+\\mathbf{{v}}$}};")
    out.append(f"\\node[accent, below left] at {pt(add(V, mul(0.72, (U[0] - V[0], U[1] - V[1]))))} "
               f"{{$\\mathbf{{u}}-\\mathbf{{v}}$}};")
    out.append("\\fill[ink] (0,0) circle (1.3pt) node[below left] {$O$};")
    return "\n".join(out)
