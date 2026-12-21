"""G5, Chapter 2, fig:fgrp-basepoint. The change of basepoint along a path h, in an annulus.

The annulus is 0.45 <= |x| <= 2. The loop f at x_0 = (1, 0) is the circle of radius 1, run counterclockwise. The path h
is the segment from x_0 to x_1 = (1.6, 0.9). The loop h-bar . f . h at x_1 is drawn shifted by D = 0.07 to the two
sides of h, so that its two runs along h are apart: it comes in along h shifted to the left, goes round on the circle
whose radius moves from |x_0 + D n| to |x_0 - D n|, and goes out along h shifted to the right, where n is the left
normal of h. The program checks that f, h and the shifted loop stay inside the annulus and that the shifted loop is
closed up to the two short joins at x_1.
"""

import math

import numpy as np

from mhb.figlib import WIDE, figure

R0, R1 = 0.45, 2.0
X0, X1 = np.array([1.0, 0.0]), np.array([1.6, 0.9])
D = 0.07
d = (X1 - X0) / np.linalg.norm(X1 - X0)
n = np.array([-d[1], d[0]])


def loop():
    a, b = X0 + D * n, X0 - D * n
    pts = [X1 + D * n + t * (a - X1 - D * n) for t in np.linspace(0, 1, 11)]
    ra, rb = np.linalg.norm(a), np.linalg.norm(b)
    ta, tb = math.atan2(a[1], a[0]), math.atan2(b[1], b[0]) + 2 * math.pi
    for u in np.linspace(0, 1, 121):
        r, t = ra + u * (rb - ra), ta + u * (tb - ta)
        pts.append(np.array([r * math.cos(t), r * math.sin(t)]))
    pts += [b + t * (X1 - D * n - b) for t in np.linspace(0, 1, 11)]
    return pts


L = loop()
F = [np.array([math.cos(t), math.sin(t)]) for t in np.linspace(0, 2 * math.pi, 145)]
Hs = [X0 + t * (X1 - X0) for t in np.linspace(0, 1, 21)]
for p in L + F + Hs:
    assert R0 + 0.1 < np.linalg.norm(p) < R1 - 0.05
assert np.linalg.norm(L[0] - L[-1]) < 2.1 * D

ALT = ("An annulus with a loop f that goes once round the hole, starting at a point x_0. A short path h goes from x_0 "
       "outward to a point x_1. A second, thinner loop starts at x_1, follows h back to x_0, goes round the hole "
       "beside f, and follows h out again to x_1.")


@figure("g5-fgrp-basepoint", size=(WIDE * 0.75, 2.6), alt=ALT)
def plot(c):
    c.circle((0, 0), R1, color="ink", width=0.6, fill=None)
    c.region([(R1 * math.cos(t), R1 * math.sin(t)) for t in np.linspace(0, 2 * math.pi, 145)], color="accent")
    c.circle((0, 0), R0, color="ink", width=0.6, fill="white")
    c.curve(F, color="accent", width=1.3)
    c.arrow(F[36], F[38], color="accent", width=1.0)
    c.label(F[54], "f", pos="above left")
    c.segment(X0, X1, color="ink", width=1.0)
    c.arrow(X0 + 0.55 * (X1 - X0), X0 + 0.6 * (X1 - X0), width=0.9)
    c.label(X0 + 0.45 * (X1 - X0), "h", pos="below right")
    c.path(L, color="muted", width=0.6, dash="dashed")
    c.label(L[70], r"\bar{h} \cdot f \cdot h", pos="below left", size="footnotesize")
    c.point(X0, "x_0", pos="below", halo=True)
    c.point(X1, "x_1", pos="right", halo=True)
