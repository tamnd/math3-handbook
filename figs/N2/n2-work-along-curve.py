"""N2, Chapter 12, fig:li-work-along-curve.

The field F(x, y) = (y + 0.4, 0.6) and the curve gamma(t) = (t, sin t), 0 <= t <= 2 pi. The field is drawn as grey
arrows. Along the curve, the parts where F . gamma' > 0 are in the accent colour and the parts where F . gamma' < 0
are dashed. At five times the velocity gamma'(t) (ink) and the field F(gamma(t)) (accent) are drawn from the point.

The method: F . gamma'(t) = sin t + 0.4 + 0.6 cos t. The program finds its sign changes by bisection, checks them
against the formula, and checks that the integral over [0, 2 pi] is 0.8 pi by Simpson's rule.
"""

import math

import numpy as np

from mhb.figlib import FULL, figure


def F(x, y):
    return np.array([y + 0.4, 0.6])


def g(t):
    return np.array([t, math.sin(t)])


def dg(t):
    return np.array([1.0, math.cos(t)])


def power(t):
    return float(F(*g(t)) @ dg(t))


assert all(abs(power(t) - (math.sin(t) + 0.4 + 0.6 * math.cos(t))) < 1e-12 for t in np.linspace(0, 6, 13))


def root(a, b):
    for _ in range(60):
        m = (a + b) / 2
        if (power(a) > 0) == (power(m) > 0):
            a = m
        else:
            b = m
    return (a + b) / 2


TS = np.linspace(0, 2 * math.pi, 2001)
ROOTS = [root(TS[i], TS[i + 1]) for i in range(len(TS) - 1) if (power(TS[i]) > 0) != (power(TS[i + 1]) > 0)]
assert len(ROOTS) == 2
N = 2000
H = 2 * math.pi / N
SIMP = H / 3 * sum((1 if k in (0, N) else 4 if k % 2 else 2) * power(k * H) for k in range(N + 1))
assert abs(SIMP - 0.8 * math.pi) < 1e-9
ALT = ("A sine curve from x = 0 to x = 2 pi over a grid of grey arrows. They point right and up in the upper rows "
       "and left and up in the two lowest rows. The curve is solid where it moves with the field and dashed on the "
       "part after its highest point where it moves against it. At five points the velocity of the curve and the "
       "field are drawn as two arrows.")


@figure("n2-work-along-curve", size=(FULL, 2.0), alt=ALT)
def work(c):
    c.view(-0.4, 6.9, -1.6, 1.75)
    for x in np.arange(0.0, 6.6, 0.75):
        for y in np.arange(-1.5, 1.6, 0.75):
            v = F(x, y)
            c.arrow((x, y), (x + 0.3 * v[0], y + 0.3 * v[1]), color="light", width=0.5)
    cuts = [0.0] + ROOTS + [2 * math.pi]
    for a, b in zip(cuts[:-1], cuts[1:]):
        ts = np.linspace(a, b, 120)
        pos = power((a + b) / 2) > 0
        c.curve([tuple(g(t)) for t in ts], color="accent" if pos else "ink", dash="solid" if pos else "dashed")
    for t in (0.6, 1.9, 3.2, 4.5, 5.6):
        p = g(t)
        c.arrow(tuple(p), tuple(p + 0.55 * dg(t)), color="ink", width=0.8)
        c.arrow(tuple(p), tuple(p + 0.55 * F(*p)), color="accent", width=0.8)
        c.point(tuple(p), r=1.4)
    c.label(tuple(g(1.2)), r"\boldsymbol{\gamma}", pos="above left")
    p = g(5.6)
    c.label(tuple(p + 0.55 * F(*p)), r"\mathbf{F}", pos="above", color="accent")
    c.label(tuple(p + 0.55 * dg(5.6)), r"\boldsymbol{\gamma}'", pos="right")
