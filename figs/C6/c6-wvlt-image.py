"""C6, Chapter 7, fig:wvlt-image. A test image and its transform over two scales with the four-tap filter.

The image has 128 x 128 pixels, with a disc, a tilted square and a frame on a light ground. One step works on the
rows and then on the columns, with periodic records. The averages go to the front half and the details to the back
half. The program checks that the energy stays the same. It also checks that at least 85 percent of the details are
below 1/100 of the largest one.
"""

import math

import numpy as np

from mhb.figlib import FULL, figure
from mhb.figlib.tikz import tint

N = 128
R = math.sqrt(3)
H = np.array([1 + R, 3 + R, 3 - R, 1 - R]) / (4 * math.sqrt(2))
G = [(-1) ** (n % 2) * H[1 - n] for n in range(-2, 2)]

Y, X = np.mgrid[0:N, 0:N] + 0.5
IMAGE = np.full((N, N), 0.1)
IMAGE[(X - 42) ** 2 + (Y - 46) ** 2 < 28 ** 2] = 0.75
IMAGE[abs(X - 88) + abs(Y - 84) < 32] = 0.45
IMAGE[(abs(X - 98) < 17) & (abs(Y - 26) < 12) & ~((abs(X - 98) < 11) & (abs(Y - 26) < 6))] = 1.0
IMAGE[(abs(Y - 108) < 5) & (abs(X - 36) < 24)] = 0.6


def step(v):
    """One step along the last axis: the averages, then the details."""
    k = np.arange(v.shape[-1] // 2)
    low = sum(H[n] * v[..., (2 * k + n) % v.shape[-1]] for n in range(4))
    high = sum(G[n + 2] * v[..., (2 * k + n) % v.shape[-1]] for n in range(-2, 2))
    return np.concatenate([low, high], axis=-1)


T = IMAGE.copy()
for size in (N, N // 2):
    T[:size, :size] = step(step(T[:size, :size]).T).T
assert abs((T ** 2).sum() - (IMAGE ** 2).sum()) < 1e-9
Q = N // 4
DETAIL = abs(T)
DETAIL[:Q, :Q] = 0
BIG = DETAIL.max()
assert (DETAIL < BIG / 100).sum() - Q * Q > 0.85 * (N * N - Q * Q)
SHOWN = np.minimum(DETAIL / BIG * 1.6, 1)
SHOWN[:Q, :Q] = T[:Q, :Q] / 4

ALT = ("Left: a square image with a dark disc, a grey tilted square, a black frame and a grey bar on a light ground. "
       "Right: a square of the same size, mostly white. A small copy of the image stands in the top left corner. "
       "Around it, at two sizes, only the borders of the shapes show, as thin dark lines.")


def draw(c, z):
    """The array as pixels, in ten shades. Runs of equal pixels are one rectangle, and each shade is one path."""
    level = np.clip(np.round(z * 10).astype(int), 0, 10)
    for q in range(1, 11):
        rects, rows = [], {}
        for i in range(N + 1):
            now = {}
            if i < N:
                on = np.flatnonzero(np.diff(np.concatenate([[0], level[i] == q, [0]])))
                for a, b in zip(on[::2], on[1::2], strict=True):
                    now[(a, b)] = rows.pop((a, b), i)
            rects += [(a, b, top, i) for (a, b), top in rows.items()]
            rows = now
        for m in range(0, len(rects), 200):
            part = [[(a, N - t), (b, N - t), (b, N - i), (a, N - i)] for a, b, t, i in rects[m:m + 200]]
            c.path([p for r in part for p in (*r, r[0], part[0][0])], color=None, closed=True, layer=1,
                   fill=tint("ink", 1 - 0.09 * q))
    c.path([(0, 0), (N, 0), (N, N), (0, N)], closed=True, color="ink", width=0.5)


@figure("c6-wvlt-image", size=(FULL * 0.95, 2.7), panels=2, alt=ALT)
def image(a, b):
    draw(a, IMAGE)
    draw(b, SHOWN)
    for s in (N, N // 2):
        b.segment((s / 2, N), (s / 2, N - s), color="muted", width=0.5)
        b.segment((0, N - s / 2), (s, N - s / 2), color="muted", width=0.5)
