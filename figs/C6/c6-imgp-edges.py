"""C6, Chapter 8, fig:imgp-edges. The steps of Canny's detector on a disc of radius 20 with noise.

The picture has 64 by 64 pixels, the disc has the value 1, and the noise has the standard deviation 0.2 (seed 1 of the
generator of examples/C6/imaging). The width is 2 and the thresholds are 0.05 and 0.1. The program checks that all 149
edge pixels lie less than 0.8 from the circle, and that the largest gap between the angles of two neighbors is below 5
degrees.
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


def normal(seed, count):
    """Normal numbers from the splitmix64 generator of examples/C6/imaging."""
    mask, out = 2 ** 64 - 1, []

    def uniform():
        nonlocal seed
        seed = (seed + 0x9E3779B97F4A7C15) & mask
        z = seed
        z = (z ^ z >> 30) * 0xBF58476D1CE4E5B9 & mask
        z = (z ^ z >> 27) * 0x94D049BB133111EB & mask
        return ((z ^ z >> 31) >> 11) / 2 ** 53

    for _ in range(count):
        u = 1 - uniform()
        out.append(math.sqrt(-2 * math.log(u)) * math.cos(2 * math.pi * uniform()))
    return np.array(out)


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


N, R, LOW, HIGH = 64, 20, 0.05, 0.1
Y, X = np.mgrid[0:N, 0:N] - (N - 1) / 2
F = (np.hypot(X, Y) <= R) + 0.2 * normal(1, N * N).reshape(N, N)
U = np.pad(smooth(F, 2), 1, mode="edge")
DX, DY = (U[1:-1, 2:] - U[1:-1, :-2]) / 2, (U[2:, 1:-1] - U[:-2, 1:-1]) / 2
SIZE = np.hypot(DX, DY)
Z = np.pad(SIZE, 1, mode="edge")
T = np.round(np.arctan2(DY, DX) * 4 / math.pi) * math.pi / 4
A, B = np.round(np.sin(T)).astype(int), np.round(np.cos(T)).astype(int)
I, J = np.mgrid[1:N + 1, 1:N + 1]
RIDGE = (SIZE > Z[I + A, J + B]) & (SIZE >= Z[I - A, J - B])
WEAK = RIDGE & (SIZE >= LOW)
EDGE, TODO = np.zeros((N, N), bool), list(zip(*np.nonzero(WEAK & (SIZE >= HIGH)), strict=True))
while TODO:
    i, j = TODO.pop()
    if 0 <= i < N and 0 <= j < N and WEAK[i, j] and not EDGE[i, j]:
        EDGE[i, j] = True
        TODO += [(i + a, j + b) for a in (-1, 0, 1) for b in (-1, 0, 1)]
AWAY = np.hypot(X, Y)[EDGE] - R
TURN = np.sort(np.degrees(np.arctan2(Y, X)[EDGE]))
assert EDGE.sum() == 149 and abs(AWAY).max() < 0.8
assert max(np.diff(TURN).max(), TURN[0] + 360 - TURN[-1]) < 5

ALT = ("Four square pictures. First a light disc on a dark ground, both full of noise. Second the size of the "
       "gradient: a bright ring on a dark ground with faint spots. Third thin lines: the ring, one pixel wide, and "
       "many short pieces elsewhere. Fourth only the ring is left, a closed curve that follows the circle.")


@figure("c6-imgp-edges", size=(FULL, 1.6), panels=4, alt=ALT)
def edges(a, b, c, d):
    draw(a, 0.15 + 0.7 * F, shades=5)
    draw(b, SIZE / SIZE.max(), shades=8)
    draw(c, 1.0 - RIDGE)
    draw(d, 1.0 - EDGE)
