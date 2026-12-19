"""A1, Chapter 2, fig:row-op-pencil.

A row operation changes one line of the row picture, but the new line passes through the same
point: R2 - 3 R1 turns 3x + 2y = 11 into 8y = 8, the line y = 1, which still crosses x - 2y = 1 at (3, 1)."""

import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from _c2 import CURVE, clip_line, f, grid2d, pt  # noqa: E402

R1 = (1, -2, 1)
R2 = (3, 2, 11)
C = 3                                            # the multiple of R1 that is subtracted
NEW = tuple(b - C * a for a, b in zip(R1, R2))   # (0, 8, 8)
X0, X1, Y0, Y1 = -1, 6, -2, 5


def eq(a, b, c):
    s = "" if a == 0 else ("x" if a == 1 else f"{a}x")
    if b:
        t = "y" if abs(b) == 1 else f"{abs(b)}y"
        s = (s + (" + " if b > 0 else " - ") + t) if s else (t if b > 0 else "-" + t)
    return f"{s} = {c}"


def tikz() -> str:
    out = ["\\begin{scope}[x=0.75cm, y=0.75cm]"]
    out += [t for t in grid2d(X0, X1, Y0, Y1) if "at (0,1) {$1$}" not in t]  # the line 8y = 8 runs through it
    for (a, b, c), st, lab, xl, dy in [(R1, f"ink, {CURVE}", "R_1", 5.6, 0.55),
                                        (R2, f"muted, {CURVE}, dashed", "R_2", 4.6, -0.2),
                                        (NEW, f"accent, {CURVE}", f"R_2 - {C}R_1", -1.15, -1)]:
        p, q = clip_line(a, b, c, X0, X1, Y0, Y1)
        out.append(f"\\draw[{st}] {pt(p)} -- {pt(q)};")
        yl = (c - a * xl) / b
        col = st.split(",")[0]
        if dy == -1:      # the label sits left of the grid, at the end of its line
            anchor, xl = ", anchor=east", xl
        elif dy < 0:
            anchor, xl = ", anchor=west", xl + 0.3
        else:
            anchor = ""
        out.append(f"\\node[{col}, fill=white, inner sep=1.5pt, font=\\small{anchor}] at ({f(xl)},{f(yl + max(dy, 0))}) {{${lab}\\colon\\ {eq(a, b, c)}$}};")
    assert R1[0] * 3 + R1[1] * 1 == R1[2] and NEW[0] * 3 + NEW[1] * 1 == NEW[2]
    out.append("\\fill[ink] (3,1) circle (2.6pt);")
    out.append("\\node[ink, below right=2pt and 4pt, fill=white, inner sep=1pt, font=\\small] at (3,1) {$(3, 1)$};")
    out.append("\\end{scope}")
    return "\n".join(out)
