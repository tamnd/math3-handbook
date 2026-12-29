"""G26, Chapter 7, fig:alfe-rectangles. Two rectangles of area 2, their sum, and the plane of the side vectors.

Panel (a): K = [0, 1] x [0, 2] and L = [0, 2] x [0, 1], both with a corner at 0, inside their sum K + L = [0, 3]^2.
Panel (b): the plane of the side vectors (a, b), the hyperbola ab = 2, the points K = (1, 2) and L = (2, 1), and the
segment between them. The program checks that K + L is the square [0, 3]^2, that 2V(K, L) = 9 - 2 - 2 = 5, that
V(K, L)^2 >= vol(K) vol(L), and that the midpoint (3/2, 3/2) of the segment lies above the hyperbola.
"""

import itertools
import math

import numpy as np

from mhb.figlib import FULL, figure


def box(w, h):
    return np.array([[0, 0], [w, 0], [w, h], [0, h]], dtype=float)


K = box(1, 2)
L = box(2, 1)
SUMS = np.array([p + q for p, q in itertools.product(K, L)])
assert np.allclose(SUMS.min(axis=0), [0, 0]) and np.allclose(SUMS.max(axis=0), [3, 3])
V = (9 - 2 - 2) / 2
assert math.isclose(V, 2.5) and V * V >= 2 * 2
MID = (1.5, 1.5)
assert MID[0] * MID[1] > 2

ALT = ("Two panels. Left: a square of side 3 with a tall rectangle K of width 1 and height 2 and a wide rectangle L "
       "of width 2 and height 1 at its lower left corner. Right: axes a and b, the hyperbola ab = 2, the points "
       "K = (1, 2) and L = (2, 1) on it, and the straight segment between them, which runs above the hyperbola.")


@figure("g26-alfe-rectangles", size=(FULL, 2.3), panels=2, share=False, ratios=(1.0, 1.15), alt=ALT)
def rectangles(left, right):
    left.view(-0.4, 3.5, -0.5, 3.4)
    left.region(box(3, 3), color="light", k=1.0, edge="ink")
    left.region(K, color="accent", k=0.5, edge="accent")
    left.region(L, color="muted", k=0.5, edge="ink")
    left.label((0.5, 1.5), "K", pos="center")
    left.label((1.5, 0.5), "L", pos="center")
    left.label((2.1, 2.1), "K + L", pos="center")
    right.view(-0.5, 3.6, -0.5, 3.6)
    right.axes(0, 3.2, 0, 3.2, xlabel="a", ylabel="b", xticks=(1, 2, 3), yticks=(1, 2, 3))
    xs = np.linspace(2 / 3.2, 3.2, 120)
    right.curve(np.column_stack([xs, 2 / xs]), color="accent")
    right.label((3.0, 2 / 3.0), "ab = 2", pos="above right")
    right.segment((1, 2), (2, 1), color="ink")
    right.point((1, 2), "K", pos="above right")
    right.point((2, 1), "L", pos="above right")
    right.point(MID, hollow=True)
