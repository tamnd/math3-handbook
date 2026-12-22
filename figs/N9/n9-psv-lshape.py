"""N9, Chapter 7, fig:psv-lshape. The error of the smallest five-point eigenvalue for three regions.

The matrix acts on the grid points inside the region. Its smallest eigenvalue comes from inverse iteration, each step
solved by conjugate gradients. The program asserts the values of the table in the text. For the unit square it checks the
exact value 8 h^{-2} sin^2(pi h/2). The exact eigenvalue 9.63972 of the L-shaped region is a value from the literature.
"""

import math

import numpy as np

from mhb.figlib import FULL, figure

STEPS = (10, 20, 40, 80)


def smallest(inside, h):
    def apply(u):
        v = np.zeros_like(u)
        v[1:-1, 1:-1] = 4 * u[1:-1, 1:-1] - u[2:, 1:-1] - u[:-2, 1:-1] - u[1:-1, 2:] - u[1:-1, :-2]
        return np.where(inside, v, 0) / h ** 2

    def solve(b):
        x, r = np.zeros_like(b), b.copy()
        p, s = r.copy(), (r * r).sum()
        stop = 1e-16 * s
        while s > stop:
            q = apply(p)
            t = s / (p * q).sum()
            x, r = x + t * p, r - t * q
            s, old = (r * r).sum(), s
            p = r + s / old * p
        return x

    u = inside.astype(float)
    for _ in range(12):
        u = solve(u)
        u /= math.sqrt((u * u).sum())
    return (u * apply(u)).sum()


def square(n):
    return 8 * n * n * math.sin(math.pi / (2 * n)) ** 2


def lshape(n):
    i, j = np.meshgrid(np.arange(2 * n + 1), np.arange(2 * n + 1), indexing="ij")
    return smallest((i > 0) & (j > 0) & (i < 2 * n) & (j < 2 * n) & ~((i >= n) & (j >= n)), 1 / n)


def disc(n):
    i, j = np.meshgrid(np.arange(-n, n + 1), np.arange(-n, n + 1), indexing="ij")
    return smallest(i * i + j * j < n * n, 1 / n)


i, j = np.meshgrid(np.arange(11), np.arange(11), indexing="ij")
assert abs(smallest((i > 0) & (j > 0) & (i < 10) & (j < 10), 0.1) - square(10)) < 1e-9
L = [lshape(n) for n in STEPS]
D = [disc(n) for n in STEPS]
assert [f"{v:.4f}" for v in L] == ["9.6883", "9.6670", "9.6525", "9.6453"]
assert [f"{v:.4f}" for v in D] == ["5.5096", "5.6183", "5.6902", "5.7404"]

CURVES = (([square(n) for n in STEPS], 2 * math.pi ** 2, "series1", 2, -0.13, 0),
          (L, 9.63972, "series2", 4 / 3, 0.13, 1),
          (D, 5.783186, "series3", 1, 0.13, 0))
ALT = ("Logarithmic scales, the step from 1/80 to 1/10 and the error from 0.001 to 1. Three rising rows of four dots. The "
       "row of the disc is highest and has about the slope 1, the row of the square is the steepest with the slope 2, "
       "and the row of the L-shaped region is lowest at 1/10 and has nearly the slope 4/3 for small steps.")


@figure("n9-psv-lshape", size=(FULL * 0.8, 2.4), aspect="auto", alt=ALT)
def draw(c):
    lg = math.log10
    x0, x1, y0, y1 = lg(1 / 95), lg(1 / 8.6), -3, 0
    c.path([(x0, y0), (x1, y0)], color="ink", width=0.6, layer=1)
    c.path([(x0, y0), (x0, y1)], color="ink", width=0.6, layer=1)
    for n in STEPS:
        c.tick((lg(1 / n), y0), (0, 1))
        c.label((lg(1 / n), y0), rf"\frac{{1}}{{{n}}}", pos="below", size="footnotesize", gap=3)
    c.label((x1, y0), "h", pos="right", gap=4)
    for e in range(-3, 1):
        c.tick((x0, e), (1, 0))
        c.label((x0, e), "1" if e == 0 else rf"10^{{{e}}}", pos="left", size="footnotesize", gap=4)
    for vals, exact, col, slope, d, first in CURVES:
        pts = [(lg(1 / n), lg(abs(v - exact))) for n, v in zip(STEPS, vals)]
        c.path(pts, color=col, width=1.0)
        for p in pts:
            c.point(p, color=col, r=2.0)
        (a, b), end = pts[-1], pts[first][0]
        c.path([(a, b + d), (end, b + d + slope * (end - a))], color=col, width=0.7, dash="dashed")
