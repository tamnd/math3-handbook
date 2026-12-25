"""N8, Chapter 9, fig:fagr-walsh. The Walsh-Hadamard matrix of order 8.

The entry in row x and column y, for x and y from 0 to 7, is (-1)^(number of binary digits 1 that x and y share). The
program checks that the matrix is symmetric, that its square is 8 times the identity, and that it is built from four
blocks W, W, W, -W with the matrix W of order 4.
"""

import numpy as np

from mhb.figlib import FULL, figure

W = np.array([[(-1) ** bin(x & y).count("1") for y in range(8)] for x in range(8)])
assert (W == W.T).all() and (W @ W == 8 * np.eye(8, dtype=int)).all()
Q = W[:4, :4]
assert (W == np.block([[Q, Q], [Q, -Q]])).all()

ALT = ("An 8 by 8 table of signs, with the shaded cells for -1 and the white cells for 1. The first row and the first "
       "column are 1. Heavy lines divide the table into four blocks of 4 by 4. Three blocks are equal, and in the lower "
       "right block all signs are the opposite ones.")


@figure("n8-fagr-walsh", size=(FULL * 0.8, 2.5), aspect="auto", alt=ALT)
def walsh(c):
    for x in range(8):
        for y in range(8):
            box = [(y, -x), (y + 1, -x), (y + 1, -x - 1), (y, -x - 1)]
            if W[x, y] < 0:
                c.region(box, color="accent", k=0.65, edge="muted", width=0.4)
            else:
                c.polygon(box, color="muted", width=0.4)
            c.label((y + 0.5, -x - 0.5), "-1" if W[x, y] < 0 else "1", pos="center", size="scriptsize")
        c.label((-0.55, -x - 0.5), format(x, "03b"), pos="center", size="scriptsize")
        c.label((x + 0.5, 0.45), format(x, "03b"), pos="center", size="scriptsize")
    c.label((-0.55, 0.45), "x, y", pos="center", size="scriptsize")
    c.segment((4, 0), (4, -8), color="ink", width=1.0)
    c.segment((0, -4), (8, -4), color="ink", width=1.0)
