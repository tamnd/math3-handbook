"""P7, Chapter 12, fig:cvlm-hodges. The scaled risk n E (T_n - theta)^2 of Hodges's estimator for a normal mean.

The program uses the exact formula of prop:cvlm-hodges for n = 25, 100 and 400, checks the formula against a direct
integral, and checks the values of the text at theta = 0 and the largest values.
"""

import math

import numpy as np

from mhb.figlib import WIDE, figure


def dens(x):
    return math.exp(-x * x / 2) / math.sqrt(2 * math.pi)


def cdf(x):
    return 0.5 * math.erfc(-x / math.sqrt(2))


def risk(mu, c):
    """The mean of (Z - mu)^2, where Y has the law N(mu, 1), Z = Y if |Y| >= c, and Z = 0 if not."""
    zero = cdf(c - mu) - cdf(-c - mu)
    return 1 + (mu * mu - 1) * zero + (c - mu) * dens(c - mu) + (c + mu) * dens(c + mu)


def direct(mu, c):
    y = np.linspace(mu - 9, mu + 9, 180001)
    err = np.where(np.abs(y) >= c, y, 0.0) - mu
    return float(np.sum(err**2 * np.exp(-((y - mu) ** 2) / 2))) * (y[1] - y[0]) / math.sqrt(2 * math.pi)


assert all(abs(risk(m, 10**0.5) - direct(m, 10**0.5)) < 1e-3 for m in (0, 1.5, 3, 5))
THETAS = [k / 400 for k in range(-400, 401)]
CURVES = {n: [(t, risk(math.sqrt(n) * t, n**0.25)) for t in THETAS] for n in (25, 100, 400)}
assert abs(risk(0, 100**0.25) - 0.0186) < 5e-5 and abs(risk(0, 400**0.25) - 0.0002) < 5e-5
TOP = {n: max(CURVES[n], key=lambda p: p[1]) for n in CURVES}
assert abs(TOP[100][1] - 5.58) < 5e-3 and abs(TOP[400][1] - 11.4) < 5e-2 and 2.9 < TOP[25][1] < 3.2

ALT = ("A graph over theta from -1 to 1. A gray horizontal line is at the height 1. Each of the three curves is near 0 at theta = 0, "
       "has a peak on each side, and goes down to the gray line far from 0. For n = 25 the peaks are about 3 high and wide, for "
       "n = 100 they are 5.6 high at 0.3, and for n = 400 they are 11.4 high and narrow at 0.2.")


@figure("p7-cvlm-hodges", size=(WIDE, 2.6), aspect="auto", alt=ALT)
def hodges(c):
    c.axes(-1, 1, 0, 12, xlabel="\\theta", ylabel="", xticks=[-1, -0.5, 0.5, 1], yticks=[5, 10], over=0.0, zero="0")
    c.label((-1, 1), "1", pos="left")
    c.segment((-1, 1), (1, 1), color="muted", width=1.0)
    c.curve(CURVES[25], color="ink", width=0.9, dash="dotted")
    c.curve(CURVES[100], color="ink", width=0.9, dash="dashed")
    c.curve(CURVES[400])
