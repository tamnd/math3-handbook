"""G24, Chapter 9, fig:bry-areas: the coordinates of a point as three areas, and their signs in seven regions.

(a) A point P inside ABC and the triangles PBC, APC, ABP. The program asserts that their areas add up to K and are
positive. (b) The three side lines cut the plane into seven regions. For one point in each region the program computes
the normalized coordinates from signed areas and asserts the sign pattern that the label shows, and that the seven
patterns are different.
"""

import os
import sys

import numpy as np

sys.path.insert(0, os.path.dirname(__file__))
from g24kit import centroid, orient, pt, reflect  # noqa: E402

from mhb.figlib import figure  # noqa: E402

A, B, C = pt(1.05, 1.7), pt(0.0, 0.0), pt(2.5, 0.0)
P = pt(0.95, 0.6)
G = centroid(A, B, C)


def coords(X):
    k = orient(A, B, C)
    return np.array([orient(X, B, C), orient(A, X, C), orient(A, B, X)]) / k


x, y, z = coords(P)
assert np.isclose(x + y + z, 1.0) and min(x, y, z) > 0
assert len({round(x, 3), round(y, 3), round(z, 3)}) == 3


def sign_text(X):
    return "(" + ",".join("+" if t > 0 else "-" for t in coords(X)) + ")"


SAMPLES = [G]
SAMPLES += [reflect(G, X, Y) for X, Y in ((B, C), (C, A), (A, B))]
SAMPLES += [V + 0.75 * (V - G) for V in (A, B, C)]
for X in SAMPLES:
    assert min(abs(t) for t in coords(X)) > 0.15
patterns = [sign_text(X) for X in SAMPLES]
assert len(set(patterns)) == 7 and "(-,-,-)" not in patterns
assert patterns[0] == "(+,+,+)" and patterns[1] == "(-,+,+)" and patterns[4] == "(+,-,-)"

ALT = ("Two panels. (a) A triangle ABC with a point P inside it, joined to the three vertices. The three small "
       "triangles PBC, APC and ABP are shaded in three colours and carry the labels xK, yK and zK. (b) The three side "
       "lines of the triangle, drawn across the panel, cut the plane into seven regions. Each region carries the "
       "signs of the three coordinates: (+,+,+) inside the triangle, one minus sign in the three regions across a "
       "side, and two minus signs in the three regions at the vertices.")


@figure("g24-bry-areas", size=(4.8, 2.2), panels=2, alt=ALT)
def areas(a, b):
    A1, B1, C1, P1 = (1.6 * V for V in (A, B, C, P))
    a.region([P1, B1, C1], color="series1")
    a.region([A1, P1, C1], color="series2")
    a.region([A1, B1, P1], color="series3")
    a.polygon([A1, B1, C1], color="ink", width=1.1)
    for V in (A1, B1, C1):
        a.segment(P1, V, color="ink", width=0.6)
    a.label(0.3 * P1 + 0.35 * (B1 + C1), "xK", pos="center")
    a.label(0.3 * P1 + 0.35 * (A1 + C1), "yK", pos="center")
    a.label(0.3 * P1 + 0.35 * (A1 + B1), "zK", pos="center")
    a.point(A1, "A", pos=90)
    a.point(B1, "B", pos=200)
    a.point(C1, "C", pos=-20)
    a.point(P1, "P", pos=35)
    a.caption = "three areas"
    b.view(-1.15, 3.65, -0.95, 2.75)
    for X, Y in ((B, C), (C, A), (A, B)):
        b.line(X, Y, color="ink", width=0.8)
    b.polygon([A, B, C], color="ink", width=1.1)
    for X, t in zip(SAMPLES, patterns):
        b.label(X, t, pos="center", size="footnotesize")
    b.point(A, "A", pos=180)
    b.point(B, "B", pos=-60)
    b.point(C, "C", pos=-120)
    b.caption = "the signs"
