"""P2, Chapter 5, fig:cint-prediction (07-cint-prediction.md). Half widths of confidence and prediction intervals.

In units of sigma, with S_n replaced by sigma, the half widths are t_{n-1,0.025}/sqrt(n) and
t_{n-1,0.025} sqrt(1 + 1/n), for n = 3, ..., 60. The t points come from a numerical t distribution function and
bisection; the program asserts t_{9,0.025} = 2.262 and t_{29,0.025} = 2.045, that the first half width falls below
0.3 by n = 50, and that the second stays above 1.96.
"""

import math

from mhb.figlib import FULL, figure, style

Z = 1.959963984540054


def tcdf(t, k, steps=2000):
    c = math.exp(math.lgamma((k + 1) / 2) - math.lgamma(k / 2)) / math.sqrt(k * math.pi)
    h = t / steps
    return 0.5 + sum(c * (1 + ((i + 0.5) * h) ** 2 / k) ** (-(k + 1) / 2) for i in range(steps)) * h


def upper(alpha, k):
    lo, hi = 0.0, 10.0
    for _ in range(40):
        mid = (lo + hi) / 2
        if 1 - tcdf(mid, k) > alpha:
            lo = mid
        else:
            hi = mid
    return (lo + hi) / 2


NS = list(range(3, 61))
TQ = {n: upper(0.025, n - 1) for n in NS}
assert abs(TQ[10] - 2.262) < 1e-3 and abs(TQ[30] - 2.045) < 1e-3
CI = [(n, TQ[n] / math.sqrt(n)) for n in NS]
PI = [(n, TQ[n] * math.sqrt(1 + 1 / n)) for n in NS]
assert dict(CI)[50] < 0.3 and min(h for _, h in PI) > Z

ALT = ("Two curves of half width against the sample size n from 3 to 60. The confidence interval curve starts near "
       "2.5 and falls toward 0. The prediction interval curve starts near 5 and falls to about 2, staying above a "
       "dashed line at 1.96.")


@figure("p2-cint-prediction", size=(FULL, 2.1), aspect="auto", alt=ALT)
def prediction(a):
    a.axes(0, 60, 0, 5, xlabel="n", ylabel="", xticks=[0, 10, 20, 30, 40, 50, 60], yticks=[1, Z, 3, 4, 5],
           yticklabels=["1", "1.96", "3", "4", "5"], zero="0", over=2)
    a.segment((0, Z), (60, Z), color="muted", width=style.CTRL, dash="dashed")
    a.path(CI, color="accent", width=style.CURVE)
    a.path(PI, color="ink", width=style.CURVE)
    a.label((15, dict(CI)[15]), "confidence", pos="above right", size="footnotesize", color="accent", math=False)
    a.label((15, dict(PI)[15]), "prediction", pos="above right", size="footnotesize", color="ink", math=False)
