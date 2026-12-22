"""C6, Chapter 8, fig:imgp-jpeg. A test picture at three settings of the block transform.

The picture has 96 by 96 pixels with whole values from 0 to 255. The steps are 0.4, 2 and 8 times the table of
examples/C6/imaging, rounded and at least 1. The program checks the counts of nonzero coefficients among 9216, which are
1370, 745 and 336, and the root mean square errors, which are 3.05, 7.05 and 13.04.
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


def scene(n):
    """The test picture of examples/C6/imaging: a ramp, a disc, a bar and a grating, with values from 0 to 255."""
    y, x = (np.mgrid[0:n, 0:n] + 0.5) / n
    v = 60 + 100 * x
    v = np.where(np.hypot(x - 0.32, y - 0.36) <= 0.2, 220 - 60 * y, v)
    v = np.where((x >= 0.68) & (x <= 0.76) & (y >= 0.1) & (y <= 0.6), 30, v)
    wave = 128 + 90 * np.sin(2 * math.pi * (4 * x + 14 * x * x))
    v = np.where((y >= 0.72) & (y <= 0.92) & (x >= 0.1) & (x <= 0.9), wave, v)
    return np.floor(v + 0.5)


N = 96
TABLE = np.array([[16, 11, 10, 16, 24, 40, 51, 61], [12, 12, 14, 19, 26, 58, 60, 55], [14, 13, 16, 24, 40, 57, 69, 56],
                  [14, 17, 22, 29, 51, 87, 80, 62], [18, 22, 37, 56, 68, 109, 103, 77],
                  [24, 35, 55, 64, 81, 104, 113, 92], [49, 64, 78, 87, 103, 121, 120, 101],
                  [72, 92, 95, 98, 112, 100, 103, 99]])
C = np.array([[math.sqrt((2 if k else 1) / 8) * math.cos(math.pi * k * (j + 0.5) / 8) for j in range(8)]
              for k in range(8)])
F = scene(N)


def half_up(x):
    """Round to the nearest whole number, and halves away from 0, as math.Round in Go."""
    return np.sign(x) * np.floor(abs(x) + 0.5)


def code(scale):
    step = np.maximum(1, half_up(scale * TABLE))
    b = F.reshape(N // 8, 8, N // 8, 8).transpose(0, 2, 1, 3) - 128
    q = half_up(C @ b @ C.T / step)
    g = np.clip(half_up(C.T @ (q * step) @ C + 128), 0, 255)
    return g.transpose(0, 2, 1, 3).reshape(N, N), int((q != 0).sum())


SHOWN = [code(s) for s in (0.4, 2, 8)]
ERRORS = [round(float(((g - F) ** 2).mean() ** 0.5), 2) for g, _ in SHOWN]
assert [k for _, k in SHOWN] == [1370, 745, 336] and ERRORS == [3.05, 7.05, 13.04]

ALT = ("Four square pictures. First the test picture: a light disc, a dark bar and a band of waves on a gray ramp "
       "in a few shades. The second is nearly the same, with specks near the edges. In the third the specks are "
       "stronger. In the fourth the disc has a ragged border, the bar is split into stripes with ripples beside it, "
       "and the fine waves are uneven.")


@figure("c6-imgp-jpeg", size=(FULL, 1.6), panels=4, alt=ALT)
def jpeg(a, b, c, d):
    for p, z in ((a, F), *zip((b, c, d), [g for g, k in SHOWN], strict=True)):
        draw(p, z / 255, shades=12)
