"""A2, Chapter 5, fig:minp-stretch-shear. A = S + N with S semisimple, N nilpotent and SN = NS.

A = [[3, 1], [-1, 1]] has chi = m = (x - 2)^2. S = 2I and N = A - 2I = [[1, 1], [-1, -1]], with N^2 = 0. The unit
square goes to the square [0, 2]^2 under S, onto the segment from 0 to (2, -2) on the line of (1, -1) under N, and
to the parallelogram 0, (3, -1), (4, 0), (1, 1) under A. The method: the program checks A = S + N, SN = NS, N^2 = 0,
and computes the images of the corners.
"""

import numpy as np

from mhb.figlib import FULL, figure, style

A = np.array([[3, 1], [-1, 1]])
I2 = np.eye(2, dtype=int)
S, N = 2 * I2, A - 2 * I2
assert (A == S + N).all() and (S @ N == N @ S).all()
assert not (N @ N).any() and N.any()                        # N^2 = 0, N is not 0
assert np.allclose(np.poly(A), [1, -4, 4])                  # chi = (x - 2)^2
SQ = [np.array(p) for p in ((0, 0), (1, 0), (1, 1), (0, 1))]
assert [list(N @ p) for p in SQ] == [[0, 0], [1, -1], [2, -2], [1, -1]]
assert [list(A @ p) for p in SQ] == [[0, 0], [3, -1], [4, 0], [1, 1]]

ALT = ("Three panels at one scale, each with the unit square in grey. Left: its image under S = 2I, the square "
       "with side 2. Middle: its image under N, the segment from the origin to (2, -2) on the dashed line of "
       "(1, -1). Right: its image under A, the parallelogram with corners 0, (3, -1), (4, 0) and (1, 1).")


@figure("a2-minp-stretch-shear", size=(FULL, 2.1), panels=3, alt=ALT)
def stretch_shear(*cs):
    for c, M, cap in zip(cs, (S, N, A), ("$S = 2I$", "$N = A - 2I$", "$A = S + N$")):
        c.view(-0.6, 4.4, -2.4, 2.3)
        c.axes(-0.5, 4.2, -2.3, 2.2, xlabel="", ylabel="", xticks=(), yticks=())
        c.region(SQ, color="muted", k=0.85, edge="muted")
        img = [M @ p for p in SQ]
        if M is N:
            c.line((0, 0), (1, -1), color="muted", dash="dashed")
            c.segment(img[0], img[2], color="accent", width=style.CURVE)
            c.point(img[2], label="(2, -2)", pos="right", color="accent")
        else:
            c.polygon(img, color="accent", width=style.CURVE)
        c.caption = cap
