"""G24, Chapter 8, fig:cxg-dictionary: the three tests of Section 8.1.

Left: AB is parallel to CD, and the program asserts that (a - b)/(c - d) is real (prop:cxg-lines (a)). Middle: the
arrow turns from BA to BC through the argument of q = (c - b)/(a - b); the program asserts that this argument is the
directed angle ABC, and that A, B, C run clockwise when the turn is counterclockwise (prop:cxg-angle (d)). Right: four
points of a circle; the program asserts that the directed angles ACB and ADB agree and that the number k of
thm:cxg-concyclic is real.
"""

import cmath
import math
import os
import sys

import numpy as np

sys.path.insert(0, os.path.dirname(__file__))
from g24kit import dangle, on_circle, orient, pt, same_mod180, turn_arrow  # noqa: E402

from mhb.figlib import figure  # noqa: E402


def z(P):
    return complex(P[0], P[1])


# left: AB parallel to CD
A1, B1 = pt(0.0, 0.0), pt(1.6, 0.5)
C1 = pt(0.3, 1.1)
D1 = C1 + 0.7 * (B1 - A1)
q1 = (z(A1) - z(B1)) / (z(C1) - z(D1))
assert abs(q1.imag) < 1e-12 and q1.real > 0

# middle: the turn from BA to BC
B2 = pt(0.0, 0.0)
A2 = pt(1.7, 0.0)
C2 = 1.4 * pt(math.cos(math.radians(62)), math.sin(math.radians(62)))
q2 = (z(C2) - z(B2)) / (z(A2) - z(B2))
theta = math.degrees(cmath.phase(q2))
assert 0 < theta < 180 and same_mod180(theta, dangle(A2, B2, C2))
assert orient(A2, B2, C2) < 0  # the path A, B, C runs clockwise

# right: four points of a circle
G = (pt(0.0, 0.0), 1.0)
A3, B3, C3, D3 = on_circle(G, 200), on_circle(G, 340), on_circle(G, 70), on_circle(G, 125)
a, b, c, d = (z(P) for P in (A3, B3, C3, D3))
k = (c - a) * (d - b) / ((c - b) * (d - a))
assert abs(k.imag) < 1e-12
assert same_mod180(dangle(A3, C3, B3), dangle(A3, D3, B3))

ALT = ("Three panels. Left: two parallel segments AB and CD, one above the other. Middle: two segments from a point "
       "B, one to A on the right and one to C up and to the right; an arrow at B turns counterclockwise from BA to "
       "BC through the angle theta. Right: a circle with A and B on its lower part and C and D on its upper part; "
       "the segments from C and from D to A and B are drawn, and an arrow at C and an arrow at D turn from the "
       "line to A to the line to B through equal angles.")


@figure("g24-cxg-dictionary", size=(5.3, 1.9), panels=3, share=False, ratios=(1.0, 1.0, 1.1), alt=ALT)
def dictionary(l, m, r):
    l.segment(A1, B1, color="ink", width=1.1)
    l.segment(C1, D1, color="accent", width=1.1)
    l.point(A1, "A", pos=200)
    l.point(B1, "B", pos=-20)
    l.point(C1, "C", pos=160)
    l.point(D1, "D", pos=20)
    l.caption = "parallel lines"
    m.segment(B2, A2, color="ink", width=1.1)
    m.segment(B2, C2, color="ink", width=1.1)
    turn_arrow(m, B2, A2, C2, 0.55, label=r"\theta", pos=30)
    m.point(A2, "A", pos=-90)
    m.point(B2, "B", pos=200)
    m.point(C2, "C", pos=60)
    m.caption = "the angle at $B$"
    r.circle(*G, color="ink", width=0.7)
    for V in (C3, D3):
        r.segment(V, A3, color="muted", width=0.6)
        r.segment(V, B3, color="muted", width=0.6)
        turn_arrow(r, V, A3, B3, 0.3)
    r.point(A3, "A", pos=200)
    r.point(B3, "B", pos=-20)
    r.point(C3, "C", pos=70)
    r.point(D3, "D", pos=125)
    r.caption = "four points of a circle"
