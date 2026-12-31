"""F11, Chapter 5, fig:ntyp-groupoids. Four finite groupoids and their levels -2, -1, 0 and 1.

Each panel is a box with the level below it. The first box has one object and only its identity. The second box is
empty. The third box has two objects joined by an arrow h and its inverse, and one more object apart. The fourth box
has one object with a loop g of order 2. The program computes each level from the components by the rule of Section
5.5, checks it against the label, and checks that every drawing stays in its box.
"""

import numpy as np

from f11ntyp import arc, groupoid_level, inside_box, mid_arrow, petal, winding
from mhb.figlib import figure

W, H = 4.8, 1.8
BW, BH, Y0, GAP = 1.05, 1.15, 0.35, 0.15
X0 = [0.075 + i * (BW + GAP) for i in range(4)]
BOX = [(x, Y0, x + BW, Y0 + BH) for x in X0]
COMPONENTS = [[(1, 1)], [], [(2, 1), (1, 1)], [(1, 2)]]
LEVEL = [groupoid_level(c) for c in COMPONENTS]
assert LEVEL == [-2, -1, 0, 1]
CY = Y0 + BH / 2
O1 = [np.array([X0[0] + BW / 2, CY])]
A, B, C = np.array([X0[2] + 0.2, CY + 0.15]), np.array([X0[2] + 0.85, CY + 0.15]), np.array([X0[2] + 0.52, CY - 0.38])
H1, H2 = arc(A, B, 0.12), arc(B, A, 0.12)
G = np.array([X0[3] + BW / 2, CY - 0.25])
LG = petal(G, 90, 0.6, 24)
assert sum(n for n, _ in COMPONENTS[2]) == 3 and len(COMPONENTS[2]) == 2
assert np.all(H1[1:-1, 1] > A[1]) and np.all(H2[1:-1, 1] < A[1])
assert np.allclose(H1[0], A) and np.allclose(H1[-1], B) and np.allclose(H2[0], B) and np.allclose(H2[-1], A)
assert np.allclose(LG[0], G) and np.allclose(LG[-1], G) and abs(winding(LG[:-1], G + np.array([0, 0.3]))) == 1
assert inside_box(np.vstack(O1), *BOX[0]) and inside_box(np.vstack([A, B, C, H1, H2]), *BOX[2])
assert inside_box(np.vstack([G, LG]), *BOX[3])
ALT = ("Four boxes in a row with the levels minus 2, minus 1, 0 and 1 below them. The first box has one object. The "
       "second box is empty. The third box has two objects joined by an arrow h and its inverse, and a third object "
       "apart. The fourth box has one object with a loop g, and g composed with g is the identity.")


@figure("f11-ntyp-groupoids", size=(W, H), alt=ALT)
def groupoids(c):
    c.view(0, W, 0, H)
    for (x0, y0, x1, y1), lev in zip(BOX, LEVEL):
        c.rounded_rect(x0, y0, x1, y1, 0.08, color="muted", width=0.6)
        c.label(((x0 + x1) / 2, y0 - 0.16), f"{lev}", pos="center", size="footnotesize")
    for p in O1:
        c.point(p)
    for a, lab, side in ((H1, "h", "above"), (H2, "h^{-1}", "below")):
        c.curve(a, color="series1", width=0.9)
        mid_arrow(c, a, color="series1")
        c.label(a[len(a) // 2], lab, pos=side, color="series1", size="scriptsize")
    for p in (A, B, C):
        c.point(p)
    c.curve(LG, color="series2", width=0.9)
    mid_arrow(c, LG, color="series2", at=0.3)
    c.label(LG[len(LG) // 2], "g", pos="above", color="series2", size="scriptsize", gap=1.5)
    c.point(G, r"g \circ g = \mathrm{id}", pos="below", size="scriptsize")
