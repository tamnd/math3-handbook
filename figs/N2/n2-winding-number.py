"""N2, Chapter 12, fig:li-winding-number.

The limacon gamma(t) = (r cos t, r sin t) with r = 1/2 + cos t, 0 <= t <= 2 pi. It goes twice around the points of
its small inner loop, once around the points between the two loops, and not around the points outside. The
points p_1 = (0.25, 0), p_2 = (1, 0) and p_3 = (-0.6, 0) have the winding numbers 2, 1 and 0.

The method: the program computes the winding numbers as (1/2 pi) times the line integral of the angle field around
each point, by Simpson's rule on 4000 intervals, and checks that they are 2, 1 and 0.
"""

import math

import numpy as np

from mhb.figlib import figure


def gam(t):
    r = 0.5 + math.cos(t)
    return np.array([r * math.cos(t), r * math.sin(t)])


def dgam(t):
    r, dr = 0.5 + math.cos(t), -math.sin(t)
    return np.array([dr * math.cos(t) - r * math.sin(t), dr * math.sin(t) + r * math.cos(t)])


def winding(p, n=4000):
    def h(t):
        x, y = gam(t) - p
        v = dgam(t)
        return (x * v[1] - y * v[0]) / (x * x + y * y)
    s = h(0) + h(2 * math.pi) + sum((4 if k % 2 else 2) * h(2 * math.pi * k / n) for k in range(1, n))
    return s * 2 * math.pi / (3 * n) / (2 * math.pi)


PTS = [(np.array([0.25, 0.0]), 2), (np.array([1.0, 0.0]), 1), (np.array([-0.6, 0.0]), 0)]
for p, w in PTS:
    assert abs(winding(p) - w) < 1e-6, (p, winding(p))
ALT = ("A limacon: a large loop through the origin that bulges to the right, with a small loop inside it between the "
       "origin and the point (0.5, 0). Arrow heads show the direction. Three dots on the x-axis: one in the small "
       "loop, labelled 2, one between the loops, labelled 1, and one outside on the left, labelled 0.")


@figure("n2-winding-number", size=(4.4, 3.1), alt=ALT)
def wind(c):
    c.view(-0.95, 1.75, -1.05, 1.05)
    c.segment((-0.9, 0), (1.7, 0), color="light", width=0.4)
    c.segment((0, -1.0), (0, 1.0), color="light", width=0.4)
    t = np.linspace(0, 2 * math.pi, 721)
    c.curve([tuple(gam(s)) for s in t])
    for s in (0.8, 2.6 * math.pi / 3 + 0.3, 2 * math.pi - 0.9):
        c.arrow(tuple(gam(s)), tuple(gam(s + 0.04)), color="accent", width=1.2)
    for i, (p, w) in enumerate(PTS):
        c.point(tuple(p), rf"\mathbf{{p}}_{i + 1}", pos="below", r=1.5)
        c.label(tuple(p + np.array([0, 0.02])), rf"{w}", pos="above", size="small")
