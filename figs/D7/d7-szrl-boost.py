"""D7, Chapter 4, fig:szrl-boost. An irregular pair with 32 and 32 vertices, the same pair with the vertices of its
witness first, and the four densities after the cut.

A cell is black with the probability 0.85 for rows in X and columns in Y, and 0.3 otherwise, with the generator Rand of
szrlkit and the seed 1. X and Y have 12 vertices each and are spread over the 32 rows and columns. The program checks
the densities and the energies of the caption.
"""

import math
import os
import sys

sys.path.insert(0, os.path.dirname(__file__))
from szrlkit import density, frame, matrix, pair, rect, two_way  # noqa: E402

from mhb.figlib import FULL, figure, style  # noqa: E402

A = list(range(32))
X = [1, 4, 6, 9, 11, 14, 17, 19, 22, 25, 28, 30]
Y = [0, 3, 5, 8, 12, 13, 16, 20, 23, 24, 27, 31]
M = pair(lambda u, v: 0.85 if u in X and v in Y else 0.3, 1)
D = density(M, A, A)
F = two_way(M, X, Y)
W = [[12 * 12, 12 * 20], [20 * 12, 20 * 20]]
E1 = sum(W[i][j] * F[i][j] ** 2 for i in range(2) for j in range(2)) / 1024
assert [round(x, 3) for x in (D, F[0][0], F[0][1], F[1][0], F[1][1], D * D, E1)] == [
    0.408, 0.819, 0.342, 0.312, 0.357, 0.167, 0.195]
assert math.isclose(sum(W[i][j] * F[i][j] for i in range(2) for j in range(2)) / 1024, D)

ALT = ("Three squares. Left: 32 rows and 32 columns of black and white cells without a clear pattern. Middle: the same "
       "cells in a new order, with a framed dense block of 12 rows and 12 columns in the upper left corner. Right: the "
       "square cut into four blocks, each one in an even shade with its density as a number, the upper left one the "
       "darkest.")


@figure("d7-szrl-boost", size=(FULL, 2.1), panels=3, alt=ALT)
def draw(a, b, c):
    matrix(a, M, A, A)
    matrix(b, M, X + [u for u in A if u not in X], Y + [v for v in A if v not in Y])
    xs, ys = [(0, 12), (12, 32)], [(20, 32), (0, 20)]
    for i in range(2):
        for j in range(2):
            c.region(rect(*xs[j], *ys[i]), color="ink", k=1 - F[i][j] * 0.75)
            c.label((sum(xs[j]) / 2, sum(ys[i]) / 2), f"{F[i][j]:.3f}", pos="center", size="footnotesize",
                    color="white" if F[i][j] > 0.6 else "ink")
    for p in (a, b, c):
        frame(p, 0, 32, 0, 32)
    a.label((16, 32), "B", pos="above")
    a.label((0, 16), "A", pos="left")
    for p in (b, c):
        frame(p, 0, 12, 20, 32, color="accent", width=2.0)
        p.label((6, 32), "Y", pos="above", color="accent")
        p.label((0, 26), "X", pos="left", color="accent")
        p.segment((12, 0), (12, 32), color="accent", width=style.VECTOR)
        p.segment((0, 20), (32, 20), color="accent", width=style.VECTOR)
