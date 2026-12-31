"""C13, Chapter 5, fig:qmcd-local-discrepancy. The first 12 Halton points (phi_2(i), phi_3(i)), i = 0, ..., 11, and
the box [0, 0.6) x [0, 0.5). The points in the box are filled and the others hollow.
Checked: the box holds 6 points, so the local discrepancy is 6/12 - 0.3 = 0.2, as in Section 5.2."""
import os
import sys

sys.path.insert(0, os.path.dirname(__file__))
from mhb.figlib import HALF, figure  # noqa: E402

import numpy as np  # noqa: E402


def radical_inverse(i, b):
    x, f = 0.0, 1.0 / b
    while i > 0:
        x += (i % b) * f
        i //= b
        f /= b
    return x


PTS = np.array([[radical_inverse(i, 2), radical_inverse(i, 3)] for i in range(12)])
A = (0.6, 0.5)
IN = (PTS[:, 0] < A[0]) & (PTS[:, 1] < A[1])
assert IN.sum() == 6 and abs(IN.sum() / 12 - A[0] * A[1] - 0.2) < 1e-12

ALT = ("A unit square with 12 dots and a shaded box in the lower left corner, 0.6 wide and 0.5 high. Six dots lie in "
       "the box and are filled; the other six lie outside and are hollow.")


@figure("c13-qmcd-local-discrepancy", size=(HALF, HALF), alt=ALT)
def draw(c):
    c.axes(0, 1, 0, 1, xlabel="x_1", ylabel="x_2", xticks=[0, 0.6, 1], yticks=[0, 0.5, 1], over=0.12)
    c.polygon([(0, 0), (1, 0), (1, 1), (0, 1)], color="muted")
    c.region([(0, 0), (A[0], 0), A, (0, A[1])], color="accent", edge="accent")
    for p, inside in zip(PTS, IN):
        c.point(tuple(p), hollow=not inside, color="accent" if inside else "ink", r=1.8)
    c.label((A[0] / 2, A[1]), r"[0, a)", pos="above", size="footnotesize")
