"""G24, Chapter 3, fig:rax-opening: three circles and the three lines through their common points.

Three circles in general position, every two of which meet at two points. The program computes the common points of
each pair and the radical centre R, and asserts that R lies on the three lines, that R has the same positive power for
the three circles, and that the three tangents from R have equal lengths.
"""

import os
import sys

import numpy as np

sys.path.insert(0, os.path.dirname(__file__))
from g24kit import circles_meet, dist, pt, tangent_points, orient  # noqa: E402
from g24rax import power, radical_centre  # noqa: E402

from mhb.figlib import figure  # noqa: E402

CIRCLES = [(pt(-1.45, -0.11), 1.99), (pt(-0.83, -2.14), 2.01), (pt(-0.74, 0.76), 1.34)]
TANGENT_CHOICE = (1, 1, 0)
R = radical_centre(*CIRCLES)
PAIRS = [(0, 1), (1, 2), (0, 2)]
CHORDS = []
for i, j in PAIRS:
    X, Y = circles_meet(CIRCLES[i], CIRCLES[j])
    assert abs(orient(X, Y, R)) < 1e-9 * (1 + dist(X, Y) * dist(X, R))
    CHORDS.append((X, Y))
POW = [power(R, c) for c in CIRCLES]
assert np.allclose(POW, POW[0]) and POW[0] > 0
TANGENTS = []
for c, k in zip(CIRCLES, TANGENT_CHOICE):
    T = tangent_points(R, c)[k]
    assert np.isclose(dist(R, T) ** 2, POW[0])
    TANGENTS.append(T)

ALT = ("Three circles that overlap in pairs. For each pair the line through its two common points is drawn. The three "
       "lines pass through one point R outside the circles, and from R a tangent segment goes to each circle; the "
       "three tangent segments carry the same mark of equal length.")


def far_end(X, Y, R, extra=0.5):
    """The end of the drawn line XY: the one of X and Y farther from R, pushed out a little."""
    E = X if dist(X, R) > dist(Y, R) else Y
    return E + extra * (E - R) / dist(E, R)


@figure("g24-rax-opening", size=(3.4, 3.3), alt=ALT)
def opening(c):
    for (O, r) in CIRCLES:
        c.circle(O, r, color="ink", width=0.8)
    for X, Y in CHORDS:
        c.segment(far_end(X, Y, R), R + 0.35 * (R - far_end(X, Y, R)) / dist(R, far_end(X, Y, R)), color="accent",
                  width=0.8)
        c.point(X)
        c.point(Y)
    for T in TANGENTS:
        c.segment(R, T, color="muted", width=0.7)
        c.equal_marks(R, T, 1)
        c.point(T)
    c.point(R, "R", pos=60)
