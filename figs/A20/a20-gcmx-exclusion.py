"""The search tree of the exclusion lemma (A20, Chapter 1, Section 1.6).

A connected diagram that contains no diagram of the two affine lists passes steps (a), (b) and (c) and is a tree with
edges of one, two or three lines. Then it splits by the largest number of lines on an edge. Each box gives the
condition and the finite diagrams that are left; the muted line under it names the affine diagrams that the steps
use to cut the other cases off.
"""
import os
import sys

sys.path.insert(0, os.path.dirname(__file__))
from mhb.figlib import FULL, figure  # noqa: E402

ALT = ("A tree of five boxes. The top box says: connected, and no diagram of the affine lists inside. An arrow, "
       "marked with steps (a), (b) and (c), which use A1(1), A2(2), the cycles, D4(1) and D(1), leads to a box that "
       "says: a tree with one, two or three lines on each edge, and at most one vertex of degree three. "
       "Three arrows go down from it. The left one leads to: a triple edge, and the diagram G2 is left; it is marked "
       "with step (d), which uses G2(1) and D4(3). The middle one leads to: a double edge, no triple edge, and the "
       "diagrams B n, C n and F4 are left; it is marked with steps (e) and (f), which use C(1), D(2), A even(2), "
       "B(1), A odd(2), F4(1) and E6(2). The right one leads to: single edges only, and the diagrams A n, D n, E6, "
       "E7 and E8 are left; it is marked with step (g), which uses E6(1), E7(1) and E8(1).")


def box(c, x, y, w, h, lines, sizes):
    c.rounded_rect(x - w / 2, y - h / 2, x + w / 2, y + h / 2, 0.18, color="ink", width=0.6)
    k = len(lines)
    for i, (t, s) in enumerate(zip(lines, sizes)):
        c.text((x, y + (k - 1) / 2 * 0.42 - i * 0.42), t, size=s)


@figure("a20-gcmx-exclusion", size=(FULL, 2.45), aspect="auto", alt=ALT)
def draw(c):
    c.view(-6.3, 6.3, 0.9, 7.2)
    box(c, 0, 6.55, 6.4, 0.7, ["connected, no diagram of the affine lists inside"], ["footnotesize"])
    c.arrow((0, 6.2), (0, 5.3))
    c.text((0.25, 5.75), "(a), (b), (c): no $A_1^{(1)}$, $A_2^{(2)}$, $A_{k}^{(1)}$, $D_4^{(1)}$, $D_\\ell^{(1)}$",
           pos="right", size="scriptsize", color="muted")
    box(c, 0, 4.85, 6.4, 0.9, ["a tree with 1, 2 or 3 lines on each edge", "and at most one vertex of degree 3"],
        ["footnotesize", "footnotesize"])
    cols = [
        (-4.2, ["a triple edge", "$G_2$"], ["(d): $G_2^{(1)}$, $D_4^{(3)}$"]),
        (0.0, ["a double edge, no triple", "$B_n$, $C_n$, $F_4$"],
         ["(e): $C_m^{(1)}$, $D_{m+1}^{(2)}$, $A_{2m}^{(2)}$,", "$B_\\ell^{(1)}$, $A_{2\\ell-1}^{(2)}$",
          "(f): $F_4^{(1)}$, $E_6^{(2)}$"]),
        (4.2, ["single edges only", "$A_n$, $D_n$, $E_6$, $E_7$, $E_8$"],
         ["(g): $E_6^{(1)}$, $E_7^{(1)}$, $E_8^{(1)}$"]),
    ]
    for x, lines, used in cols:
        c.arrow((x * 0.45, 4.4), (x, 3.35))
        box(c, x, 2.85, 3.6, 1.0, lines, ["footnotesize", "small"])
        for i, t in enumerate(used):
            c.text((x, 1.95 - i * 0.42), t, size="scriptsize", color="muted")
