"""C6, Chapter 10, fig:cpsr-scan. A phantom, 16 lines of its transform, and two pictures from these data.

The phantom has 128 by 128 values. The mask keeps the frequencies next to 16 lines through 0, 2049 of 16384. The
picture of least total variation comes from 1500 steps of the method of multipliers with rho = 30. The program checks
the relative errors 0.376 and 0.018, the 1004 points with a jump, and that 17 lines (2289 frequencies, error 0.356
with 0 for the others) give the phantom back with an error below 10^-11.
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


ELLIPSES = [(0, 0, 0.7, 0.9, 0, 1), (0, 0, 0.64, 0.84, 0, -0.6), (-0.25, 0.1, 0.16, 0.36, 0.3, -0.2),
            (0.26, 0.1, 0.12, 0.3, -0.3, -0.2), (0, 0.5, 0.16, 0.12, 0, 0.3), (0, -0.45, 0.06, 0.06, 0, 0.4),
            (-0.2, -0.6, 0.04, 0.07, 0, 0.4)]
N = 128
X = (np.arange(N) - (N - 1) / 2) * 2 / N * np.ones((N, 1))
Y = -X.T


def value(x, y):
    s = np.zeros_like(x)
    for cx, cy, a, b, turn, v in ELLIPSES:
        c, d = math.cos(turn), math.sin(turn)
        s += v * (((c * (x - cx) + d * (y - cy)) / a) ** 2 + ((-d * (x - cx) + c * (y - cy)) / b) ** 2 <= 1)
    return s


def lines(count):
    mask = np.zeros((N, N), bool)
    for l in range(count):
        t = math.pi * l / count
        for r in np.arange(-N / 2 + 1, N / 2 - 0.5, 0.5):
            i, j = round(r * math.sin(t)), round(r * math.cos(t))
            mask[i % N, j % N] = mask[-i % N, -j % N] = True
    return mask


def least_variation(data, mask, steps, rho):
    w = np.exp(2j * np.pi * np.arange(N) / N) - 1
    dx, dy = w[None, :] * np.ones((N, 1)), w[:, None] * np.ones((1, N))
    size = abs(dx) ** 2 + abs(dy) ** 2
    size[0, 0] = 1
    px = py = qx = qy = np.zeros((N, N))
    for _ in range(steps):
        free = (dx.conj() * np.fft.fft2(px - qx) + dy.conj() * np.fft.fft2(py - qy)) / size
        u = np.where(mask, data, free)
        ax, ay = np.fft.ifft2(dx * u).real + qx, np.fft.ifft2(dy * u).real + qy
        s = np.maximum(0, 1 - 1 / (rho * np.maximum(np.hypot(ax, ay), 1e-12)))
        px, py = s * ax, s * ay
        qx, qy = ax - px, ay - py
    return np.fft.ifft2(u).real


def error(g):
    return float(np.linalg.norm(g - F) / np.linalg.norm(F))


def scan(count):
    mask = lines(count)
    data = np.where(mask, np.fft.fft2(F), 0)
    return mask, np.fft.ifft2(data).real, least_variation(data, mask, 1500, 30)


F = value(X, Y)
assert int((np.hypot(np.roll(F, -1, 1) - F, np.roll(F, -1, 0) - F) > 1e-9).sum()) == 1004
MASK, ZERO, LEAST = scan(16)
assert int(MASK.sum()) == 2049 and round(error(ZERO), 3) == 0.376 and round(error(LEAST), 3) == 0.018
MORE = scan(17)
assert int(MORE[0].sum()) == 2289 and round(error(MORE[1]), 3) == 0.356 and error(MORE[2]) < 1e-11

ALT = ("Four square pictures. The first is a section of a head in simple form, with a bright ring, two dark tilted "
       "ovals and three light spots. The second has 16 thin black lines through the middle on white. The third shows "
       "the head with strong streaks across all parts. The fourth looks like the first.")


@figure("c6-cpsr-scan", size=(FULL, 1.55), panels=4, alt=ALT)
def draw_scan(a, b, c, d):
    draw(a, F, shades=8)
    draw(b, 1.0 - np.fft.fftshift(MASK), shades=1)
    draw(c, ZERO, shades=6)
    draw(d, LEAST, shades=8)
