"""N4, Chapter 4, fig:dep-opening. Two solutions of the Lorenz system that start 10^-8 apart.

The start xi is the point that the solution from (1, 1, 1) reaches at the time 20 (n4kit.lorenz_start), and the
second start is xi + 10^-8 e_1. Both solutions are computed by 30000 steps of rk4 with h = 0.001, and the figure
draws their first coordinates x(t) for 0 <= t <= 30. The program checks that the two curves agree to 10^-3 up to
t = 10, that the distance of the two points of R^3 first exceeds 1 between t = 17.5 and t = 19, and that a run
with h = 0.0005 gives the same time to within 0.05.
"""

import numpy as np

from mhb.figlib import WIDE, figure, style
from n4kit import lorenz, lorenz_start, rk4

XI = lorenz_start()


def pair(n):
    ts, xs = rk4(lorenz, [*XI, XI[0] + 1e-8, XI[1], XI[2]], 0.0, 30.0, n)
    return ts, xs[:, 0:3], xs[:, 3:6]


TS, A, B = pair(30000)
D = np.linalg.norm(A - B, axis=1)
T_SEP = float(TS[np.argmax(D > 1)])
assert 17.5 < T_SEP < 19, T_SEP
assert np.max(np.abs(A[TS <= 10, 0] - B[TS <= 10, 0])) < 1e-3
ts2, a2, b2 = pair(60000)
assert abs(float(ts2[np.argmax(np.linalg.norm(a2 - b2, axis=1) > 1)]) - T_SEP) < 0.05
assert np.max(np.abs(A[:, 0])) < 20

ALT = ("Two curves that oscillate between about minus 18 and 18 over the time from 0 to 30. Up to about the time "
       "18 they lie on top of each other and look like one curve. After the time 18 they part and move "
       "independently. A dashed vertical line marks the time where they part.")
H_IN = 2.3


@figure("n4-dep-opening", size=(WIDE, H_IN), aspect="auto", alt=ALT)
def opening(c):
    c.view(-1.5, 32.2, -23, 23)
    c.axes(0, 30, -20, 20, xlabel="t", ylabel="x", xticks=[10, 20], yticks=[-20, -10, 10, 20], halo=True)
    c.segment((T_SEP, -21), (T_SEP, 21), color="muted", width=style.CTRL, dash="dashed")
    c.path([(float(t), float(x)) for t, x in zip(TS[::5], A[::5, 0])], color="series1", width=style.VECTOR)
    c.path([(float(t), float(x)) for t, x in zip(TS[::5], B[::5, 0])], color="series2", width=style.VECTOR)
