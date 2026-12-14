"""A1, Chapter 1, fig:scalar-multiples.

The multiples c v of one vector v fill a line through the origin.

The method: each tip c V is computed, and the program checks that it lies on the line y = x / 2.
"""

import os
import sys

sys.path.insert(0, os.path.dirname(__file__))
from _space import VEC, mul, pt  # noqa: E402

V = (2, 1)
assert all(abs(c * V[1] - (c * V[0]) / 2) < 1e-12 for c in (-2, -1, 0, 0.5, 1, 2, 2.5))


def tikz() -> str:
    out = ["\\draw[muted!35, very thin] (-5,-3) grid (6,4);"]
    out.append("\\draw[muted, -{Stealth[length=1.8mm]}] (-5.3,0) -- (6.4,0);")
    out.append("\\draw[muted, -{Stealth[length=1.8mm]}] (0,-3.3) -- (0,4.4);")
    a, b = mul(-2.6, V), mul(3.0, V)
    out.append(f"\\draw[muted, dashed] {pt(a)} -- {pt(b)};")
    out.append(f"\\draw[ink, {VEC}] (0,0) -- {pt(mul(2.5, V))};")
    out.append(f"\\draw[ink, {VEC}] (0,0) -- {pt(mul(-2, V))};")
    out.append(f"\\draw[accent, {VEC}] (0,0) -- {pt(V)};")
    labels = {-2: "-2\\mathbf{v}", -1: "-\\mathbf{v}", 0: "\\mathbf{0}", 0.5: "\\tfrac12\\mathbf{v}",
              1: "\\mathbf{v}", 2: "2\\mathbf{v}", 2.5: "\\tfrac52\\mathbf{v}"}
    for c, lab in labels.items():
        p = mul(c, V)
        colour = "accent" if c == 1 else "ink"
        out.append(f"\\fill[{colour}] {pt(p)} circle (1.6pt);")
        out.append(f"\\node[{colour}, above left, inner sep=2pt] at {pt(p)} {{${lab}$}};")
    return "\n".join(out)
