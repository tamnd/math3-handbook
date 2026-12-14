"""A1, Chapter 1, fig:cauchy-schwarz.

Cauchy-Schwarz: the projection p of v on the line of u is never longer than v; equal length only on one line.

The method: in each panel p = (u . v / u . u) u; the program checks |p| < |v| on the left and p = v on
the right.
"""

import os
import sys

sys.path.insert(0, os.path.dirname(__file__))
from _space import CONSTR, VEC, dot, mul, panel_label, pt, right_angle, sub  # noqa: E402

U = (3, 1)


def panel(v, dx: float, title: str) -> str:
    p = mul(dot(U, v) / dot(U, U), U)
    out = [f"\\begin{{scope}}[xshift={dx}cm]"]
    out.append(f"\\draw[{CONSTR}, dashed] {pt(mul(-0.35, U))} -- {pt(mul(1.45, U))};")
    out.append(f"\\node[ink, below right] at {pt(U)} {{$\\mathbf{{u}}$}};")
    if dot(sub(v, p), sub(v, p)) > 1e-9:
        out.append(f"\\draw[ink, {VEC}] (0,0) -- {pt(U)};")
    if dot(sub(v, p), sub(v, p)) > 1e-9:
        out.append(f"\\draw[accent, {VEC}] {pt(p)} -- {pt(v)};")
        out.append(f"\\node[accent, right] at {pt(mul(0.5, (p[0] + v[0], p[1] + v[1])))} "
                   f"{{$\\mathbf{{v}}-\\mathbf{{p}}$}};")
        out.append(right_angle(p, sub(v, p), mul(-1, U)))
        out.append(f"\\draw[accent!35, line width=3pt] (0,0) -- {pt(p)};")
        out.append(f"\\node[ink, below] at {pt(mul(0.5, p))} {{$\\mathbf{{p}}$}};")
        out.append(f"\\draw[ink, {VEC}] (0,0) -- {pt(v)};")
        out.append(f"\\node[ink, above left] at {pt(mul(0.6, v))} {{$\\mathbf{{v}}$}};")
    else:
        out.append(f"\\draw[accent, {VEC}] (0,0) -- {pt(v)};")
        out.append(f"\\node[accent, above left] at {pt(v)} {{$\\mathbf{{v}} = \\mathbf{{p}}$}};")
        out.append(f"\\draw[ink, {VEC}] (0,0) -- {pt(U)};")
    out.append("\\fill[ink] (0,0) circle (1.3pt) node[below left] {$O$};")
    out.append(panel_label(title, (1.6, -0.75)))
    out.append("\\end{scope}")
    return "\n".join(out)


def tikz() -> str:
    return panel((1.5, 2.5), 0, "(a) $\\mathbf{v}$ off the line") + "\n" + \
        panel((4.5, 1.5), 6.4, "(b) $\\mathbf{v}$ on the line")
