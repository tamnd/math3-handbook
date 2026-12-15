"""N3, Chapter 8, fig:cmap-weighted-norm.

The weighted norm with K = 2 on C[0, 2]. Left: u(t) = e^t - 1 - t, with the max norm e^2 - 3 = 4.39 at t = 2, and
the weight e^(-2t). Right: the product e^(-2t) u(t), whose maximum 0.10 is the weighted norm. The maximum is at
the root of e^t = 1 + 2t, near t = 1.26.

The method: the program finds the root of e^t = 1 + 2t by bisection, checks the two norms against a grid, and
checks the values of the caption.
"""

import math

from mhb.figlib import FULL, figure, style


def u(t):
    return math.exp(t) - 1 - t


def w(t):
    return math.exp(-2 * t)


lo, hi = 1.0, 1.5
for _ in range(60):
    mid = (lo + hi) / 2
    if math.exp(mid) - 1 - 2 * mid < 0:
        lo = mid
    else:
        hi = mid
TM = lo
TS = [2 * i / 400 for i in range(401)]
assert abs(max(u(t) for t in TS) - (math.e ** 2 - 3)) < 1e-12 and round(math.e ** 2 - 3, 2) == 4.39
NORM = w(TM) * u(TM)
assert max(w(t) * u(t) for t in TS) <= NORM + 1e-12 and round(NORM, 2) == 0.10 and round(TM, 2) == 1.26
ALT = ("Two panels with t from 0 to 2. On the left, an increasing curve u starts at 0 and climbs to about 4.4 at "
       "t = 2, and a dashed weight curve falls from 1 towards 0. On the right, the product of the two is a low "
       "hump that starts at 0, reaches its top 0.10 near t = 1.26, and falls again.")


@figure("n3-cmap-weighted-norm", size=(FULL * 0.8, 2.0), panels=2, share=False, aspect="auto", alt=ALT)
def weighted(a, b):
    a.axes(0, 2.2, 0, 4.8, xlabel="t", ylabel="", xticks=[1, 2], yticks=[1, 2, 3, 4])
    a.curve([(t, u(t)) for t in TS], color="series1", width=style.CURVE)
    a.curve([(t, w(t)) for t in TS], color="series2", width=0.8, dash="dashed")
    a.label((2, u(2)), "u", pos="left", size="footnotesize", color="series1")
    a.label((0.3, w(0.3)), "e^{-2t}", pos="above right", size="footnotesize", color="series2")
    a.caption = "$u$ and the weight"
    b.axes(0, 2.2, 0, 0.13, xlabel="t", ylabel="", xticks=[2], yticks=[0.05, 0.1])
    b.curve([(t, w(t) * u(t)) for t in TS], color="series3", width=style.CURVE)
    b.point((TM, NORM), r=1.4, color="series3")
    b.helper((TM, NORM), (TM, 0))
    b.label((TM, 0), "1.26", pos="below", size="scriptsize", gap=2.6)
    b.caption = "$e^{-2t} u(t)$"
