"""C13, Chapter 5, fig:qmcd-nets. The (0, 4, 2)-net x_i = (phi_2(i), i/16), i = 0, ..., 15, in base 2. Left: the 16
elementary intervals of shape 1/4 x 1/4. Right: the 16 intervals of shape 1/8 x 1/2.
Checked: the points times 16 are the list of Section 5.6; each of the 16 intervals of each of the five shapes
2^(-k) x 2^(k-4), k = 0, ..., 4, holds exactly one point."""
import os
import sys

sys.path.insert(0, os.path.dirname(__file__))
from mhb.figlib import figure  # noqa: E402


def radical_inverse(i, b):
    x, f = 0.0, 1.0 / b
    while i > 0:
        x += (i % b) * f
        i //= b
        f /= b
    return x


PTS = [(radical_inverse(i, 2), i / 16) for i in range(16)]
assert [round(16 * p[0]) for p in PTS] == [0, 8, 4, 12, 2, 10, 6, 14, 1, 9, 5, 13, 3, 11, 7, 15]
for k in range(5):
    cells = sorted((int(x * 2 ** k), int(y * 2 ** (4 - k))) for x, y in PTS)
    assert cells == sorted((i, j) for i in range(2 ** k) for j in range(2 ** (4 - k))), k

ALT = ("Two unit squares, each with the same 16 dots. Left: the square is cut into a 4 by 4 grid of small squares, and "
       "each small square holds one dot. Right: the square is cut into 8 columns and 2 rows of tall boxes, and each "
       "box holds one dot.")


@figure("c13-qmcd-nets", size=(4.4, 2.1), panels=2, alt=ALT)
def draw(a, b):
    for cv, nx, ny in ((a, 4, 4), (b, 8, 2)):
        cv.polygon([(0, 0), (1, 0), (1, 1), (0, 1)], color="ink")
        for i in range(1, nx):
            cv.segment((i / nx, 0), (i / nx, 1), color="muted", width=0.4)
        for j in range(1, ny):
            cv.segment((0, j / ny), (1, j / ny), color="muted", width=0.4)
        for p in PTS:
            cv.point(p, color="accent", r=1.8)
        cv.label((0.5, 1.0), rf"\tfrac{{1}}{{{nx}}} \times \tfrac{{1}}{{{ny}}}", pos="above", size="footnotesize")
