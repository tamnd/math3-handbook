"""C6, Chapter 8, fig:imgp-total-variation. A step image with noise after a Gaussian filter and after total
variation denoising.

The picture has 64 by 64 pixels: a disc of radius 20 with the value 1, a corner with the value 0.5 and the ground 0. The
noise has the standard deviation 0.2 (seed 3). The program checks the root mean square errors: 0.1007 after the
Gaussian filter of width 0.8, the best of the widths 0.6, 0.8, ..., 2, and 0.0438 after 300 steps of
alg:imgp-chambolle with lambda = 0.2. The total variation is 163.0 for the clean picture, 1510 with noise and 163.6
after the denoising.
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


N, LAMBDA = 64, 0.2
Y, X = np.mgrid[0:N, 0:N]
CLEAN = np.where(np.hypot(X - 31.5, Y - 31.5) <= 20, 1.0, np.where((Y > 48) & (X > 40), 0.5, 0.0))
F = CLEAN + 0.2 * normal(3, N * N).reshape(N, N)


def diff(u):
    return np.diff(u, axis=1, append=u[:, -1:]), np.diff(u, axis=0, append=u[-1:])


def primal(x, y):
    v = np.zeros((N, N))
    v[:, :-1] -= x[:, :-1]
    v[:, 1:] += x[:, :-1]
    v[:-1] -= y[:-1]
    v[1:] += y[:-1]
    return F - LAMBDA * v


def denoise(steps):
    p = q = np.zeros((2, N, N))
    t = 1.0
    for _ in range(steps):
        z = q + np.array(diff(primal(*q))) / (8 * LAMBDA)
        z = z / np.maximum(1, np.hypot(*z))
        after = (1 + math.sqrt(1 + 4 * t * t)) / 2
        p, q, t = z, z + (t - 1) / after * (z - p), after
    return primal(*p)


def rms(g):
    return float(((g - CLEAN) ** 2).mean() ** 0.5)


def variation(u):
    return float(np.hypot(*diff(u)).sum())


BLUR, U = smooth(F, 0.8), denoise(300)
assert round(rms(BLUR), 4) == 0.1007 and round(rms(U), 4) == 0.0438
assert min((0.6, 0.8, 1, 1.2, 1.4, 1.6, 1.8, 2), key=lambda s: rms(smooth(F, s))) == 0.8
assert [round(variation(u), 1) for u in (CLEAN, F, U)] == [163.0, 1510.2, 163.6]

ALT = ("Three square pictures of a white disc and a gray corner on a black ground. In the first, noise covers "
       "everything. In the second the noise is weaker and the borders are blurred. In the third the disc, the corner "
       "and the ground are nearly even, and the borders are sharp.")


@figure("c6-imgp-total-variation", size=(FULL * 0.9, 1.9), panels=3, alt=ALT)
def variation_figure(a, b, c):
    for p, z in ((a, F), (b, BLUR), (c, U)):
        draw(p, 0.15 + 0.7 * z, shades=5)
