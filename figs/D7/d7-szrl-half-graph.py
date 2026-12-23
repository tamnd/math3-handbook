"""D7, Chapter 4, fig:szrl-half-graph. The matrix of the pair (A, B) in the half graph with n = 24, and the same matrix
with both sides cut into six intervals of four vertices.

The program checks the number of edges, the densities of all 36 blocks, and that a block on the diagonal has a witness
with two rows and two columns: density 0 against 5/8.
"""

import os
import sys

sys.path.insert(0, os.path.dirname(__file__))
from szrlkit import density, edges, frame, letters, matrix, rect  # noqa: E402

from mhb.figlib import FULL, figure, style  # noqa: E402

A = list(range(24))
H = [[int(i <= j) for j in A] for i in A]
T = [list(range(4 * s, 4 * s + 4)) for s in range(6)]
assert edges(H, A, A) == 300
for s in range(6):
    for t in range(6):
        assert density(H, T[s], T[t]) == (1 if s < t else 0 if s > t else 5 / 8)
    assert density(H, T[s][2:], T[s][:2]) == 0

ALT = ("Two squares with 24 rows and 24 columns of cells. In both the cells on and above the diagonal from the upper left "
       "to the lower right are black. In the right one lines cut the square into 36 blocks, and the six blocks on the "
       "diagonal, each a small staircase, are framed in color.")


@figure("d7-szrl-half-graph", size=(FULL, 2.6), panels=2, alt=ALT)
def draw(a, b):
    matrix(a, H, A, A)
    for i in A:
        for j in A:
            if i <= j:
                on = i // 4 == j // 4
                b.region(rect(j, j + 1, 23 - i, 24 - i), color="accent" if on else "ink", k=0.0)
    for c in (a, b):
        frame(c, 0, 24, 0, 24)
        c.label((12, 24), "B", pos="above")
        c.label((0, 12), "A", pos="left")
    for t in range(4, 24, 4):
        b.segment((t, 0), (t, 24), color="muted", width=style.CTRL)
        b.segment((0, t), (24, t), color="muted", width=style.CTRL)
    for s in range(6):
        frame(b, 4 * s, 4 * s + 4, 20 - 4 * s, 24 - 4 * s, color="accent", width=style.CURVE)
    letters((a, b), 12, -1.8)
