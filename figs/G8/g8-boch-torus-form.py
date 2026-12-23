"""G8, Chapter 12, fig:boch-torus-form.

(a) The torus of @ex:hori-bump: the graph of h = (1/2) sin^2(pi x) sin^2(pi y) over the unit square with opposite sides glued. (b) The level
lines of x (dashed) and of x + f at the multiples of 1/10, where eta = dx + df is the harmonic form in the class of dx.

The program repeats @alg:boch-harmonic of examples/G8/bochner on a grid of 64 x 64 nodes, with the mean over the four pairs of edges at
each node. It checks the squares of the norms 1.06471 of dx, and 1.00117 (32 x 32) and 1.00030 (64 x 64) of eta, and that f is odd in x.
"""

import math

import numpy as np

from g8bochkit import conjugate, grid_triangles, levels, thin
from g8lcckit import Scene, grid
from mhb.figlib import FULL, figure


def height(x, y):
    return 0.5 * np.sin(np.pi * x) ** 2 * np.sin(np.pi * y) ** 2


def solve(n):
    x, y = np.meshgrid(np.arange(n) / n, np.arange(n) / n, indexing="ij")
    hx = np.pi * np.sin(np.pi * x) * np.cos(np.pi * x) * np.sin(np.pi * y) ** 2
    hy = np.pi * np.sin(np.pi * x) ** 2 * np.sin(np.pi * y) * np.cos(np.pi * y)
    r = np.sqrt(1 + hx ** 2 + hy ** 2)
    A, B, C = (1 + hy ** 2) / r, -hx * hy / r, (1 + hx ** 2) / r

    def back(a, axis):
        return np.roll(a, 1, axis=axis)

    def d(f):
        return n * (np.roll(f, -1, axis=0) - f), n * (np.roll(f, -1, axis=1) - f)

    def flux(p, q):
        u = (A + np.roll(A, -1, axis=0)) / 2 * p
        v = (C + np.roll(C, -1, axis=1)) / 2 * q
        s, t = B / 4 * (q + back(q, 1)), B / 4 * (p + back(p, 0))
        return u + s + np.roll(s, -1, axis=0), v + t + np.roll(t, -1, axis=1)

    def delta(p, q):
        u, v = flux(p, q)
        return n * (back(u, 0) - u + back(v, 1) - v)

    def square(p, q):
        u, v = flux(p, q)
        return float((u * p + v * q).mean())

    one, zero = np.ones((n, n)), np.zeros((n, n))
    f, _ = conjugate(lambda z: delta(*d(z.reshape(n, n))).ravel(), -delta(one, zero).ravel(), 1e-10)
    f = f.reshape(n, n)
    p, q = d(f)
    return f - f[0].mean(), square(one, zero), square(one + p, q)


for n, want in ((32, 1.00117), (64, 1.00030)):
    F, dx, eta = solve(n)
    assert abs(dx - 1.06471) < 5e-6 and abs(eta - want) < 5e-6
assert np.abs(F + np.roll(F[::-1], 1, axis=0)).max() < 1e-8 and np.abs(F[0]).max() < 1e-8
print("largest |f|", round(float(np.abs(F).max()), 4))
ALT = ("Two panels. On the left a square sheet with a round bump in the middle. On the right nine dashed vertical lines and nine full lines. "
       "These start and end near the dashed lines, and all but the middle one bend away from the middle.")


@figure("g8-boch-torus-form", size=(FULL, 2.4), panels=2, ratios=(1.4, 1.0), share=False, view=(-62, 28), alt=ALT)
def picture(a, b):
    s = Scene(a)
    s.surface(grid(lambda x, y: np.array([x, y, height(x, y)]), 0, 1, 0, 1, 28, 28), color="light", width=0.08, k=(0.25, 0.92))
    s.draw()
    b.camera = None
    n = len(F)
    G = np.array([(i / n, j / n) for i in range(n + 1) for j in range(n + 1)])
    V = np.array([i / n + F[i % n, j % n] for i in range(n + 1) for j in range(n + 1)])
    for k in range(1, 10):
        b.path([(k / 10, 0), (k / 10, 1)], color="muted", width=0.6, dash="dashed")
        for line in levels(G, grid_triangles(n, n), V, k / 10 + 1e-9):
            b.path(thin(line, 0.03), color="accent", width=1.1)
    b.path([(0, 0), (1, 0), (1, 1), (0, 1)], closed=True, color="ink", width=0.8)
