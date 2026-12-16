"""N4, Chapter 7, fig:bvp-maximum. A subsolution and a supersolution of -u'' = 1 on [0, 1] with u(0) = u(1) = 0.

The solution is u = t(1 - t)/2. The function v = 0.09 sin(pi t) has -v'' = 0.09 pi^2 sin(pi t) <= 1 and v = 0 at the
ends, so it is a subsolution. The function w = 0.6 (t(1 - t) + 0.1) has -w'' = 1.2 >= 1 and w = 0.06 >= 0 at the
ends, so it is a supersolution. The program checks these inequalities and v <= u <= w on a grid, as the comparison
of prop:bvp-green-sign predicts.
"""

import math

import numpy as np

from mhb.figlib import WIDE, figure, style

TS = np.linspace(0.0, 1.0, 401)
U = TS * (1 - TS) / 2
V = 0.09 * np.sin(math.pi * TS)
W = 0.6 * (TS * (1 - TS) + 0.1)
assert 0.09 * math.pi ** 2 <= 1 and 1.2 >= 1
assert np.all(V <= U + 1e-15) and np.all(U <= W)
assert np.min(U - V) >= -1e-15 and abs(V[0]) < 1e-15 and abs(W[0] - 0.06) < 1e-15

ALT = ("Three curves over the interval from 0 to 1. The middle solid curve is the parabola u with peak 1/8. The "
       "dashed curve below it is zero at both ends and stays under u. The dotted curve above it starts and ends at "
       "0.06 and stays over u.")
H_IN = 2.0


@figure("n4-bvp-maximum", size=(WIDE, H_IN), aspect="auto", alt=ALT)
def maximum(c):
    c.view(-0.08, 1.12, -0.025, 0.24)
    c.axes(0, 1.06, 0, 0.22, xlabel="t", ylabel="y", xticks=[0.5, 1], yticks=[0.1, 0.2], over=0.015)
    c.path(list(zip(TS, W)), color="series3", width=style.VECTOR, dash="dotted")
    c.path(list(zip(TS, U)), color="series1", width=style.CURVE)
    c.path(list(zip(TS, V)), color="series2", width=style.VECTOR, dash="dashed")
    c.label((0.5, 0.21), "w", pos="above", color="series3", size="footnotesize")
    c.label((0.62, 0.118), "u", pos="above right", color="series1", size="footnotesize")
    c.label((0.5, 0.09), "v", pos="below", color="series2", size="footnotesize")
