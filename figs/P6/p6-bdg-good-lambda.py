"""P6, Chapter 4, fig:bdg-good-lambda. The stopping times of the first good-lambda inequality on one path.

M = B on [0, 4] with 4000 steps, from numpy's default generator with the seed 47. (a) |M|, the levels lambda = 1 and
beta lambda = 2 (dashed), the first passage times S at 1 and T at 2, and the interval from S to T ^ R (shaded), where
the martingale N of the proof moves. (b) The bracket <M>_t = t, the level delta^2 lambda^2 = 2.25 for delta = 1.5
(dashed), and the time R = 2.25 at which the bracket reaches it. The program checks S < R < T < 4.
"""

import numpy as np
from mhb.figlib import FULL, figure

from _bdg import paths, thin

T = np.linspace(0, 4, 4001)
A = np.abs(paths(np.random.default_rng(47), 1, 4000, 4.0)[0])
S1 = float(T[np.argmax(A >= 1)])
S2 = float(T[np.argmax(A >= 2)])
R = 2.25

assert (A >= 2).any() and S1 < R < S2 < 4 and A.max() < 2.6
assert round(S1, 3) == 0.781 and round(S2, 3) == 3.036

ALT = ("Two panels. The first one shows the absolute value of a Brownian path on the time interval from 0 to 4, "
       "with dashed horizontal lines at the heights 1 and 2. The path first reaches 1 at the time S, about 0.8, and "
       "first reaches 2 at the time T, about 3.0. The strip from S to the time 2.25 is shaded. The second one shows "
       "the straight line of the bracket t, a dashed horizontal line at the height 2.25, and the time R = 2.25 where "
       "they meet.")


@figure("p6-bdg-good-lambda", size=(FULL, 2.1), panels=2, share=False, aspect="auto", alt=ALT)
def good_lambda(a, b):
    a.axes(0, 4, 0, 2.6, xlabel="t", ylabel="", xticks=[1, 2, 3, 4], yticks=[1, 2], over=0.2)
    a.region([(S1, 0), (R, 0), (R, 2.6), (S1, 2.6)], color="muted", k=0.85)
    a.path([(0, 1), (4, 1)], color="muted", width=0.5, dash="dashed")
    a.path([(0, 2), (4, 2)], color="muted", width=0.5, dash="dashed")
    a.curve(thin(T, A, 300), color="series1", width=0.5)
    a.point((S1, 1), label="S", pos="above left", color="ink", r=1.4)
    a.point((S2, 2), label="T", pos="above left", color="ink", r=1.4)
    b.axes(0, 4, 0, 4, xlabel="t", ylabel="", xticks=[1, 2, 3, 4], yticks=[1, 2, 3, 4], over=0.2)
    b.path([(0, R), (4, R)], color="muted", width=0.5, dash="dashed")
    b.path([(R, 0), (R, R)], color="muted", width=0.3, dash="dotted")
    b.path([(0, 0), (4, 4)], color="series1", width=0.7)
    b.point((R, R), label="R", pos="above left", color="ink", r=1.4)
