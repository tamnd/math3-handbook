"""S7, Chapter 3, fig:shp-by-sides. The three kinds of triangle by sides in Section 2: (a) an equilateral triangle,
three equal sides with one tick each; (b) an isosceles triangle, two equal sides (one tick each) and a base; (c) a
scalene triangle, three different sides with one, two and three ticks.

Method: the corners are chosen; asserts check the lengths (equal where the ticks say so, different otherwise).
"""

import math
import os
import sys

sys.path.insert(0, os.path.dirname(__file__))
from s7_shp import LIGHT, LINE, frame, kid, side, ticks  # noqa: E402

from mhb.figlib import FULL, figure  # noqa: E402

EQU = [(0.1, 0.1), (2.0, 0.1), (1.05, 0.1 + 1.9 * math.sqrt(3) / 2)]
ISO = [(0.3, 0.1), (1.8, 0.1), (1.05, 1.75)]
SCA = [(0.0, 0.1), (2.2, 0.1), (0.6, 1.3)]
L = [[math.dist(*side(t, i)) for i in range(3)] for t in (EQU, ISO, SCA)]
assert max(L[0]) - min(L[0]) < 1e-9
assert abs(L[1][1] - L[1][2]) < 1e-9 and abs(L[1][0] - L[1][1]) > 0.2
assert min(abs(L[2][i] - L[2][j]) for i in range(3) for j in range(i)) > 0.2


@figure("s7-shp-by-sides", size=(FULL, 1.35), panels=3, share=True, alt="Three triangles. An equilateral triangle with one tick on each of its three sides. An isosceles triangle with one tick on each of its two slanted sides. A scalene triangle whose three sides have one, two and three ticks.")
def shp_by_sides(a, b, c):
    for k in (a, b, c):
        kid(k, "normalsize")
        frame(k, -0.05, 0.0, 2.25, 1.85)
    a.polygon(EQU, fill=LIGHT, color="ink", width=LINE)
    for i in range(3):
        ticks(a, *side(EQU, i))
    a.caption = "equilateral"
    b.polygon(ISO, fill=LIGHT, color="ink", width=LINE)
    for i in (1, 2):
        ticks(b, *side(ISO, i))
    b.caption = "isosceles"
    c.polygon(SCA, fill=LIGHT, color="ink", width=LINE)
    for i in range(3):
        ticks(c, *side(SCA, i), n=i + 1)
    c.caption = "scalene"
