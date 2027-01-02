"""G11, Chapter 3, fig:thsm-gysin. The Gysin sequence @eq:thsm-gysin as a triangle.

Two corners are H^*(B) and one is H^*(S(E)). The map x -> x e(E) raises the degree by k, p^* keeps it, and p_! lowers it by
k - 1. The program checks that the three changes of degree add up to 1: once round the triangle, from H^i(B) to H^(i+k)(B),
to H^(i+k)(S(E)) and back to H^(i+1)(B), the degree goes up by 1.
"""

import numpy as np

from mhb.figlib import FULL, figure

k = 7                                                         # any rank: the sum does not depend on it
assert k + 0 - (k - 1) == 1

LEFT, RIGHT, BOTTOM = np.array([-2.0, 0.9]), np.array([2.0, 0.9]), np.array([0.0, -1.1])
PAD = 0.55

ALT = ("A triangle with three corners. The upper left and the upper right corner are both H star of B, and the lower corner is H "
       "star of S of E. An arrow from the upper left to the upper right corner is the product with e of E, marked: degree plus k. "
       "An arrow from the upper right corner down to the lower corner is p upper star, marked: degree plus 0. An arrow from the "
       "lower corner back to the upper left corner is p lower shriek, marked: degree minus k minus 1.")


def shorten(p, q, d=PAD):
    u = (q - p) / np.linalg.norm(q - p)
    return p + d * u, q - d * u


@figure("g11-thsm-gysin", size=(FULL, 2.0), alt=ALT)
def gysin(a):
    for p, t in ((LEFT, r"H^*(B)"), (RIGHT, r"H^*(B)"), (BOTTOM, r"H^*(S(E))")):
        a.label(p, t, pos="center")
    p, q = shorten(LEFT, RIGHT, 0.75)
    a.arrow(p, q, color="accent", width=1.0)
    a.label((LEFT + RIGHT) / 2, r"\smile e(E), \ \text{degree} + k", pos="above", color="accent", gap=4)
    p, q = shorten(RIGHT, BOTTOM, 0.6)
    a.arrow(p, q, color="accent", width=1.0)
    a.label((RIGHT + BOTTOM) / 2, r"p^*, \ \text{degree} + 0", pos="right", color="accent", gap=6)
    p, q = shorten(BOTTOM, LEFT, 0.6)
    a.arrow(p, q, color="accent", width=1.0)
    a.label((BOTTOM + LEFT) / 2, r"p_!, \ \text{degree} - (k - 1)", pos="left", color="accent", gap=6)
