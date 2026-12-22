"""G7, Chapter 11, fig:cubs-real. Four surfaces a (x^3 + y^3) + c (z^3 + w^3) = (x + y + z + w)^3 with their real lines.

The program computes all 27 complex lines from the line x + y = z + w = 0 and counts the real ones. The matrix of each
panel puts all real lines through the ball that is drawn.
"""

import os
import sys

import numpy as np

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from _cubs import Surface, chord, line, real_lines, surface  # noqa: E402

from mhb.figlib import FULL, figure  # noqa: E402

CASES = [((1, 1), 27, 1.98, (-0.784, 0.611, -0.074, -0.083)), ((0.5, 3), 15, 0.74, (0.708, -0.699, -0.100, 0.027)),
         ((2, 5), 7, 0.93, (-0.324, -0.350, -0.258, 0.840)), ((5, 5), 3, 0.81, (-0.256, -0.251, -0.274, 0.892))]


def frame(c, r):
    """The centre c of the ball and an orthogonal frame of the size r."""
    B = [np.array(c, float) / np.linalg.norm(c)]
    for v in ((0.6, 0.6, -0.2, 0.1), (0, 0, 1, 1), (0, 0, 1, -1)):
        v = np.array(v, float)
        for b in B:
            v = v - (v @ b) * b
        B.append(v / np.linalg.norm(v))
    return np.column_stack([r * B[1], r * B[2], r * B[3], B[0]])


ALT = ("Four curved surfaces in a ball, shaded, with straight dark lines on them. The first is covered by many lines. "
       "The next ones have fewer lines, and the last one is a smooth sheet with three lines.")


@figure("g7-cubs-real", size=(FULL, 3.5), panels=4, cols=2, view=(30, 20), alt=ALT)
def real(cvs):
    for cv, ((a, c), count, r, centre) in zip(cvs, CASES):
        F = lambda v: a * (v[0] ** 3 + v[1] ** 3) + c * (v[2] ** 3 + v[3] ** 3) - sum(v) ** 3
        S, L = Surface(F, frame(centre, r)), real_lines(F, (1, -1, 0, 0), (0, 0, 1, -1))
        assert len(L) == count
        ends = [chord(S, p, q) for p, q in L]
        assert None not in ends
        surface(cv, S, n=200)
        for e in ends:
            line(cv, S, e, width=0.75)
        cv.caption = f"{count} lines"
