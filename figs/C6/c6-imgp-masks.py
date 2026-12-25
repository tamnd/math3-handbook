"""C6, Chapter 8, fig:imgp-masks. A picture of 64 by 64 pixels and its output for three masks.

The picture has a disc of radius 14 (value 1), a bar (value 0.6) and the ground 0.2. The masks are the mean of 5 by 5
pixels, the Gaussian filter of width 2, and the difference of the two horizontal neighbors, drawn with 0 as mid gray.
The program checks that the first two keep the mean of a constant picture and that the third gives 0 there. It also
checks that the difference is 0 on more than 90 percent of the picture.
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


def along(f, w, axis):
    """The convolution of f with the weights w along one axis. Outside, the nearest pixel counts."""
    r = len(w) // 2
    g = np.pad(f, [(r, r) if a == axis else (0, 0) for a in (0, 1)], mode="edge")
    n = f.shape[axis]
    return sum(w[k] * np.take(g, np.arange(n) + 2 * r - k, axis=axis) for k in range(2 * r + 1))


def gauss(s):
    k = np.arange(-math.ceil(3 * s), math.ceil(3 * s) + 1)
    w = np.exp(-k ** 2 / (2 * s * s))
    return w / w.sum()


def smooth(f, s):
    return along(along(f, gauss(s), 1), gauss(s), 0)


Y, X = np.mgrid[0:64, 0:64]
F = np.full((64, 64), 0.2)
F[np.hypot(X - 22, Y - 24) <= 14] = 1.0
F[(X >= 46) & (X < 54) & (Y >= 10) & (Y < 54)] = 0.6
BOX, DIFF = np.full(5, 0.2), np.array([0.5, 0, -0.5])
MEAN = along(along(F, BOX, 1), BOX, 0)
ACROSS = along(F, DIFF, 1)
ONE = np.ones((9, 9))
assert np.allclose(along(along(ONE, BOX, 1), BOX, 0), 1) and np.allclose(smooth(ONE, 2), 1)
assert np.allclose(along(ONE, DIFF, 1), 0) and (abs(ACROSS) < 1e-12).mean() > 0.9
assert ACROSS[24, 8] > 0 > ACROSS[24, 36]             # brighter to the right, then darker to the right

ALT = ("Four square pictures. First a white disc and a light gray bar on a dark ground. In the second and the third "
       "the borders of the shapes are blurred. The fourth is mid gray, with a white arc on the left side of the disc, "
       "a black arc on its right side, and a light and a dark line at the sides of the bar.")


@figure("c6-imgp-masks", size=(FULL, 1.6), panels=4, alt=ALT)
def masks(a, b, c, d):
    draw(a, F)
    draw(b, MEAN)
    draw(c, smooth(F, 2))
    draw(d, 0.5 + 1.2 * ACROSS)
