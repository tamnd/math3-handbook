"""C8, Chapter 5, fig:symn-similarity. The running Kepler orbit and the similar orbit with the factor c = 2.25.

The second orbit starts at (2.25, 0) with the speed 0.8. The program integrates both over one period, 14.993321 and
3.375 times as much, asserts that they close, and that the second is 2.25 times the first at equal phases.
"""

import numpy as np
from symnkit import PERIOD, kepler, points, rk4

from mhb.figlib import figure, style

C = 2.25
assert abs(PERIOD - 14.993321) < 5e-7 and abs(C ** 1.5 * PERIOD - 50.60246) < 5e-6
A = rk4(kepler, (1, 0, 0, 1.2), PERIOD, 6000)
B = rk4(kepler, (C, 0, 0, 0.8), C ** 1.5 * PERIOD, 6000)
assert np.max(np.abs(A[-1] - A[0])) < 1e-8 and np.max(np.abs(B[-1] - B[0])) < 1e-8
assert np.max(np.abs(B[:, :2] - C * A[:, :2])) < 1e-8

ALT = ("Two ellipses of the same shape around one point, the outer one 2.25 times as large. Each has twelve dots, which "
       "are close together on the left and far apart on the right. Thin rays from the common point join the dots of "
       "the two ellipses in pairs.")


@figure("c8-symn-similarity", size=(4.8, 3.2), alt=ALT)
def similarity(c):
    c.view(-6.1, 2.7, -3.9, 3.9)
    for j in range(0, 6000, 500):
        c.segment((0, 0), tuple(map(float, B[j, :2])), color="muted", width=style.CTRL)
    c.path(points(A[::20, :2]), color="series1", width=style.CURVE)
    c.path(points(B[::20, :2]), color="series2", width=style.CURVE)
    for j in range(0, 6000, 500):
        c.point(tuple(map(float, A[j, :2])), color="series1", r=1.8)
        c.point(tuple(map(float, B[j, :2])), color="series2", r=1.8)
    c.point((0, 0), color="ink", r=2.6)
