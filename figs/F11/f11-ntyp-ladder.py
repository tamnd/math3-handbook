"""F11, Chapter 5, fig:ntyp-ladder. The levels -2, -1, 0 and 1 with one example each.

Four boxes stand in a row, one for each level, with the level below and the type above. The box of 1 has one point,
the box of 0 has none, the box of N has four of its points and no path between two of them, and the box of the type
of sets of U_0 has the point 2 with its two loops refl and ua(exch). The program checks the number of points in each
box, that every drawn point and loop lies inside its box, and that both loops are closed and turn once.
"""

import numpy as np

from f11ntyp import inside_box, mid_arrow, petal, winding
from mhb.figlib import figure

W, H = 4.8, 2.0
BH, Y0, GAP = 1.15, 0.38, 0.2
WIDTH = [0.8, 0.8, 0.8, 1.5]
X0 = [0.1 + sum(WIDTH[:i]) + GAP * i for i in range(4)]
BOX = [(x, Y0, x + w, Y0 + BH) for x, w in zip(X0, WIDTH)]
assert BOX[-1][2] < W
LEVEL = [-2, -1, 0, 1]
TYPE = [r"\mathbf{1}", r"\mathbf{0}", r"\mathbb{N}", r"\mathcal{U}_0^{\leq 0}"]
P = np.array([X0[3] + WIDTH[3] / 2, Y0 + 0.28])
POINTS = [
    [((X0[0] + WIDTH[0] / 2 - 0.08, Y0 + BH / 2), r"\star")],
    [],
    [((X0[2] + 0.3, Y0 + 0.22 + 0.24 * k), str(k)) for k in range(4)],
    [(tuple(P), r"\mathbf{2}")],
]
assert [len(p) for p in POINTS] == [1, 0, 4, 1]
for b, pts in zip(BOX, POINTS):
    assert all(inside_box(p, *b) for p, _ in pts)
ANG = (118, 62)
LOOPS = [petal(P, a, 0.55, 20) for a in ANG]
for lp, ang in zip(LOOPS, ANG):
    assert np.allclose(lp[0], P) and np.allclose(lp[-1], P) and inside_box(lp, *BOX[3])
    inner = P + 0.27 * np.array([np.cos(np.radians(ang)), np.sin(np.radians(ang))])
    assert abs(winding(lp[:-1], inner)) == 1
ALT = ("Four boxes in a row. Under them the levels minus 2, minus 1, 0 and 1. Above them the types 1, 0, N and the "
       "type of sets of U zero. The first box has one point, star. The second box is empty. The third box has the "
       "points 0, 1, 2 and 3 in a column, with no path between them. The fourth box has the point 2 with two loops, "
       "refl on the left and ua of exch on the right.")


@figure("f11-ntyp-ladder", size=(W, H), alt=ALT)
def ladder(c):
    c.view(0, W, 0, H)
    for (x0, y0, x1, y1), lev, name, pts in zip(BOX, LEVEL, TYPE, POINTS):
        c.rounded_rect(x0, y0, x1, y1, 0.08, color="muted", width=0.6)
        c.label(((x0 + x1) / 2, y0 - 0.16), f"{lev}", pos="center", size="footnotesize")
        c.label(((x0 + x1) / 2, y1 + 0.17), name, pos="center", size="footnotesize")
        for p, lab in pts:
            c.point(p, lab, pos="below" if lab == r"\mathbf{2}" else "right", size="scriptsize")
    for lp, col, lab in zip(LOOPS, ("series1", "series2"), (r"\mathrm{ref\mkern1mu l}", r"\mathrm{ua}(\mathrm{exch})")):
        c.curve(lp, color=col, width=0.9)
        mid_arrow(c, lp, color=col, at=0.3)
        c.label(lp[len(lp) // 2], lab, pos="above", color=col, size="scriptsize", gap=1.5)
