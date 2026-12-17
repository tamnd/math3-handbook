"""G2, Chapter 3, fig:isp-cube-diagonals.

The four long diagonals of the cube [-1,1]^3. A rotation of the cube permutes them; the quarter turn about the z
axis moves them in a cycle of length 4.

The method: the diagonals are the lines through (1,1,1), (-1,1,1), (-1,-1,1), (1,-1,1) and their opposites. The
program checks that the quarter turn about e3 sends each diagonal to the next one, and that the 24 rotations of
the cube give 24 different permutations of the diagonals.
"""

import itertools

import numpy as np

from mhb.figlib import figure
from ispkit import shade, solid

VIEW = (-60, 22)
D = np.array([(1, 1, 1), (-1, 1, 1), (-1, -1, 1), (1, -1, 1)], float)
Q = np.array([[0, -1, 0], [1, 0, 0], [0, 0, 1]], float)


def which(v):
    """The index of the diagonal through v."""
    for i, d in enumerate(D):
        if np.allclose(v, d) or np.allclose(v, -d):
            return i
    raise ValueError(v)


assert [which(Q @ d) for d in D] == [1, 2, 3, 0]
ROT = [np.array(P) * np.array(s)[:, None] for P in itertools.permutations(np.eye(3))
       for s in itertools.product((1, -1), repeat=3)]
ROT = [R for R in ROT if np.linalg.det(R) > 0]
assert len(ROT) == 24
assert len({tuple(which(R @ d) for d in D) for R in ROT}) == 24
COLS = ["series1", "series2", "series3", "series4"]

ALT = ("A shaded cube with its four long diagonals drawn in four colours and labelled d1 to d4. The z axis is drawn "
       "with an arrow that marks a quarter turn.")


@figure("g2-isp-cube-diagonals", size=(2.6, 2.5), view=VIEW, alt=ALT)
def diagonals(c):
    V, F, _ = solid("cube")
    s = np.sqrt(3)
    shade(c, V * s, F, VIEW, fill="muted", k=0.9, opacity=0.35, width=0.5)
    for i, (d, col) in enumerate(zip(D, COLS)):
        c.segment3(-d, d, color=col, width=1.1)
        c.label(d, r"d_%d" % (i + 1), pos=["right", "above", "left", "above"][i], color=col)
    c.segment3((0, 0, 1), (0, 0, 1.6), color="muted", width=0.6)
    c.label((0, 0, 1.6), r"e_3", pos="above")
