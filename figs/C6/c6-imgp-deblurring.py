"""C6, Chapter 8, fig:imgp-deblurring. A blurred picture, divided plainly and restored by the filter of Wiener.

The test picture of 64 by 64 pixels has values from 0 to 1. The blur is the mean of 7 pixels of a row, with indices that
wrap around, and the noise has the standard deviation 0.01 (seed 2). The filter uses the spectrum of the covariance
v 0.95^(|k|+|l|), where v is the variance of the picture. The program checks the smallest size of the response of the
blur, 0.0164, and the root mean square errors: 0.1196 for the blurred picture, 0.1961 after the division, and 0.0704
after the filter.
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


def scene(n):
    """The test picture of examples/C6/imaging: a ramp, a disc, a bar and a grating, with values from 0 to 255."""
    y, x = (np.mgrid[0:n, 0:n] + 0.5) / n
    v = 60 + 100 * x
    v = np.where(np.hypot(x - 0.32, y - 0.36) <= 0.2, 220 - 60 * y, v)
    v = np.where((x >= 0.68) & (x <= 0.76) & (y >= 0.1) & (y <= 0.6), 30, v)
    wave = 128 + 90 * np.sin(2 * math.pi * (4 * x + 14 * x * x))
    v = np.where((y >= 0.72) & (y <= 0.92) & (x >= 0.1) & (x <= 0.9), wave, v)
    return np.floor(v + 0.5)


N, S = 64, 0.01
F = scene(N) / 255
M, V = F.mean(), F.var()
H = np.fft.fft(np.where(np.minimum(np.arange(N), N - np.arange(N)) <= 3, 1 / 7, 0))
G = np.fft.ifft(np.fft.fft(F) * H).real + S * normal(2, N * N).reshape(N, N)
LINE = (1 - 0.95 ** 2) / (1 - 1.9 * np.cos(2 * math.pi * np.arange(N) / N) + 0.95 ** 2)
SF = V * np.outer(LINE, LINE)
PLAIN = np.fft.ifft(np.fft.fft(G) / H).real
WIENER = M + np.fft.ifft2(np.fft.fft2(G - M) * H.conj() * SF / (abs(H) ** 2 * SF + S * S)).real


def rms(g):
    return float(((g - F) ** 2).mean() ** 0.5)


assert round(float(abs(H).min()), 4) == 0.0164
assert [round(rms(g), 4) for g in (G, PLAIN, WIENER)] == [0.1196, 0.1961, 0.0704]

ALT = ("Four square pictures. First the test picture: a light disc, a dark bar and a band of waves on a gray ground. "
       "Second the same picture, blurred along the rows, with the waves nearly gone. In the third strong noise covers "
       "everything, and the shapes are just visible. In the fourth the noise is gone and the bar is dark again, with "
       "soft edges and faint vertical shadows.")


@figure("c6-imgp-deblurring", size=(FULL, 1.6), panels=4, alt=ALT)
def deblurring(a, b, c, d):
    for p, z in ((a, F), (b, G), (c, PLAIN), (d, WIENER)):
        draw(p, z, shades=7)
