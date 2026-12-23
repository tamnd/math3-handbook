"""T3, Chapter 10, fig:anls-hilbert. The matrix 1/(l_r - l_s) for twelve points with distances of at least 1.

The program checks the distances, that the matrix is skew, and that its norm is at most pi."""

import numpy as np

from mhb.figlib import FULL, figure

L = np.array([0, 1, 2.2, 3.2, 4.7, 5.7, 6.8, 9.0, 10.0, 11.3, 12.3, 13.3])
assert len(L) == 12 and np.diff(L).min() > 1 - 1e-9
T = L[:, None] - L[None, :]
np.fill_diagonal(T, 1.0)
M = 1 / T
np.fill_diagonal(M, 0.0)
NORM = np.linalg.norm(M, 2)
assert np.abs(M + M.T).max() < 1e-12 and 1 < NORM < np.pi
print(NORM)
ALT = ("A square grid of 12 by 12 squares. The squares below the diagonal are filled, and those above it are hollow. The diagonal "
       "has small dots. The largest squares are next to the diagonal, and the size falls away from it. It falls faster "
       "where two neighbours are far apart, between the seventh and the eighth point.")


@figure("t3-anls-hilbert", size=(FULL * 0.72, 3.2), alt=ALT)
def matrix(c):
    for r in range(12):
        for s in range(12):
            x, y, h = s, -r, 0.45 * abs(M[r, s]) ** 0.5
            if r == s:
                c.point((x, y), r=0.6, color="muted")
                continue
            box = [(x - h, y - h), (x + h, y - h), (x + h, y + h), (x - h, y + h)]
            if M[r, s] > 0:
                c.polygon(box, fill="accent", color="accent", width=0.4)
            else:
                c.polygon(box, color="ink", width=0.6)
    for k in (0, 5, 11):
        c.label((k, 0.55), f"s = {k + 1}", pos="above", size="footnotesize")
        c.label((-0.55, -k), f"r = {k + 1}", pos="left", size="footnotesize")
