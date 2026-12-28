"""P6, Chapter 10, fig:hjb-put. The perpetual American put.

r = 0.05, sigma = 0.2, K = 100, gamma = 2r/sigma^2 = 2.5, b = gamma K/(1 + gamma) = 71.43. The value
V(x) = K - x for x <= b and (K - b)(x/b)^{-gamma} for x > b (eq:hjb-put-value), against the payoff (K - x)^+, on
[0, 200]. The program checks b, V(100) = 12.32, the slope -1 of V at b from the right, and V >= payoff.
"""

import numpy as np
from mhb.figlib import FULL, figure

from _hjb import curve

R, SIGMA, K = 0.05, 0.2, 100.0
G = 2 * R / SIGMA ** 2
LEVEL = G * K / (1 + G)


def value(x):
    return K - x if x <= LEVEL else (K - LEVEL) * (x / LEVEL) ** (-G)


assert abs(G - 2.5) < 1e-12 and abs(LEVEL - 71.4286) < 1e-4 and abs(value(100) - 12.3200) < 1e-4
assert abs((value(LEVEL + 1e-6) - value(LEVEL)) / 1e-6 + 1) < 1e-4
assert abs(value(200) - 2.1779) < 1e-4
assert all(value(x) >= max(K - x, 0) - 1e-12 for x in np.linspace(0.5, 200, 400))

ALT = ("Two curves over the price from 0 to 200. A thin line falls from 100 at the price 0 to 0 at the price 100 "
       "and then runs along 0. A thick curve lies on the thin line up to the price 71.43, marked by a dashed "
       "vertical line, then leaves it smoothly with the same slope and decreases slowly, staying above 0; it is "
       "about 12.3 at the price 100 and about 2.2 at 200.")


@figure("p6-hjb-put", size=(FULL * 0.75, 2.1), aspect="auto", alt=ALT)
def put(c):
    c.axes(0, 200, 0, 105, xlabel="x", ylabel="", xticks=[71.43, 100, 200], xticklabels=["71.43", "100", "200"],
           yticks=[50, 100], over=6, zero="0")
    c.path([(LEVEL, 0), (LEVEL, 105)], color="muted", width=0.5, dash="dashed")
    c.path([(0, K), (K, 0), (200, 0)], color="ink", width=0.4)
    c.curve(curve(value, 0, 200, 400), color="series1", width=1.2)
