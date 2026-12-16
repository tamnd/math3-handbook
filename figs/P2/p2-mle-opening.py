"""P2, Chapter 4, fig:mle-opening (index.md). The likelihood of p for 7 successes in 20 trials.

L(p) = C(20, 7) p^7 (1 - p)^13 is drawn over [0, 1]. The program finds the maximum on a grid of step 0.0001 and asserts
that it is at 7/20 = 0.35 with the value 0.1844, and that L is 0 at both ends.
"""

import math

from mhb.figlib import FULL, figure, style

N, X = 20, 7


def lik(p):
    return math.comb(N, X) * p ** X * (1 - p) ** (N - X)


BEST = max((i / 10000 for i in range(10001)), key=lik)
assert abs(BEST - 0.35) < 1e-9
LMAX = lik(BEST)
assert abs(LMAX - 0.18440) < 1e-5
assert lik(0) == 0 and lik(1) == 0
assert lik(0.25) < LMAX and lik(0.5) < LMAX

ALT = ("A single hump over p from 0 to 1. It rises from 0, peaks at p equal to 0.35 with the height about 0.18, and "
       "falls to almost 0 by p equal to 0.7. A dashed vertical line marks the peak.")


@figure("p2-mle-opening", size=(FULL, 1.9), aspect="auto", alt=ALT)
def opening(a):
    a.axes(0, 1, 0, 0.21, xlabel="p", ylabel="L(p)", xticks=[0, 0.25, 0.35, 0.5, 0.75, 1],
           xticklabels=["0", "0.25", "", "0.5", "0.75", "1"], yticks=[0.05, 0.1, 0.15], over=0.03, zero="")
    a.function(lik, 0, 1, color="accent", width=style.CURVE)
    a.segment((BEST, 0), (BEST, LMAX), color="ink", width=style.CTRL, dash="dashed")
    a.point((BEST, LMAX), color="accent")
    a.label((BEST, LMAX), r"\hat p = 0.35", pos="above right", size="scriptsize")
