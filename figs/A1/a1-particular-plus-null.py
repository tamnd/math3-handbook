"""A1, Chapter 2, fig:particular-plus-null.

The solutions of x + 2y = 4 form a line parallel to the line x + 2y = 0 of the homogeneous
equation. Each solution is x_p + t s: one particular solution x_p = (4, 0) plus a solution t s of the
homogeneous equation, with s = (-2, 1)."""

import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from _c2 import ARROW, CURVE, VECTOR, clip_line, f, grid2d, pt  # noqa: E402

A, B, C = 1, 2, 4
XP = (4, 0)
S = (-2, 1)
X0, X1, Y0, Y1 = -3, 6, -2, 4


def tikz() -> str:
    assert A * XP[0] + B * XP[1] == C and A * S[0] + B * S[1] == 0
    out = ["\\begin{scope}[x=0.65cm, y=0.65cm]"]
    # the tick 2 on the y axis would sit on the point x_p + 2s; the tick 5 sits on the line x + 2y = 4,
    # so it is drawn last, on a white box
    ticks = grid2d(X0, X1, Y0, Y1)
    five = [t.replace("below]", "below, fill=white, inner sep=0.5pt]") for t in ticks if "{$5$}" in t]
    out += [t for t in ticks if "at (0,2) {$2$}" not in t and "{$5$}" not in t]
    p, q = clip_line(A, B, 0, X0, X1, Y0, Y1)
    out.append(f"\\draw[muted, {CURVE}, dashed] {pt(p)} -- {pt(q)};")
    out.append(f"\\node[muted, fill=white, inner sep=1pt, font=\\small, anchor=north east] at {pt(p)} {{$x + 2y = 0$}};")
    p, q = clip_line(A, B, C, X0, X1, Y0, Y1)
    out.append(f"\\draw[ink, {CURVE}] {pt(p)} -- {pt(q)};")
    out.append(f"\\node[ink, fill=white, inner sep=1pt, font=\\small, anchor=south west] at (-2.6,3.3) {{$x + 2y = 4$}};")
    out.append(f"\\draw[muted, {VECTOR}, {ARROW}] (0,0) -- {pt(S)} node[pos=0.55, below left=-1pt, font=\\small] {{$\\mathbf{{s}}$}};")
    out.append(f"\\draw[ink, {VECTOR}, {ARROW}] (0,0) -- {pt(XP)} node[pos=0.5, above=1pt, font=\\small] {{$\\mathbf{{x}}_p$}};")
    for t in (1, 2):
        a = (XP[0] + (t - 1) * S[0], XP[1] + (t - 1) * S[1])
        b = (XP[0] + t * S[0], XP[1] + t * S[1])
        out.append(f"\\draw[accent, {VECTOR}, {ARROW}] {pt(a)} -- {pt(b)};")
    end = (XP[0] + 2 * S[0], XP[1] + 2 * S[1])
    out.append(f"\\fill[accent] {pt(end)} circle (2.2pt) node[accent, above right=1pt and 4pt, font=\\small, fill=white, inner sep=1pt] {{$\\mathbf{{x}}_p + 2\\mathbf{{s}}$}};")
    out.append(f"\\fill[ink] {pt(XP)} circle (2.2pt);")
    out += five
    out.append("\\end{scope}")
    return "\n".join(out)
