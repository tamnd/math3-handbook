"""P8, Chapter 6, fig:rmn-chaos. The two regimes of a Gaussian quadratic form.

The form is Q = 10 g_1^2 + g_2^2 + ... + g_101^2 for a standard Gaussian vector, so |A|_F^2 = 200 and |A| = 10, and the
mean is 110. The program computes P(Q - 110 >= t) as the integral over g_1 of the exact tail of the chi-squared law with
100 degrees of freedom, and checks it with a sample. It draws the logarithm, the parabola -t^2/800 and a line with the
slope -1/20. It checks that the slope of the curve at t = 300 is within 0.006 of -1/20.
"""

import math

import numpy as np

from mhb.figlib import FULL, figure

BIG, REST = 10.0, 100
FROB2 = BIG**2 + REST
assert math.isclose(FROB2, 200)


def chi_tail(y):
    """P(chi-squared with REST degrees >= y) = exp(-y/2) sum_{k < REST/2} (y/2)^k / k!"""
    z = np.maximum(np.asarray(y, dtype=float), 1e-12) / 2
    logs = [k * np.log(z) - z - math.lgamma(k + 1) for k in range(REST // 2)]
    return np.where(np.asarray(y) <= 0, 1.0, np.sum(np.exp(logs), axis=0))


X = np.linspace(-12, 12, 24001)
PHI = np.exp(-X * X / 2) / math.sqrt(2 * math.pi)


def log_tail(t):
    return math.log(np.trapezoid(PHI * chi_tail(t + BIG + REST - BIG * X * X), X))


rng = np.random.default_rng(1)
q = BIG * rng.standard_normal(200000) ** 2 + 2 * rng.gamma(REST / 2, size=200000) - BIG - REST
for t in (0, 20, 50):
    assert math.isclose(np.mean(q >= t), math.exp(log_tail(t)), abs_tol=4e-3)
slope = (log_tail(301) - log_tail(299)) / 2
assert math.isclose(slope, -1 / (2 * BIG), abs_tol=6e-3)

ALT = ("Three graphs over t from 0 to 200. The solid curve starts at -0.8, bends down and then becomes nearly a "
       "straight line, which ends at -12. The dashed parabola falls faster and leaves the picture near t = 100. "
       "The dotted straight line is a little above the end of the solid curve and nearly parallel to it.")


@figure("p8-rmn-chaos", size=(0.85 * FULL, 1.9), aspect="auto", alt=ALT)
def chaos(c):
    c.axes(0, 200, -13, 0, xlabel="", ylabel="", xticks=[50, 100, 150, 200], yticks=[-5, -10], over=4)
    c.label((204, 0), "t", pos="right")
    ts = np.linspace(0, 200, 101)
    c.curve([(float(t), log_tail(t)) for t in ts], color="accent", width=1.2)
    end = math.sqrt(13 * 4 * FROB2)
    c.curve([(float(t), -t * t / (4 * FROB2)) for t in np.linspace(0, end, 81)], color="ink", width=0.8, dash="dashed")
    c.segment((0, -0.5), (200, -0.5 - 200 / (2 * BIG)), color="ink", width=0.9, dash="dotted")
