"""P7, Chapter 9, fig:mltp-chosen-intervals. Twenty parameters, each with an estimate from N(theta, 1). A parameter is chosen if
its estimate is more than 1.96 from 0. (a) The 95 percent intervals. (b) The intervals of the chosen ones with the level
1 - 0.05 R/20. The data are simulated with a fixed seed.
"""

import math

import numpy as np

from mhb.figlib import FULL, figure

THETA = np.array([0.0] * 8 + [0.5] * 4 + [1.0] * 4 + [2.0, 2.0, 3.0, 4.0])
M = len(THETA)


def cut(a):
    lo, hi = 0.0, 10.0
    for _ in range(80):
        mid = (lo + hi) / 2
        lo, hi = (mid, hi) if 0.5 * math.erfc(mid / math.sqrt(2)) > a else (lo, mid)
    return lo


Z = cut(0.025)
rng = np.random.default_rng(25)
X = THETA + rng.standard_normal(M)
CHOSEN = [i for i in range(M) if abs(X[i]) > Z]
R = len(CHOSEN)
W = cut(0.05 * R / M / 2)
MISS = [i for i in range(M) if abs(X[i] - THETA[i]) > Z]
AFTER = [i for i in CHOSEN if abs(X[i] - THETA[i]) > W]
assert R == 7 and MISS == [3, 8] and MISS == [i for i in MISS if i in CHOSEN] and AFTER == []
assert [i for i in CHOSEN if abs(X[i]) < W] == [3, 15] and abs(W - 2.376) < 5e-4

ALT = ("(a) Twenty vertical intervals with a dot at each true value. Seven intervals are thick and do not meet the line at 0. The thick ones at "
       "the places 4 and 9 miss their dots. (b) The same seven intervals, now longer. Each of them covers its dot. Those at 4 and 16 now "
       "meet the line at 0.")


@figure("p7-mltp-chosen-intervals", size=(FULL, 2.7), panels=2, share=False, aspect="auto", alt=ALT)
def intervals(a, b):
    for c, half, show in ((a, Z, range(M)), (b, W, CHOSEN)):
        c.axes(0, M + 0.8, -5, 8, xlabel="i", ylabel="", xticks=[5, 10, 15, 20], yticks=[-4, -2, 0, 2, 4, 6, 8], over=0.0, zero="", origin=(0, -5))
        c.construction((0, 0), (M + 0.8, 0))
        for i in show:
            on = i in CHOSEN
            c.segment((i + 1, X[i] - half), (i + 1, X[i] + half), color="accent" if on else "muted", width=1.2 if on else 0.6)
        for i in range(M):
            c.point((i + 1, THETA[i]), r=1.1, hollow=not (i in CHOSEN))
    a.caption = "level 0.95 for all"
    b.caption = "corrected level, chosen ones only"
