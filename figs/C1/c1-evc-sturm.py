"""C1, Chapter 9, fig:evc-sturm. The Sturm count of a symmetric tridiagonal matrix. T is 6 x 6 with diagonal
(2, -1, 3, 0, 1, 4) and off-diagonal 1. The count nu(x), the number of negative pivots of T - xI, is the number of
eigenvalues of T below x. The program draws nu as a staircase on [-3, 6], the Gershgorin interval [-3, 5] that
contains the spectrum, and the bisection intervals for the third eigenvalue. It checks that nu jumps by one at each
eigenvalue computed by numpy, and that 30 bisection steps from the Gershgorin interval find the third eigenvalue
1.2245 to within 1e-8."""

import numpy as np

from _evc import sturm_count
from mhb.figlib import WIDE, figure

A = [2.0, -1, 3, 0, 1, 4]
B = [1.0] * 5
T = np.diag(A) + np.diag(B, 1) + np.diag(B, -1)
W = np.linalg.eigvalsh(T)
for k, w in enumerate(W):
    assert sturm_count(A, B, w - 1e-9) == k and sturm_count(A, B, w + 1e-9) == k + 1
LO, HI = -3.0, 5.0
assert all(LO < w < HI for w in W)
INTERVALS = []
lo, hi = LO, HI
for _ in range(30):
    INTERVALS.append((lo, hi))
    mid = (lo + hi) / 2
    if sturm_count(A, B, mid) >= 3:
        hi = mid
    else:
        lo = mid
assert abs((lo + hi) / 2 - W[2]) < 1e-8

ALT = ("A staircase plot of the Sturm count nu(x) from 0 to 6 against x from -3 to 6. The count is 0 left of the "
       "smallest eigenvalue -1.55 and rises by one at each eigenvalue -1.55, -0.80, 1.22, 2.25, 3.55 and 4.33, "
       "which are marked on the x axis. Below the axis, five nested bars show the first bisection intervals for the "
       "third eigenvalue, starting with the Gershgorin interval [-3, 5] and halving toward 1.22.")


@figure("c1-evc-sturm", size=(WIDE, 2.3), aspect="auto", alt=ALT)
def plot(c):
    # The name x goes right of the arrow, clear of the tick label 6.
    c.label((6.3, 0), "x", pos="right", gap=2)
    c.axes(-3.2, 6.2, -2.9, 6.6, xlabel="", ylabel="\\nu(x)", xticks=[-3, -2, -1, 0, 1, 2, 3, 4, 5, 6],
           yticks=[1, 2, 3, 4, 5, 6], xticklabels=["-3", "-2", "-1", "0", "1", "2", "3", "4", "5", "6"],
           yticklabels=["1", "2", "3", "4", "5", "6"], origin=(-3.2, 0), zero="", grid=False, over=0.1)
    for k in range(1, 7):
        c.segment((-3.2, k), (6.2, k), color="light", width=0.3)
    xs = [-3.0] + list(W) + [6.0]
    for k in range(7):
        c.segment((xs[k], k), (xs[k + 1], k), color="ink", width=1.1)
        if 0 < k:
            c.point((xs[k], k), r=1.4, color="ink")
        if k < 6:
            c.point((xs[k + 1], k), r=1.4, color="ink", hollow=True)
    for w in W:
        c.point((w, 0), r=1.6, color="accent")
    for i, (lo, hi) in enumerate(INTERVALS[:5]):
        yy = -1.1 - 0.38 * i
        c.segment((lo, yy), (hi, yy), color="accent", width=1.4)
    c.label((5, -1.1), "\\text{bisection}", pos="right", size="scriptsize", color="accent", gap=3)
