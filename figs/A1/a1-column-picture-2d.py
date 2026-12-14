"""A1, Chapter 2, fig:column-picture-2d.

The column picture of x - 2y = 1, 3x + 2y = 11: the columns a1 = (1, 3) and a2 = (-2, 2) are
vectors, and the solution x = 3, y = 1 says how many of each to add: 3 a1 + 1 a2 = b = (1, 11).
The program checks the sum before it draws the arrows head to tail."""

import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from _c2 import ARROW, VECTOR, grid2d, pt  # noqa: E402

A1 = (1, 3)
A2 = (-2, 2)
X, Y = 3, 1                      # the solution of the system
B = (1, 11)


def tikz() -> str:
    assert (X * A1[0] + Y * A2[0], X * A1[1] + Y * A2[1]) == B
    out = ["\\begin{scope}[x=0.5cm, y=0.5cm]"]
    out += grid2d(-3, 4, -1, 12, label_x="", label_y="", ticks=False)
    for k in range(-3, 5):
        if k:
            out.append(f"\\node[muted, font=\\scriptsize, below] at ({k},0) {{${k}$}};")
    for k in range(2, 13, 2):
        out.append(f"\\node[muted, font=\\scriptsize, left] at (0,{k}) {{${k}$}};")
    # the columns themselves, from the origin
    out.append(f"\\draw[muted, {VECTOR}, {ARROW}] (0,0) -- {pt(A1)} node[pos=0.6, right, font=\\small] {{$\\mathbf{{a}}_1$}};")
    out.append(f"\\draw[muted, {VECTOR}, {ARROW}] (0,0) -- {pt(A2)} node[pos=1, above left, font=\\small] {{$\\mathbf{{a}}_2$}};")
    # X copies of a1, then Y copies of a2, head to tail: the combination, in the accent
    p = (0, 0)
    for k in range(X):
        q = (p[0] + A1[0], p[1] + A1[1])
        out.append(f"\\draw[accent, {VECTOR}, {ARROW}] {pt(p)} -- {pt(q)};")
        p = q
    out.append(f"\\node[accent, right=3pt, font=\\small] at (2,6) {{${X}\\mathbf{{a}}_1$}};")
    for k in range(Y):
        q = (p[0] + A2[0], p[1] + A2[1])
        out.append(f"\\draw[accent, {VECTOR}, {ARROW}] {pt(p)} -- {pt(q)};")
        mid = ((p[0] + q[0]) / 2, (p[1] + q[1]) / 2)
        out.append(f"\\node[accent, below left, font=\\small] at {pt(mid)} {{$\\mathbf{{a}}_2$}};")
        p = q
    out.append(f"\\draw[ink, {VECTOR}, {ARROW}] (0,0) -- {pt(B)};")
    # to the right of the tip, clear of the y axis and its tick labels
    out.append(f"\\node[ink, anchor=west, font=\\small] at ({B[0] + 0.3},{B[1]}) {{$\\mathbf{{b}} = ({B[0]}, {B[1]})$}};")
    out.append("\\end{scope}")
    return "\n".join(out)
