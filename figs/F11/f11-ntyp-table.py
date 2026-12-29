"""F11, Chapter 5, fig:ntyp-table. Points and loops of five types, one type in each row.

The left column names the type. The middle column shows points of the type that no path joins. The right column shows
one point with its loops other than refl: none for 1, 2 and N, the loop ua(exch) at 2 in U_0, and the loops loop and
loop^{-1} at base in the circle. The program checks the counts in each row, that every drawn loop is closed at its
point and turns once, and that every row stays inside its band.
"""

import numpy as np

from f11ntyp import mid_arrow, petal, winding
from mhb.figlib import figure

W, H = 4.6, 3.0
ROWS = 5
BAND = H / ROWS
YC = [H - BAND * (i + 0.5) for i in range(ROWS)]
NAMES = [r"\mathbf{1}", r"\mathbf{2}", r"\mathbb{N}", r"\mathcal{U}_0", r"S^1"]
POINTS = [[r"\star"], [r"0_{\mathbf{2}}", r"1_{\mathbf{2}}"], ["0", "1", "2", "3"],
          [r"\mathbf{0}", r"\mathbf{1}", r"\mathbf{2}"], [r"\mathrm{base}"]]
BASE = [r"\star", r"0_{\mathbf{2}}", "0", r"\mathbf{2}", r"\mathrm{base}"]
LOOPS = [[], [], [], [(0, r"\mathrm{ua}(\mathrm{exch})", "series2")],
         [(0, r"\mathrm{loop}", "series1"), (180, r"\mathrm{loop}^{-1}", "series3")]]
assert [len(p) for p in POINTS] == [1, 2, 4, 3, 1] and [len(lp) for lp in LOOPS] == [0, 0, 0, 1, 2]
XP, DX, XL = 0.95, 0.5, 3.45
CURVES = []
for i, row in enumerate(LOOPS):
    q = np.array([XL, YC[i]])
    cs = []
    for ang, lab, col in row:
        lp = petal(q, ang, 0.5, 28)
        assert np.allclose(lp[0], q) and np.allclose(lp[-1], q)
        assert abs(winding(lp[:-1], q + 0.25 * np.array([np.cos(np.radians(ang)), np.sin(np.radians(ang))]))) == 1
        assert np.all(np.abs(lp[:, 1] - YC[i]) < BAND / 2)
        cs.append((lp, lab, col, ang))
    CURVES.append(cs)
ALT = ("Five rows with the types 1, 2, N, U zero and S one at the left. In the middle, the points of each type that no "
       "path joins: star; 0 and 1 of 2; 0, 1, 2 and 3 of N; the types 0, 1 and 2 in U zero; and base. At the right, one "
       "point of each type with its loops other than refl. The first three rows have none. The row of U zero has the "
       "loop ua of exch at the point 2. The row of the circle has the loop to the right and its inverse to the left.")


@figure("f11-ntyp-table", size=(W, H), alt=ALT)
def table(c):
    c.view(0, W, 0, H)
    for i in range(1, ROWS):
        c.segment((0.05, H - BAND * i), (W - 0.05, H - BAND * i), color="light", width=0.5)
    c.segment((0.6, 0.05), (0.6, H - 0.05), color="light", width=0.5)
    c.segment((2.75, 0.05), (2.75, H - 0.05), color="light", width=0.5)
    for i in range(ROWS):
        c.label((0.3, YC[i]), NAMES[i], pos="center", size="footnotesize")
        for k, lab in enumerate(POINTS[i]):
            c.point((XP + DX * k, YC[i]), lab, pos="right", size="scriptsize")
        q = (XL, YC[i])
        for lp, lab, col, ang in CURVES[i]:
            c.curve(lp, color=col, width=0.9)
            mid_arrow(c, lp, color=col, at=0.3)
            c.label(lp[len(lp) // 2], lab, pos="right" if ang == 0 else "left", color=col, size="scriptsize")
        c.point(q, BASE[i], pos="below", size="scriptsize", gap=3.0)
