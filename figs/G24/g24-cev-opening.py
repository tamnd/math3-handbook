"""G24, Chapter 4, fig:cev-opening: four triples of concurrent cevians in one scalene acute triangle.

(a) the medians and the centroid G, with equal marks on the halves of each side; (b) the bisectors and the incentre I,
with equal arcs; (c) the altitudes and the orthocentre H, with right marks; (d) the incircle, its touch points X, Y, Z
and the lines AX, BY, CZ. The program computes every foot as a meeting point and asserts that the three lines of
each panel pass through one point, and that the triangle is acute and has three different sides.
"""

import os
import sys

import numpy as np

sys.path.insert(0, os.path.dirname(__file__))
from g24kit import (angle, centroid, dist, equal_angles, equal_lengths, feet_of_altitudes, incircle,  # noqa: E402
                    line_meet, midpoint, orient, orthocentre, point_out, right_mark, touch_points,
                    triangle_from_sides)

from mhb.figlib import figure  # noqa: E402

A, B, C = triangle_from_sides(6.0, 5.4, 4.0)
assert max(angle(B, A, C), angle(A, B, C), angle(A, C, B)) < 85
G = centroid(A, B, C)
H = orthocentre(A, B, C)
I, r = incircle(A, B, C)
X, Y, Z = touch_points(I, A, B, C)
MIDS = (midpoint(B, C), midpoint(C, A), midpoint(A, B))
BIS = (line_meet(A, I, B, C), line_meet(B, I, C, A), line_meet(C, I, A, B))
ALTS = feet_of_altitudes(A, B, C)
GE = line_meet(A, X, B, Y)


def through(P, U, V):
    return abs(orient(P, U, V)) < 1e-9


for feet, O in ((MIDS, G), (BIS, I), (ALTS, H), ((X, Y, Z), GE)):
    for V, F in zip((A, B, C), feet):
        assert through(O, V, F)
for T in (X, Y, Z):
    assert np.isclose(dist(I, T), r)
assert dist(X, MIDS[0]) > 0.3 and dist(BIS[0], MIDS[0]) > 0.3  # the panels differ: no two sides equal

ALT = ("Four panels, two by two, each with the same scalene acute triangle ABC, B and C on a horizontal base. (a) The "
       "three medians meet at G; equal strokes mark the two halves of each side. (b) The three bisectors of the "
       "angles meet at I; equal arcs mark the two halves of each angle. (c) The three altitudes meet at H; square "
       "marks show the right angles at their feet. (d) The incircle touches BC at X, CA at Y and AB at Z, and the "
       "lines AX, BY and CZ meet at one point inside the triangle.")


def base(c):
    c.polygon([A, B, C], color="ink", width=1.1)
    for V, n in ((A, "A"), (B, "B"), (C, "C")):
        point_out(c, V, n, G)


def cevians(c, feet, O, name, pos=-60):
    for V, F in zip((A, B, C), feet):
        c.segment(V, F, color="accent", width=0.8)
    c.point(O, name, pos=pos if name else "auto")


@figure("g24-cev-opening", size=(4.6, 3.6), panels=4, cols=2, alt=ALT)
def opening(a, b, c, d):
    base(a)
    cevians(a, MIDS, G, "G")
    for k, (P, Q) in enumerate(((B, C), (C, A), (A, B))):
        M = MIDS[k]
        equal_lengths(a, [(P, M), (M, Q)], n=k + 1)
    a.caption = "medians"
    base(b)
    cevians(b, BIS, I, "I")
    for n, (V, P, Q) in enumerate(((A, B, C), (B, C, A), (C, A, B)), start=1):
        equal_angles(b, [(V, P, I), (V, I, Q)], n=n, r=7.0)
    b.caption = "bisectors"
    base(c)
    cevians(c, ALTS, H, "H", 10)
    for V, F, P in ((A, ALTS[0], C), (B, ALTS[1], A), (C, ALTS[2], B)):
        right_mark(c, F, V, P)
    c.caption = "altitudes"
    d.circle(I, r, color="muted", width=0.8)
    base(d)
    cevians(d, (X, Y, Z), GE, None)
    d.point(X, "X", pos=-90)
    d.point(Y, "Y", pos=30)
    d.point(Z, "Z", pos=150)
    d.caption = "touch points"
