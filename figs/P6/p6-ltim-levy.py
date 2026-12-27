"""P6, Chapter 9, fig:ltim-levy. The two pairs of Levy's theorem on one path.

The path of ex:ltim-one-path (seed 2110, 2^16 steps on [0, 1], examples/P6/localtime). (a) |B| (solid) and the sums
L^0 of TanakaLocalTime (dashed). (b) For the Brownian motion beta = -W, W the left sums of sgn(B) dB, the running
maximum S' of beta (dashed) and S' - beta (solid). By the proof of Levy's theorem the pairs agree; on the grid they
differ by at most 0.0085, and S'_1 = 0.7542 against L^0_1 = 0.7582.
"""

import numpy as np
from mhb.figlib import FULL, figure

from _ltim import STEPS, path, sgn_integral, tanaka, thin

X = path(2110)
T = np.linspace(0, 1, STEPS + 1)
LT = tanaka(X)
BETA = -sgn_integral(X)
S = np.maximum.accumulate(BETA)

assert np.abs(LT - S).max() < 0.0086 and np.abs(np.abs(X) - (S - BETA)).max() < 0.0086
assert abs(S[-1] - 0.7542) < 1e-4 and abs(LT[-1] - 0.7582) < 1e-4 and np.abs(X).max() < 1.14

ALT = ("Two panels with nearly the same picture. In each, a solid ragged curve stays at or above 0 and rises to "
       "about 1.13 in the middle, and a dashed curve rises in steps from 0 to about 0.75, only while the solid "
       "curve is at 0. The dashed curve is labelled L^0 in the first panel and S' in the second.")


@figure("p6-ltim-levy", size=(FULL, 2.1), panels=2, share=False, aspect="auto", alt=ALT)
def levy(a, b):
    for c in (a, b):
        c.axes(0, 1, 0, 1.2, xlabel="t", ylabel="", xticks=[0.5, 1], yticks=[0.5, 1], over=0.06, zero="0")
    a.curve(thin(T, np.abs(X), 300), color="series1", width=0.6)
    a.curve(thin(T, LT, 300), color="series2", width=0.8, dash="dashed")
    a.label((1, float(LT[-1])), "L^0", pos="right")
    b.curve(thin(T, S - BETA, 300), color="series1", width=0.6)
    b.curve(thin(T, S, 300), color="series2", width=0.8, dash="dashed")
    b.label((1, float(S[-1])), "S'", pos="right")
