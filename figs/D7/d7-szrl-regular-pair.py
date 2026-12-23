"""D7, Chapter 4, fig:szrl-regular-pair. Two pairs with 32 and 32 vertices: a random one and one made of two black
quarters. A frame marks the same sets X and Y with 12 vertices each in both.

The random pair uses the generator Rand of szrlkit with the seed 4: cell after cell, row by row, is black if the next
random number is below 1/2. The program checks the numbers of black cells in the pairs and in the frames.
"""

import os
import sys

sys.path.insert(0, os.path.dirname(__file__))
from szrlkit import edges, frame, letters, matrix, pair  # noqa: E402

from mhb.figlib import FULL, figure, style  # noqa: E402

A = list(range(32))
X, Y = list(range(2, 14)), list(range(2, 14))
M = pair(lambda u, v: 0.5, 4)
Q = [[int((u < 16) == (v < 16)) for v in A] for u in A]
print(edges(M, A, A), edges(M, X, Y))
assert edges(Q, A, A) == 512 and edges(Q, X, Y) == 144

ALT = ("Two squares with 32 rows and 32 columns of cells. Left: black and white cells without a pattern, with a framed "
       "square of 12 rows and 12 columns that looks the same inside. Right: the upper left and the lower right quarter "
       "are black, the other two are white, and the framed square lies inside the black upper left quarter.")


@figure("d7-szrl-regular-pair", size=(FULL, 2.6), panels=2, alt=ALT)
def draw(a, b):
    for c, m in ((a, M), (b, Q)):
        matrix(c, m, A, A)
        frame(c, 0, 32, 0, 32)
        frame(c, 2, 14, 18, 30, color="accent", width=2.2)
        c.label((8, 32), "Y", pos="above", color="accent")
        c.label((0, 24), "X", pos="left", color="accent")
    letters((a, b), 16, -2.4)
    assert style.VECTOR < 2.2
