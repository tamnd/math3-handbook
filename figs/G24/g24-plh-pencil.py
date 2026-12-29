"""G24, Chapter 11, fig:plh-pencil: four lines through P cut by two lines m and m'.

P = (0, 3). The lines a, b, c, d pass through P and the points (-2, 0), (-0.6, 0), (0.7, 0), (2.4, 0) of the line m,
which is the x-axis. The line m' passes through (-2.2, 1.9) and (2.6, 0.9). The program computes A', B', C', D' on
m' and asserts that (A, B; C, D) = (A', B'; C', D') and that both equal the cross ratio of sines of the four lines.
"""

import os
import sys

import numpy as np

sys.path.insert(0, os.path.dirname(__file__))
from g24kit import incl, line_meet, pt  # noqa: E402

from mhb.figlib import figure  # noqa: E402

P = pt(0.0, 3.0)
FEET = [pt(-2.0, 0.0), pt(-0.6, 0.0), pt(0.7, 0.0), pt(2.4, 0.0)]
M1, M2 = pt(-2.2, 1.9), pt(2.6, 0.9)
IMG = [line_meet(P, F, M1, M2) for F in FEET]


def cross(pts, u):
    a, b, c, d = (float((X - pts[0]) @ u) for X in pts)
    return (c - a) * (d - b) / ((c - b) * (d - a))


def cross_lines():
    al, be, ga, de = (np.radians(incl(P, F)) for F in FEET)
    return np.sin(ga - al) * np.sin(de - be) / (np.sin(ga - be) * np.sin(de - al))


k = cross(FEET, pt(1.0, 0.0))
assert np.isclose(k, cross(IMG, M2 - M1))
assert np.isclose(k, cross_lines())
for F, G in zip(FEET, IMG):
    assert 0.0 < (G - P)[1] / (F - P)[1] < 1.0

ALT = ("A point P at the top. Four lines a, b, c, d run down from P. A horizontal line m below cuts them at A, B, C, "
       "D, and a slanted line m' between P and m cuts them at A', B', C', D'.")


@figure("g24-plh-pencil", size=(3.4, 2.4), alt=ALT)
def pencil(cv):
    for F, name in zip(FEET, "abcd"):
        E = P + 1.18 * (F - P)
        cv.segment(P, E, color="ink", width=0.8)
        cv.label(E, name, pos=-90)
    cv.segment(pt(-2.6, 0.0), pt(3.0, 0.0), color="accent", width=0.9)
    cv.label(pt(3.0, 0.0), "m", pos=0)
    E1, E2 = M1 + 0.15 * (M1 - M2), M2 + 0.1 * (M2 - M1)
    cv.segment(E1, E2, color="accent", width=0.9)
    cv.label(E2, "m'", pos=0)
    cv.point(P, "P", pos=90)
    for F, name in zip(FEET, "ABCD"):
        cv.point(F, name, pos=-135 if name in "CD" else -45)
    for G, name in zip(IMG, "ABCD"):
        cv.point(G, name + "'", pos=135 if name == "A" else 45)
