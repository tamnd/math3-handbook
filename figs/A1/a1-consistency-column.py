"""A1, Chapter 2, fig:consistency-column.

The column picture when the columns lie on one line: a1 = (1, 2) and a2 = (2, 4). Their
combinations fill only that line. The right side b = (3, 6) is on it, so A x = b has solutions; the
right side b' = (4, 3) is not, so A x = b' has none."""

import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from _c2 import ARROW, VECTOR, clip_line, f, grid2d, pt  # noqa: E402

A1, A2 = (1, 2), (2, 4)
B_IN, B_OUT = (3, 6), (4, 3)
X0, X1, Y0, Y1 = -1, 5, -1, 7


def on_line(v):
    return A1[0] * v[1] - A1[1] * v[0] == 0


def tikz() -> str:
    assert A1[0] * A2[1] - A1[1] * A2[0] == 0 and on_line(B_IN) and not on_line(B_OUT)
    out = ["\\begin{scope}[x=0.6cm, y=0.6cm]"]
    out += grid2d(X0, X1, Y0, Y1, label_x="", label_y="")
    p, q = clip_line(A1[1], -A1[0], 0, X0, X1, Y0, Y1)
    out.append(f"\\draw[accent!30, line width=5pt] {pt(p)} -- {pt(q)};")
    out.append(f"\\node[accent, font=\\small, anchor=west, align=left] at {pt(q)} {{$x_1\\mathbf{{a}}_1 + x_2\\mathbf{{a}}_2$}};")
    out.append(f"\\draw[muted, {VECTOR}, {ARROW}] (0,0) -- {pt(A2)} node[pos=1, left, font=\\small] {{$\\mathbf{{a}}_2$}};")
    out.append(f"\\draw[ink, {VECTOR}, {ARROW}] (0,0) -- {pt(A1)} node[pos=1, right, font=\\small] {{$\\mathbf{{a}}_1$}};")
    out.append(f"\\fill[accent] {pt(B_IN)} circle (2.6pt) node[accent, right=2pt, font=\\small] {{$\\mathbf{{b}} = ({B_IN[0]}, {B_IN[1]})$}};")
    out.append(f"\\draw[ink, line width=0.9pt] ({B_OUT[0] - 0.15},{B_OUT[1] - 0.15}) -- ({B_OUT[0] + 0.15},{B_OUT[1] + 0.15}) "
               f"({B_OUT[0] - 0.15},{B_OUT[1] + 0.15}) -- ({B_OUT[0] + 0.15},{B_OUT[1] - 0.15});")
    out.append(f"\\node[ink, right=4pt, font=\\small] at {pt(B_OUT)} {{$\\mathbf{{b}}' = ({B_OUT[0]}, {B_OUT[1]})$}};")
    out.append("\\end{scope}")
    return "\n".join(out)
