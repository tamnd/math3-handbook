"""C6, Chapter 8, fig:imgp-back-projection. A phantom of seven ellipses, its projections and three reconstructions.

The projections are computed by a formula at the angles pi k/M and at the 129 points s = l/64. The program filters them
and adds them with linear interpolation, as alg:imgp-back-projection, on 64 by 64 points of the square [-1, 1]^2. It
checks the root mean square errors 0.393, 0.112 and 0.063 for M = 8, 32 and 180.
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
N, D = 64, 1 / 64
X = (np.arange(N) - (N - 1) / 2) / 32 * np.ones((N, 1))
Y = -X.T


def value(x, y):
    s = np.zeros_like(x)
    for cx, cy, a, b, turn, v in ELLIPSES:
        c, d = math.cos(turn), math.sin(turn)
        s += v * (((c * (x - cx) + d * (y - cy)) / a) ** 2 + ((-d * (x - cx) + c * (y - cy)) / b) ** 2 <= 1)
    return s


def project(phi, s):
    p = np.zeros_like(s)
    for cx, cy, a, b, turn, v in ELLIPSES:
        w = (a * math.cos(phi - turn)) ** 2 + (b * math.sin(phi - turn)) ** 2
        r = s - cx * math.cos(phi) - cy * math.sin(phi)
        p += 2 * v * a * b * np.sqrt(np.maximum(0, w - r * r)) / w
    return p


L = np.arange(-64, 65)
K = np.arange(-128, 129)
KERNEL = np.where(K % 2 == 1, -1 / (math.pi ** 2 * np.maximum(1, K * K) * D), 0.0)
KERNEL[128] = 1 / (4 * D)


def reconstruct(angles):
    s = np.zeros((N, N))
    for k in range(angles):
        phi = math.pi * k / angles
        q = np.convolve(project(phi, L * D), KERNEL)[128:257]
        s += np.interp((X * math.cos(phi) + Y * math.sin(phi)) / D, L, q, left=0, right=0)
    return s * math.pi / angles


F = value(X, Y)
SHOWN = [reconstruct(m) for m in (8, 32, 180)]
assert [round(float(((g - F) ** 2).mean() ** 0.5), 3) for g in SHOWN] == [0.393, 0.112, 0.063]
SINOGRAM = np.array([project(math.pi * k / 64, (np.arange(64) - 31.5) / 32) for k in range(64)])

ALT = ("Five square pictures. The first is a section of a head in simple form: a bright oval ring that holds a gray "
       "ground with two dark tilted ovals and three light spots. The second shows a light band with curved stripes. In "
       "the third the shapes are half hidden by bright streaks in eight directions. In the fourth they are clear, with "
       "fine specks. The fifth looks like the first, with slightly lighter corners outside the ring.")


@figure("c6-imgp-back-projection", size=(FULL, 1.3), panels=5, alt=ALT)
def back_projection(a, b, c, d, e):
    draw(a, F)
    draw(b, SINOGRAM / SINOGRAM.max(), shades=8)
    for p, z in zip((c, d, e), SHOWN, strict=True):
        draw(p, z, shades=8)
