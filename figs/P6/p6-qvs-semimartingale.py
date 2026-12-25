"""P6, Chapter 1, fig:qvs-semimartingale. A path of X_t = B_t^2 on [0, 2], with its parts M_t = B_t^2 - t and A_t = t.

The path has 2000 steps and the generator has seed 6. The program checks that X = M + A at every grid time, and that
M takes both signs.
"""

import numpy as np
from _qvs import thin, walk

from mhb.figlib import FULL, figure

N, END = 2000, 2.0
H = END / N
B = walk(np.random.default_rng(6), N, H)
T = H * np.arange(N + 1)
X, M, A = B ** 2, B ** 2 - T, T
assert np.max(np.abs(X - (M + A))) < 1e-12
assert M.min() < -0.2 and M.max() > 0.2
Y0, Y1 = float(M.min()) - 0.15, max(float(X.max()), END) + 0.15

ALT = ("Three curves over the time from 0 to 2. A solid ragged curve X stays at or above 0. A dashed ragged curve M "
       "lies below it by the time t and goes below 0. A dotted straight line A rises from 0 to 2. At each time the "
       "solid curve is the sum of the other two.")


@figure("p6-qvs-semimartingale", size=(FULL, 2.2), aspect="auto", alt=ALT)
def semimartingale(c):
    c.axes(0, 2.1, Y0, Y1, xlabel="t", ylabel="", xticks=[1, 2], yticks=[-1, 1, 2], over=0.08, zero="", halo=True)
    c.curve(thin(T, X, cols=300), color="series1", width=0.8)
    c.curve(thin(T, M, cols=300), color="series2", width=0.8, dash="dashed")
    c.path([(0, 0), (END, END)], color="series3", width=0.8, dash="dotted")
    for name, y in (("X_t", X[-1]), ("M_t", M[-1]), ("A_t", A[-1])):
        c.label((END, float(y)), name, pos="right")
