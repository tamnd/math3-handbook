"""D9, Chapter 4, fig:nstb-weights. The weights W^k[Maj_9] at the odd levels as bars, and the limits c_k, the
coefficients of the series of (2/pi) arcsin rho, as dots.

The program computes the weights from the formula of the coefficients of the majority, checks the five fractions
11025/16384, 525/4096, 567/8192, 225/4096 and 1225/16384, checks that they sum to 1, that each bar is above its dot
and that the five dots sum to less than 1.
"""

import math
from fractions import Fraction

from mhb.figlib import figure, style

N = 9


def coef(k):
    """hat Maj_n(S) for |S| = k odd: the formula of Section 1.6, by a direct count of the sign sums."""
    from itertools import product
    tot = 0
    for x in product([1, -1], repeat=N):
        tot += (1 if sum(x) > 0 else -1) * math.prod(x[:k])
    return Fraction(tot, 2 ** N)


W = {k: math.comb(N, k) * coef(k) ** 2 for k in (1, 3, 5, 7, 9)}
assert [W[k] for k in (1, 3, 5, 7, 9)] == [Fraction(11025, 16384), Fraction(525, 4096), Fraction(567, 8192),
                                          Fraction(225, 4096), Fraction(1225, 16384)]
assert sum(W.values()) == 1
C = {k: 2 / math.pi / (k * 2 ** (k - 1)) * math.comb(k - 1, (k - 1) // 2) for k in W}
assert abs(C[1] - 2 / math.pi) < 1e-15 and abs(C[3] - 1 / (3 * math.pi)) < 1e-15
assert all(float(W[k]) > C[k] for k in W) and sum(C.values()) < 1

ALT = ("A bar chart of the weights of the majority of 9 at the levels 1, 3, 5, 7 and 9, on a scale from 0 to 0.7. "
       "The bar at level 1 is about 0.67 and the others are low, from 0.13 down to 0.05, with the last bar 0.075. A "
       "dot on each bar marks the limit: 0.64 at level 1, then 0.11, 0.05, 0.03 and 0.02.")


@figure("d9-nstb-weights", size=(3.6, 2.3), aspect="auto", alt=ALT)
def weights(c):
    c.axes(0, 10, 0, 0.72, xlabel="k", ylabel="", xticks=[1, 3, 5, 7, 9], yticks=[0.2, 0.4, 0.6], over=0.03)
    for k, w in W.items():
        box = [(k - 0.4, 0), (k + 0.4, 0), (k + 0.4, float(w)), (k - 0.4, float(w))]
        c.region(box, color="series1", k=0.45)
        c.polygon(box, color="ink", width=style.CTRL)
        c.point((k, C[k]), color="series2", r=2.4)
    key = [(5.55, 0.6), (6.25, 0.6), (6.25, 0.64), (5.55, 0.64)]
    c.region(key, color="series1", k=0.45)
    c.polygon(key, color="ink", width=style.CTRL)
    c.label((6.4, 0.62), r"W^k[\mathrm{Maj}_9]", pos="right", gap=1.0)
    c.point((5.9, 0.52), color="series2", r=2.4)
    c.label((6.4, 0.52), r"c_k", pos="right", gap=1.0)
