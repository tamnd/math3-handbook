"""G24, Chapter 7, fig:lgt-stewart: the lengths of Stewart's theorem.

The triangle has the sides a = 6, b = 4.5, c = 5, and D is the point of BC with |BD| = m = 2.2. The program asserts
b^2 m + c^2 n = a (d^2 + m n) with n = a - m and d = |AD|.
"""

import os
import sys

import numpy as np

sys.path.insert(0, os.path.dirname(__file__))
from g24kit import dist, midpoint, pt, triangle_from_sides  # noqa: E402

from mhb.figlib import figure  # noqa: E402

a, b, c = 6.0, 4.5, 5.0
A, B, C = triangle_from_sides(a, b, c)
m = 2.2
n = a - m
D = B + (m / a) * (C - B)
d = dist(A, D)
assert np.isclose(dist(B, D), m) and np.isclose(dist(D, C), n)
assert np.isclose(b ** 2 * m + c ** 2 * n, a * (d ** 2 + m * n))

ALT = ("A triangle ABC with the base BC at the bottom. A coloured segment of length d joins A to a point D of BC. "
       "The part BD has the length m and the part DC the length n; a brace under BC gives the whole length a. The "
       "sides AB and AC carry the lengths c and b.")


@figure("g24-lgt-stewart", size=(2.8, 2.1), alt=ALT)
def stewart(cv):
    cv.polygon([A, B, C], color="ink", width=1.0)
    cv.segment(A, D, color="accent", width=0.9)
    off = pt(0.0, -0.25)
    cv.brace(C + off, B + off, label="a")
    cv.label(midpoint(B, D), "m", pos=90)
    cv.label(midpoint(D, C), "n", pos=90)
    cv.label(midpoint(A, D), "d", pos=0, color="accent")
    cv.label(midpoint(A, B), "c", pos=150)
    cv.label(midpoint(A, C), "b", pos=30)
    cv.point(A, "A", pos=90)
    cv.point(B, "B", pos=180)
    cv.point(C, "C", pos=0)
    cv.point(D, "D", pos=125)
