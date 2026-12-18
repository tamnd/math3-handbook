"""N10, Chapter 10, fig:chao-box-counting. Box counting for the middle-thirds Cantor set and for the Henon
attractor: log N(eps) against log(1/eps), with N(eps) the number of boxes of side eps that meet the set.

For the Cantor set the boxes are the triadic intervals [j 3^-k, (j + 1) 3^-k), k = 1, ..., 8, and the set is
represented by the left ends of its 2^14 intervals of level 14, in exact integers; the counts are 2^k and the slope
is log 2 / log 3 = 0.6309. For the Henon attractor (x, y) -> (1 - 1.4 x^2 + y, 0.3 x) the boxes are the dyadic squares
of side 2^-k, k = 3, ..., 10, and the set is 10^6 points of the orbit of (0, 0) after 1000 steps, as in alg:chao-box;
the least-squares slope is about 1.23. The dashed lines are the fitted lines. The program checks the Cantor counts
and slope exactly, and that the Henon slope lies between 1.22 and 1.25.
"""

import math

import numpy as np

from chaokit import henon

from mhb.figlib import WIDE, figure, style

LEFT = [0]
for _ in range(14):
    LEFT = [3 * a for a in LEFT] + [3 * a + 2 for a in LEFT]     # left ends of the level-14 intervals, times 3^14
CANTOR = []
for k in range(1, 9):
    n = len({a // 3 ** (14 - k) for a in LEFT})
    assert n == 2 ** k
    CANTOR.append((k * math.log(3), math.log(n)))
SC = np.polyfit([p[0] for p in CANTOR], [p[1] for p in CANTOR], 1)
assert abs(SC[0] - math.log(2) / math.log(3)) < 1e-12
XS, YS = henon(1000000)
HENON = []
for k in range(3, 11):
    n = len(set(zip(np.floor(XS * 2 ** k).astype(int).tolist(), np.floor(YS * 2 ** k).astype(int).tolist())))
    HENON.append((k * math.log(2), math.log(n)))
SH = np.polyfit([p[0] for p in HENON], [p[1] for p in HENON], 1)
assert 1.22 < SH[0] < 1.25, SH

ALT = ("Two rows of dots on logarithmic axes, each on a dashed straight line. The lower row, for the Cantor set, "
       "climbs with slope 0.63 from near the origin to about 5.5; the upper row, for the Henon attractor, starts at "
       "about 4 and climbs with slope 1.23 to about 10.")


@figure("n10-chao-box-counting", size=(WIDE, 2.4), aspect="auto", alt=ALT)
def box(c):
    c.view(-0.8, 10.6, -0.9, 11.6)
    c.axes(0, 9.6, 0, 10.6, xlabel=r"\log(1/\varepsilon)", ylabel=r"\log N(\varepsilon)", xticks=[2, 4, 6, 8],
           yticks=[2, 4, 6, 8, 10], over=0.4)
    for pts, s, col, hollow, name in [(CANTOR, SC, "accent", False, r"\text{Cantor, } 0.63"),
                                      (HENON, SH, "ink", True, r"\text{H\'enon, } 1.23")]:
        x0, x1 = pts[0][0] - 0.6, pts[-1][0] + 0.6
        c.segment((x0, s[0] * x0 + s[1]), (x1, s[0] * x1 + s[1]), color=col, dash="dashed", width=style.CTRL)
        for p in pts:
            c.point(p, color=col, r=1.8, hollow=hollow)
        c.label((x1, s[0] * x1 + s[1]), name, pos="right", color=col, size="small")
