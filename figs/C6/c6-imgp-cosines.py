"""C6, Chapter 8, fig:imgp-cosines. The 64 blocks of the cosine transform of type II for 8 by 8 pixels.

The block (k, l) is the product of the vector c_k along the columns and c_l along the rows. White is the largest value
of the block and black the opposite value. The program checks that the 64 blocks are orthonormal and that the block
(k, l) has k changes of sign down a column and l along a row.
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


N = 8
C = np.array([[math.sqrt((2 if k else 1) / N) * math.cos(math.pi * k * (j + 0.5) / N) for j in range(N)]
              for k in range(N)])
BLOCKS = np.einsum("ki,lj->klij", C, C)
FLAT = BLOCKS.reshape(64, 64)
assert np.allclose(FLAT @ FLAT.T, np.eye(64))
assert all((np.diff(np.sign(C[k])) != 0).sum() == k for k in range(N))

ALT = ("Eight rows of eight square pictures. The one at the top left is even. From left to right the pictures have "
       "more and more vertical stripes, from top to bottom more and more horizontal stripes. The last one is a fine "
       "pattern of small light and dark squares.")


@figure("c6-imgp-cosines", size=(FULL * 0.62, 3.3), aspect="equal", alt=ALT)
def cosines(c):
    for k in range(N):
        for l in range(N):
            z = BLOCKS[k, l]
            draw(c, 0.5 + 0.5 * z / abs(z).max(), x0=9.5 * l, y0=9.5 * (N - 1 - k), shades=8)
