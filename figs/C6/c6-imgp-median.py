"""C6, Chapter 8, fig:imgp-median. A row with one wrong value and a noisy edge, after a median and after a mean.

The row is (2, 2, 9, 2, 7, 7, 7). Inside it the median of three gives (2, 2, 7, 7, 7), and the mean of three gives
(4.33, 4.33, 6, 5.33, 7). The picture has 32 by 32 pixels, the value 0.2 left and 0.8 right of an edge, and about one
pixel in ten is replaced by 0 or 1 at random (seed 4). The program checks these numbers. It also counts the pixels
that are wrong by more than 0.05: 104 of 1024 in the picture, 1 after the median of 3 by 3 pixels, 408 after the mean.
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


ROW = [2, 2, 9, 2, 7, 7, 7]
WINDOWS = [ROW[i - 1:i + 2] for i in range(1, 6)]
MED, AVG = [sorted(w)[1] for w in WINDOWS], [sum(w) / 3 for w in WINDOWS]
assert MED == [2, 2, 7, 7, 7] and [round(v, 2) for v in AVG] == [4.33, 4.33, 6, 5.33, 7]
MASK = 2 ** 64 - 1
SEED = 4


def uniform():
    """The splitmix64 generator of examples/C6/imaging."""
    global SEED
    SEED = (SEED + 0x9E3779B97F4A7C15) & MASK
    z = SEED
    z = (z ^ z >> 30) * 0xBF58476D1CE4E5B9 & MASK
    z = (z ^ z >> 27) * 0x94D049BB133111EB & MASK
    return ((z ^ z >> 31) >> 11) / 2 ** 53


N = 32
CLEAN = np.where(np.arange(N) < N // 2, 0.2, 0.8) * np.ones((N, 1))
F = CLEAN.copy()
for i in range(N):
    for j in range(N):
        u = uniform()
        if u < 0.1:
            F[i, j] = 1.0 if u < 0.05 else 0.0
G = np.pad(F, 1, mode="edge")
STACK = np.sort([G[1 + a:N + 1 + a, 1 + b:N + 1 + b] for a in (-1, 0, 1) for b in (-1, 0, 1)], axis=0)
MEDIAN, MEAN = STACK[4], STACK.mean(axis=0)
assert [int((abs(g - CLEAN) > 0.05).sum()) for g in (F, MEDIAN, MEAN)] == [104, 1, 408]

ALT = ("Four panels. The first shows a row of seven values as gray bars, the third one far too high. A solid line for "
       "the median jumps from 2 to 7, and a dashed line for the mean goes up, falls a little and goes up again. "
       "The second is a picture with a dark left half and a light right half and many black and white dots. In the third nearly all dots "
       "are gone and the edge is sharp. In the fourth the dots are gray blocks and the edge is blurred.")


@figure("c6-imgp-median", size=(FULL, 1.6), panels=4, share=False, aspect="equal", ratios=(1.25, 1, 1, 1), alt=ALT)
def median(a, b, c, d):
    a.view(-0.8, 9.2, -0.6, 9.6)
    for i, v in enumerate(ROW):
        a.path([(1.2 * i, 0), (1.2 * i + 1, 0), (1.2 * i + 1, v), (1.2 * i, v)], closed=True, color=None, layer=1,
               fill=tint("ink", 0.75))
    a.segment((-0.3, 0), (8.6, 0), width=0.5)
    at = [1.2 * i + 0.5 for i in range(1, 6)]
    a.polyline(list(zip(at, MED, strict=True)), color="accent", width=1.1)
    a.polyline(list(zip(at, AVG, strict=True)), color="ink", width=0.9, dash="dashed")
    for x, v in zip(at, MED, strict=True):
        a.point((x, v), color="accent", r=1.2)
    draw(b, F)
    draw(c, MEDIAN)
    draw(d, MEAN)
