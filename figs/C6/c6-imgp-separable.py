"""C6, Chapter 8, fig:imgp-separable. The mask of the Gaussian filter of width 1 as a column times a row.

The weights exp(-k^2/2), |k| <= 3, divided by their sum, are 0.0044, 0.0540, 0.2420, 0.3991, and so on back. The
program checks that the mask of 7 by 7 products has rank 1 and the sum 1. It also checks that the mask with -4 in the
middle and 1 at its four neighbors has rank 2.
"""

import math

import numpy as np

from mhb.figlib import FULL, figure
from mhb.figlib.tikz import tint


def draw(c, z, x0=0, y0=0, shades=10):
    """The values of z from 0 (black) to 1 (white) as squares of side 1. Equal squares are joined, one path a shade."""
    m, n = z.shape
    level = np.round((1 - np.clip(z, 0, 1)) * shades).astype(int)
    for q in range(1, shades + 1):
        rects, rows = [], {}
        for i in range(m + 1):
            now = {}
            if i < m:
                on = np.flatnonzero(np.diff(np.concatenate([[0], level[i] == q, [0]])))
                for a, b in zip(on[::2], on[1::2], strict=True):
                    now[(a, b)] = rows.pop((a, b), i)
            rects += [(a, b, top, i) for (a, b), top in rows.items()]
            rows = now
        for s in range(0, len(rects), 200):
            part = [[(x0 + a, y0 + m - t), (x0 + b, y0 + m - t), (x0 + b, y0 + m - i), (x0 + a, y0 + m - i)]
                    for a, b, t, i in rects[s:s + 200]]
            c.path([p for r in part for p in (*r, r[0], part[0][0])], color=None, closed=True, layer=1,
                   fill=tint("ink", 1 - q / shades))
    c.path([(x0, y0), (x0 + n, y0), (x0 + n, y0 + m), (x0, y0 + m)], closed=True, color="ink", width=0.4)


K = np.arange(-3, 4)
W = np.exp(-K ** 2 / 2)
W /= W.sum()
MASK = np.outer(W, W)
assert [round(float(w), 4) for w in W[:4]] == [0.0044, 0.054, 0.242, 0.3991]
assert np.linalg.matrix_rank(MASK) == 1 and abs(MASK.sum() - 1) < 1e-12
assert np.linalg.matrix_rank(np.array([[0, 1, 0], [1, -4, 1], [0, 1, 0]])) == 2

ALT = ("A column of seven squares, a row of seven squares and a table of seven by seven squares. Each is dark in the "
       "middle and becomes lighter toward the ends. The table is darkest at its center and round in shape.")


@figure("c6-imgp-separable", size=(FULL * 0.6, 1.5), aspect="equal", alt=ALT)
def separable(c):
    c.view(-0.5, 22.5, -0.5, 7.5)
    draw(c, 1 - W[:, None] / W.max(), shades=20)
    draw(c, 1 - W[None, :] / W.max(), x0=4, y0=3, shades=20)
    draw(c, 1 - MASK / MASK.max(), x0=15, shades=20)
    c.label((2.5, 3.5), r"\cdot", pos="center")
    c.label((13, 3.5), "=", pos="center")
    for i in range(1, 7):
        c.segment((0, i), (1, i), color="muted", width=0.2)
        c.segment((4 + i, 3), (4 + i, 4), color="muted", width=0.2)
        c.segment((15 + i, 0), (15 + i, 7), color="muted", width=0.2)
        c.segment((15, i), (22, i), color="muted", width=0.2)
