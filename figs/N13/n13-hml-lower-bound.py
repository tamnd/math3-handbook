"""N13, Chapter 6, fig:hml-lower-bound. Lower bounds of the norm in L^4 of the partial sums over a square and a disc.

The program is alg:hml-lower-bound with p = 4 and 20 steps, on the torus with (16N)^2 points and the band |k_i| <= 4N - 1.
The first three values for each shape are the numbers of the Go tests.
"""

import numpy as np

from mhb.figlib import FULL, figure

P, Q = 4.0, 4.0 / 3


def norm(x, p):
    return np.mean(np.abs(x) ** p) ** (1 / p)


def dual(y, p):
    a = np.abs(y)
    a = np.where(a == 0, 1, a)
    u = y * a ** (p - 2)
    return u / norm(u, p / (p - 1))


def bound(n, disc, steps=20):
    size, band = 16 * n, 4 * n - 1
    k = (np.arange(size) + size // 2) % size - size // 2
    a, b = np.meshgrid(k, k, indexing="ij")
    mask = a * a + b * b <= n * n if disc else (abs(a) <= n) & (abs(b) <= n)

    def apply(m, x):
        return np.fft.ifft2(m * np.fft.fft2(x))

    line = np.where(k >= 0, 1, -0.5) * np.abs(np.sin(np.pi * (k + 0.5) / size)) ** (-1 / P)
    x = np.outer(line, line).astype(complex)
    y, last = apply(mask, x / norm(x, P)), 0
    for _ in range(steps):
        assert norm(y, P) >= last - 1e-12
        last = norm(y, P)
        x = dual(apply(mask, dual(y, P)), Q)
        y = apply(mask, x)
    z = apply((abs(a) <= band) & (abs(b) <= band), x)
    return norm(apply(mask, z), P) / norm(z, P)


NS = (2, 4, 8, 16, 32)
SQUARE = [bound(n, False) for n in NS]
DISC = [bound(n, True) for n in NS]
print([round(v, 4) for v in SQUARE], [round(v, 4) for v in DISC])
assert [round(v, 4) for v in SQUARE[:3]] == [1.2009, 1.3062, 1.3889]
assert [round(v, 4) for v in DISC[:3]] == [1.1971, 1.3336, 1.4790]
assert max(SQUARE) < 1 / np.tan(np.pi / 8) ** 2

ALT = ("Two lists of five points over the values 2, 4, 8, 16 and 32 of N on a logarithmic scale. Both rise from 1.2. The "
       "points of the disc lie nearly on a line, and those of the square bend down below it.")


@figure("n13-hml-lower-bound", size=(FULL * 0.7, 2.3), aspect="auto", alt=ALT)
def lower_bound(c):
    c.axes(0.5, 5.3, 1, 1.85, xlabel="N", ylabel="", xticks=[1, 2, 3, 4, 5], xticklabels=[str(n) for n in NS],
           yticks=[1, 1.2, 1.4, 1.6, 1.8], origin=(0.5, 1.0), over=0.08, zero="")
    for values, color, name, pos in ((DISC, "series1", "disc", "above left"), (SQUARE, "series2", "square", "below right")):
        pts = list(zip(range(1, 6), values))
        c.curve(pts, color=color, width=0.9, dash="solid" if color == "series1" else "dashed")
        for p in pts:
            c.point(p, color=color, r=1.9)
        c.label(pts[3], name, pos=pos, color=color, math=False, gap=4)
