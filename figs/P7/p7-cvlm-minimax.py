"""P7, Chapter 12, fig:cvlm-minimax. The scaled risk at h/sqrt(n) of three estimators of a normal mean for n = 100: the
mean, Hodges's estimator and three quarters of the mean. The program checks that the last two are below 1 at h = 0 and above 1 at
some h.
"""

import math

from mhb.figlib import WIDE, figure


def dens(x):
    return math.exp(-x * x / 2) / math.sqrt(2 * math.pi)


def cdf(x):
    return 0.5 * math.erfc(-x / math.sqrt(2))


def hodges(mu, c=100**0.25):
    zero = cdf(c - mu) - cdf(-c - mu)
    return 1 + (mu * mu - 1) * zero + (c - mu) * dens(c - mu) + (c + mu) * dens(c + mu)


def shrunk(h):
    return 9 / 16 + h * h / 16


HS = [-7 + 0.05 * k for k in range(281)]
for r in (hodges, shrunk):
    assert r(0) < 1 < max(r(h) for h in HS)
assert abs(max(hodges(h) for h in HS) - 5.58) < 5e-3 and abs(shrunk(math.sqrt(7)) - 1) < 1e-12

ALT = ("A graph over h from -7 to 7. The solid line is horizontal at the height 1. The thick colored curve is near 0 at h = 0, has two "
       "peaks of the height 5.6 near h = -3 and h = 3, and goes down to 1 on both sides. The dashed curve is a flat parabola with the "
       "least value 0.56 at 0, which crosses the solid line at about -2.6 and 2.6.")


@figure("p7-cvlm-minimax", size=(WIDE, 2.4), aspect="auto", alt=ALT)
def minimax(c):
    c.axes(-7, 7, 0, 6, xlabel="h", ylabel="", xticks=[-6, -4, -2, 2, 4, 6], yticks=[2, 3, 4, 5], over=0.0, zero="0")
    c.label((-7, 1), "1", pos="left")
    c.segment((-7, 1), (7, 1), color="ink", width=0.9)
    c.curve([(h, shrunk(h)) for h in HS], color="ink", width=0.9, dash="dashed")
    c.curve([(h, hodges(h)) for h in HS], width=1.8)
