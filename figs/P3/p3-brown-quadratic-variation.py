"""P3, Chapter 13, fig:brown-quadratic-variation. Sums of squared increments along finer partitions.

numpy seed 5. Three paths on [0, 1] from Lévy's construction at level 16. Panel (a) draws, for j = 0, ..., 16, the sum
of the squared increments of each path along the dyadic partition of mesh 2^-j; the sums settle at t = 1. Panel (b)
draws the base 2 logarithm of the sums of absolute increments, which grow like sqrt(2/pi) 2^(j/2), the dashed line.
The program checks that each sum of squares at j = 16 is within 0.03 of 1, and that each sum of absolute increments
at j = 16 is within 5 percent of sqrt(2/pi) 2^8.
"""

import numpy as np

from mhb.figlib import FULL, figure

rng = np.random.default_rng(5)


def levy(level):
    m = 2 ** level
    b = np.zeros(m + 1)
    b[m] = rng.standard_normal()
    gap = m
    for n in range(level):
        mids = np.arange(gap // 2, m, gap)
        b[mids] = (b[mids - gap // 2] + b[mids + gap // 2]) / 2 + np.sqrt(2.0 ** -(n + 2)) * rng.standard_normal(
            len(mids))
        gap //= 2
    return b


J = np.arange(17)
PATHS = [levy(16) for _ in range(3)]
QV = [[float(np.sum(np.diff(p[:: 2 ** (16 - j)]) ** 2)) for j in J] for p in PATHS]
TV = [[float(np.sum(np.abs(np.diff(p[:: 2 ** (16 - j)])))) for j in J] for p in PATHS]
R = np.sqrt(2 / np.pi)
for q, v in zip(QV, TV):
    assert abs(q[-1] - 1) < 0.03
    assert abs(v[-1] / (R * 2 ** 8) - 1) < 0.05
QHI = max(max(q) for q in QV) + 0.2
TLO = min(-1.0, min(float(np.log2(v[0])) for v in TV) - 0.3)

ALT = ("Two panels against the level j from 0 to 16. (a) Three jagged lines that start far apart and settle on the "
       "height 1 from about level 8 on. (b) Three lines that climb steadily with slope one half next to a dashed "
       "straight line.")


@figure("p3-brown-quadratic-variation", size=(FULL, 2.2), panels=2, share=False, aspect="auto", alt=ALT)
def qv(a, b):
    a.axes(0, 16, 0, QHI, xlabel="j", ylabel="", xticks=[4, 8, 12, 16], yticks=[1, 2], over=1.2)
    a.helper((0, 1), (16, 1))
    for k, q in enumerate(QV):
        a.curve(list(zip(J, q)), color=f"series{k + 1}", width=0.7)
    a.caption = r"$\sum_k (\Delta B_k)^2$ at mesh $2^{-j}$"
    b.axes(0, 16, TLO, 9, xlabel="j", ylabel="", xticks=[4, 8, 12, 16], yticks=[0, 4, 8], over=1.2)
    b.path([(0, np.log2(R)), (16, np.log2(R) + 8)], color="muted", width=0.6, dash="dashed")
    for k, v in enumerate(TV):
        b.curve(list(zip(J, np.log2(v))), color=f"series{k + 1}", width=0.7)
    b.caption = r"$\log_2 \sum_k \lvert \Delta B_k \rvert$ at mesh $2^{-j}$"
