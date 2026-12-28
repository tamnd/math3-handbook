"""G24, Chapter 3, fig:rax-families: the circles through two points and the circles orthogonal to them.

The solid circles have their centres on the line m (the x-axis) and pass through X = (0, 1) and Y = (0, -1), so their
power at K = (0, 0) is c = -1. The dashed circles have their centres on the line l (the y-axis) and the power 1 at K.
The program asserts that each solid circle passes through X and Y, that every solid circle is orthogonal to every
dashed circle, that no two dashed circles meet, and that each dashed circle has exactly one of X and Y inside it.
"""

import os
import sys

import numpy as np

sys.path.insert(0, os.path.dirname(__file__))
from g24kit import circles_meet, dist, pt  # noqa: E402
from g24rax import power  # noqa: E402

from mhb.figlib import figure  # noqa: E402

X, Y, K = pt(0, 1), pt(0, -1), pt(0, 0)
SOLID = [(pt(q, 0), float(np.sqrt(q * q + 1))) for q in (-1.1, -0.45, 0.45, 1.1)]
DASHED = [(pt(0, t), float(np.sqrt(t * t - 1))) for t in (-1.5, -1.15, 1.15, 1.5)]
for g in SOLID:
    assert np.isclose(power(X, g), 0.0) and np.isclose(power(Y, g), 0.0) and np.isclose(power(K, g), -1.0)
for h in DASHED:
    assert np.isclose(power(K, h), 1.0)
    assert (power(X, h) < 0) != (power(Y, h) < 0)
    for g in SOLID:
        assert np.isclose(dist(g[0], h[0]) ** 2, g[1] ** 2 + h[1] ** 2)
LAB = 0.3 * np.array([np.cos(np.radians(66.0)), np.sin(np.radians(66.0))])
# The label of X keeps a distance of at least 0.1 from the line l and from every circle.
assert LAB[0] > 0.1 and all(abs(dist(X + LAB, O) - r) > 0.1 for O, r in SOLID + DASHED)
for i in range(len(DASHED)):
    for j in range(i + 1, len(DASHED)):
        assert len(circles_meet(DASHED[i], DASHED[j])) == 0

ALT = ("Four solid circles with centres on a horizontal line, all passing through two points X and Y on a vertical "
       "line. Four dashed circles with centres on the vertical line: two small ones around X and Y, and two larger "
       "ones that contain them. Every dashed circle crosses every solid circle at right angles.")


@figure("g24-rax-families", size=(3.2, 3.2), alt=ALT)
def families_fig(cv):
    cv.segment(pt(-2.6, 0), pt(2.6, 0), color="muted", width=0.5)
    cv.segment(pt(0, -2.6), pt(0, 2.6), color="muted", width=0.5)
    for O, r in SOLID:
        cv.circle(O, r, color="ink", width=0.8)
    for O, r in DASHED:
        cv.circle(O, r, color="accent", width=0.8, dash="dashed")
    cv.point(X)
    cv.point(Y)
    # The labels sit in the free angle between the line l and the largest solid circle on the right.
    cv.label(X + LAB, "X", pos="center")
    cv.label(Y + LAB * np.array([1, -1]), "Y", pos="center")
    cv.point(K, "K", pos=-135)
    cv.text(pt(2.45, 0.15), "m", math=True)
    cv.text(pt(0.15, 2.45), "\\ell", math=True)
