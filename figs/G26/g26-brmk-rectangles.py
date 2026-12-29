"""G26, Chapter 5, fig:brmk-rectangles. Two rectangles of area 4 and their sum, a square of area 25.

Left: A = [0, 1] x [0, 4] and B = [0, 4] x [0, 1], both with a corner at 0. Right: the sum A + B, which is the
square [0, 5]^2, with A and the translate B + (1, 4) drawn in it. The program forms A + B as the hull of the
sixteen sums of corners, checks that it is the square [0, 5]^2, and checks the numbers 4, 25, 2 + 2 = 4 < 5.
"""

import itertools
import math

import numpy as np

from mhb.figlib import FULL, figure


def box(w, h, x=0.0, y=0.0):
    return np.array([[x, y], [x + w, y], [x + w, y + h], [x, y + h]], dtype=float)


A = box(1, 4)
B = box(4, 1)
SUMS = np.array([p + q for p, q in itertools.product(A, B)])
assert np.allclose(SUMS.min(axis=0), [0, 0]) and np.allclose(SUMS.max(axis=0), [5, 5])
assert {(0.0, 0.0), (5.0, 0.0), (5.0, 5.0), (0.0, 5.0)} <= {tuple(p) for p in SUMS}


def area(P):
    x, y = P[:, 0], P[:, 1]
    return 0.5 * (np.dot(x, np.roll(y, -1)) - np.dot(y, np.roll(x, -1)))


S = box(5, 5)
assert math.isclose(area(A), 4) and math.isclose(area(B), 4) and math.isclose(area(S), 25)
assert math.isclose(math.sqrt(area(A)) + math.sqrt(area(B)), 4) and math.isclose(math.sqrt(area(S)), 5)

ALT = ("Two panels. Left: a tall rectangle A of width 1 and height 4 and a wide rectangle B of width 4 and height 1, "
       "both with a corner at the origin, so that they cross in a unit square. Right: the sum A + B, a square of "
       "side 5, with A at its lower left corner and a copy of B along its top side.")


@figure("g26-brmk-rectangles", size=(FULL, 2.4), panels=2, cols=2, alt=ALT)
def rectangles(left, right):
    for c in (left, right):
        c.view(-0.8, 5.8, -0.9, 5.6)
    left.region(A, color="accent", edge="accent")
    left.region(B, color="muted", edge="ink")
    left.point((0, 0), r=1.0)
    left.label((0.5, 3.2), "A", pos="center")
    left.label((3.2, 0.5), "B", pos="center")
    left.text((2.6, 2.6), "area 4 each", pos="center")
    right.region(S, color="accent", edge="accent")
    right.polygon(A, color="ink", width=0.8, dash="dashed")
    right.polygon(box(4, 1, 1, 4), color="ink", width=0.8, dash="dashed")
    right.point((0, 0), r=1.0)
    right.label((0.5, 2.0), "A", pos="center")
    right.label((3.0, 4.5), "B + (1, 4)", pos="center")
    right.text((3.0, 2.0), "area 25", pos="center")
    right.label((2.5, 0), "A + B", pos="below")
