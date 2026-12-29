"""G24, Chapter 8, fig:cxg-imo1977: IMO 1977 Problem 1.

The square has the vertices a = 1, b = i, c = -1, d = -i. The inner equilateral triangles ABK, BCL, CDM, DAN have
k = -w a - w^2 b and l = ik, m = -k, n = -ik, as in ex:cxg-imo1977. The program asserts that the triangles are
equilateral with K, L, M, N inside the square, that the twelve midpoints of KL, LM, MN, NK, AK, BK, BL, CL, CM, DM,
DN, AN have the modulus t = (sqrt 3 - 1)/2, and that their arguments are the twelve multiples of 30 degrees.
"""

import cmath
import math
import os
import sys

import numpy as np

sys.path.insert(0, os.path.dirname(__file__))
from g24kit import pt  # noqa: E402

from mhb.figlib import figure  # noqa: E402

W = cmath.exp(2j * cmath.pi / 3)
a, b, c, d = 1, 1j, -1, -1j
k = -W * a - W * W * b
l, m, n = 1j * k, -k, -1j * k
t = (math.sqrt(3) - 1) / 2
assert abs(k + t * (1 + 1j)) < 1e-12
for u, v, x in ((a, b, k), (b, c, l), (c, d, m), (d, a, n)):
    assert abs(abs(u - v) - abs(v - x)) < 1e-12 and abs(abs(u - v) - abs(x - u)) < 1e-12
    assert abs(x.real) + abs(x.imag) < 1  # inside the square |x| + |y| < 1
pairs = [(k, l), (l, m), (m, n), (n, k), (a, k), (b, k), (b, l), (c, l), (c, m), (d, m), (d, n), (a, n)]
mids = [(u + v) / 2 for u, v in pairs]
assert all(abs(abs(q) - t) < 1e-12 for q in mids)
args = sorted(round(math.degrees(cmath.phase(q))) % 360 for q in mids)
assert args == list(range(0, 360, 30))
assert all(abs(math.degrees(cmath.phase(q)) % 30) < 1e-9 or abs(math.degrees(cmath.phase(q)) % 30 - 30) < 1e-9
           for q in mids)


def p_(c_):
    return pt(c_.real, c_.imag)


ALT = ("A square ABCD, drawn as a diamond, with A on the right, B at the top, C on the left and D at the bottom. On "
       "each side an equilateral triangle points into the square: ABK, BCL, CDM and DAN. Their apexes K, L, M, N "
       "lie inside the square near the centre O, and the segments KL, LM, MN, NK form a small square. Twelve dots "
       "mark the midpoints of KL, LM, MN, NK and of the eight segments from the vertices of the square to the "
       "apexes. A dashed circle about O passes through all twelve dots.")


@figure("g24-cxg-imo1977", size=(3.0, 3.0), alt=ALT)
def imo1977(cv):
    cv.polygon([p_(a), p_(b), p_(c), p_(d)], color="ink", width=1.1)
    for u, v, x in ((a, b, k), (b, c, l), (c, d, m), (d, a, n)):
        cv.polyline([p_(u), p_(x), p_(v)], color="muted", width=0.6)
    cv.polygon([p_(k), p_(l), p_(m), p_(n)], color="muted", width=0.6)
    cv.circle(pt(0.0, 0.0), t, color="accent", width=0.8, dash="dashed")
    for q in mids:
        cv.point(p_(q), r=1.4, color="accent")
    cv.point(pt(0.0, 0.0), "O", pos=60, r=1.0)
    for u, name in ((a, "A"), (b, "B"), (c, "C"), (d, "D")):
        cv.point(p_(u), name, pos=math.degrees(cmath.phase(u)))
    for u, name in ((k, "K"), (l, "L"), (m, "M"), (n, "N")):
        cv.label(p_(u * 1.0), name, pos=math.degrees(cmath.phase(u)), size="small")
