"""P6, Chapter 4, fig:bdg-sgn-integral. The integral of sgn(B) against B along one path.

The path of ex:itoi-three-sums: 2000 steps on [0, 1] from SplitMix64 with the seed 2026, the Source of
examples/P6/maxima. (a) The path B. (b) The running left sum of sgn(B) dB (solid) and |B| (dashed). The program checks
the end values B_1 = -0.0520 and Y_1 = -0.3581 of the test TestSgnPath.
"""

import math

import numpy as np
from mhb.figlib import FULL, figure

from _bdg import normals, thin

N = 2000
T = np.linspace(0, 1, N + 1)
B = np.concatenate([[0.0], np.cumsum(math.sqrt(1 / N) * normals(2026, N))])
Y = np.concatenate([[0.0], np.cumsum(np.where(B[:-1] > 0, 1.0, -1.0) * np.diff(B))])

assert round(float(B[-1]), 4) == -0.0520 and round(float(Y[-1]), 4) == -0.3581
assert -0.2 < B.min() and B.max() < 0.8 and -0.5 < Y.min() and Y.max() < 0.8

ALT = ("Two panels. The first one shows a ragged Brownian path on the time interval from 0 to 1. It dips a little "
       "below 0 at the start, rises to about 0.7 near the middle and comes back to about 0 at the end. The second "
       "one shows a dashed curve, the absolute value of the path, and a solid curve that starts at 0, moves with "
       "the path and against it in turns, and ends at about -0.36.")


@figure("p6-bdg-sgn-integral", size=(FULL, 2.1), panels=2, share=False, aspect="auto", alt=ALT)
def sgn_integral(a, b):
    a.axes(0, 1, -0.2, 0.8, xlabel="t", ylabel="B_t", xticks=[0.5, 1], yticks=[0.4, 0.8], over=0.06,
           origin=(0, -0.2), zero="")
    a.path([(0, 0), (1, 0)], color="muted", width=0.3)
    a.curve(thin(T, B, 300), color="series1", width=0.5)
    b.axes(0, 1, -0.5, 0.8, xlabel="t", ylabel="", xticks=[0.5, 1], yticks=[-0.4, 0.4, 0.8], over=0.06,
           origin=(0, -0.5), zero="")
    b.path([(0, 0), (1, 0)], color="muted", width=0.3)
    b.curve(thin(T, np.abs(B), 300), color="series2", width=0.6, dash="dashed")
    b.curve(thin(T, Y, 300), color="series1", width=0.6)
