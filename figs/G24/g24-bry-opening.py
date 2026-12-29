"""G24, Chapter 9, fig:bry-opening: weights a, b, c at the vertices of a triangle balance at the incentre.

The program puts the weights |BC|, |CA|, |AB| at A, B, C. It computes the balance point D of the weights at B and C,
asserts that AD bisects the angle A, and asserts that the balance point of all three weights is the incentre.
"""

import os
import sys

import numpy as np

sys.path.insert(0, os.path.dirname(__file__))
from g24kit import angle, incircle, orient, pt, sides, triangle_from_sides  # noqa: E402

from mhb.figlib import figure  # noqa: E402

A, B, C = triangle_from_sides(4.6, 3.9, 3.3)
a, b, c = sides(A, B, C)
D = (b * B + c * C) / (b + c)
I = (a * A + b * B + c * C) / (a + b + c)
assert np.isclose(b * np.linalg.norm(D - B), c * np.linalg.norm(C - D))
assert np.isclose(angle(B, A, D), angle(D, A, C))
assert abs(orient(A, D, I)) < 1e-9
assert np.allclose(I, incircle(A, B, C)[0])
assert len({round(a, 6), round(b, 6), round(c, 6)}) == 3

ALT = ("A triangle ABC with the base BC horizontal and A above it. At each vertex hangs a round weight, drawn as a "
       "shaded disc, and the discs grow with the weights a at A, b at B and c at C, so the weight at A is the "
       "largest. A coloured segment runs from A to the point D of BC, where the weights at B and C balance. The "
       "incentre I is marked on this segment; it is the balance point of the frame.")


def disc(cv, P, w, pos):
    r = 0.06 * w
    angles = np.linspace(0, 2 * np.pi, 48, endpoint=False)
    cv.region([P + r * np.array([np.cos(t), np.sin(t)]) for t in angles], color="muted", k=0.55)
    cv.circle(P, r, color="ink", width=0.5)


@figure("g24-bry-opening", size=(3.0, 2.4), alt=ALT)
def opening(cv):
    for P, w in ((A, a), (B, b), (C, c)):
        disc(cv, P, w, 0)
    cv.polygon([A, B, C], color="ink", width=1.1)
    cv.segment(A, D, color="accent", width=0.9)
    cv.point(A, "A", pos=90, gap=10)
    cv.point(B, "B", pos=200, gap=12)
    cv.point(C, "C", pos=-20, gap=11)
    cv.label(A, "a", pos=0, gap=12)
    cv.label(B, "b", pos=-80, gap=14)
    cv.label(C, "c", pos=-100, gap=12)
    cv.point(D, "D", pos=-90)
    cv.point(I, "I", pos=0)
