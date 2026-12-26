"""P6, Chapter 2, fig:itoi-elementary. A step integrand and the path of its integral.

H = 1 on (0, 1/2] and sgn(B_{1/2}) on (1/2, 1], on a path of 1000 steps from numpy's default generator with the seed
16, where B_{1/2} < 0. (a) The steps of H. (b) B and H . B, which is B up to 1/2 and 2 B_{1/2} - B_t after it. The
program checks the formula of the integral at t = 1 against the sum of eq:itoi-elementary-integral.
"""

import numpy as np
from mhb.figlib import FULL, figure

from _itoi import thin, walk

B = walk(np.random.default_rng(16), 1000, 1 / 1000)
T = np.linspace(0, 1, 1001)
HALF = float(B[500])
SIGN = 1.0 if HALF > 0 else -1.0
I = np.where(T <= 0.5, B, HALF + SIGN * (B - HALF))

assert HALF < 0 and SIGN == -1.0
assert abs(I[-1] - (1 * (B[500] - B[0]) + SIGN * (B[1000] - B[500]))) < 1e-12
assert abs(I[-1] - (2 * HALF - B[-1])) < 1e-12
assert -1.5 < min(B.min(), I.min()) and max(B.max(), I.max()) < 1.5

ALT = ("Two panels. The first one shows a step function: the value 1 on the first half of the interval from 0 to 1, "
       "and the value -1 on the second half, with hollow dots at the left ends of the steps and filled dots at the "
       "right ends. The second one shows a Brownian path that falls below 0 before the time 1/2, and the integral. "
       "The two curves run together up to the time 1/2 and then move as mirror images about the dashed horizontal "
       "line through the value at 1/2.")


@figure("p6-itoi-elementary", size=(FULL, 2.0), panels=2, share=False, aspect="auto", alt=ALT)
def elementary(a, b):
    a.axes(0, 1, -1.4, 1.4, xlabel="t", ylabel="H_t", xticks=[0.5, 1], yticks=[-1, 1], over=0.08, zero="0")
    a.path([(0, 1), (0.5, 1)], color="series1", width=1.2)
    a.path([(0.5, SIGN), (1, SIGN)], color="series1", width=1.2)
    a.point((0, 1), color="series1", hollow=True)
    a.point((0.5, SIGN), color="series1", hollow=True)
    a.point((0.5, 1), color="series1")
    a.point((1, SIGN), color="series1")
    b.axes(0, 1, -1.5, 1.5, xlabel="t", ylabel="", xticks=[0.5, 1], yticks=[-1, 0, 1], over=0.08, origin=(0, -1.5),
           zero="")
    b.path([(0, 0), (1, 0)], color="muted", width=0.3)
    b.path([(0.5, HALF), (1, HALF)], color="muted", width=0.4, dash="dashed")
    b.curve(thin(T, B, 300), color="series1", width=0.6)
    b.curve(thin(T[500:], I[500:], 150), color="series2", width=0.6)
    b.label((1, float(B[-1])), "B_t", pos="below right", color="series1", size="footnotesize")
    b.label((1, float(I[-1])), r"(H \cdot B)_t", pos="above right", color="series2", size="footnotesize")
