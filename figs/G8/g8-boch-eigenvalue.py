"""G8, Chapter 12, fig:boch-eigenvalue.

First eigenfunctions on the spheroids with the half axes 1, 1, c for c = 0.5, 1, 2. The first eigenvalues 2.5751050, 2 and 0.7287949
come from examples/G8/bochner. For c = 0.5 and 1 the function is u(t) cos(theta), and for c = 2 it is u(t), where t is the variable
with dt = (W/A) ds, A = sin s, W = sqrt(cos^2 s + c^2 sin^2 s), and u'' = (m^2 - lambda A^2) u. The program solves this equation by the
method of Runge and Kutta with the step 0.01 and checks that u stays bounded at the second pole, and that u = sin s, the function x,
for c = 1. The level lines have the heights 0 (thick), 1/4, 1/2, 3/4 of the maximum and their negatives.
"""

import math

import numpy as np

from g8bochkit import grid_triangles, levels, on_surface, thin
from g8lcckit import Scene, grid
from mhb.figlib import FULL, figure

H = 0.01


def profile(c, m, lam):
    """Arrays s and u from pole to pole, with the largest |u| equal to 1."""
    def rate(y):
        s, u, v = y
        a = math.sin(s)
        return np.array([a / math.hypot(math.cos(s), c * a), v, (m * m - lam * a * a) * u])

    y, out = np.array([1e-4, 1.0, float(m)]), []
    while y[0] < math.pi - 1e-4:
        out.append(y)
        k1 = rate(y)
        k2 = rate(y + H / 2 * k1)
        k3 = rate(y + H / 2 * k2)
        y = y + H / 6 * (k1 + 2 * k2 + 2 * k3 + rate(y + H * k3))
    out = np.array(out)
    s, u, v = out.T
    top = np.abs(u).max()
    assert abs(v[-1] + m * u[-1]) < 2e-3 * top
    return s, u / top


CASES = [(0.5, 1, 2.5751050, "2.5751"), (1.0, 1, 2.0, "2"), (2.0, 0, 0.7287949, "0.7288")]
DATA = []
for c, m, lam, text in CASES:
    s, u = profile(c, m, lam)
    if m == 0:
        u = u / u[0]
        assert abs(u[-1] + 1) < 2e-3
    if c == 1:
        assert np.abs(u - np.sin(s)).max() < 1e-4
    DATA.append((c, m, s, u, text))
ALT = ("Three spheroids, a flat one, a round one and a long one, with level lines. On the first two the lines are closed curves around two "
       "opposite points of the equator. On the long one they are horizontal circles.")


def scene(ax, c, m, s, u, text):
    def x(phi, t):
        return np.array([math.sin(phi) * math.cos(t), math.sin(phi) * math.sin(t), c * math.cos(phi)])

    def f(phi, t):
        return float(np.interp(phi, s, u)) * (math.cos(t - 0.45) if m else 1)

    sc = Scene(ax)
    na, nb = 24, 44
    fa = [[f((i + 0.5) * math.pi / na, (j + 0.5) * 2 * math.pi / nb) for j in range(nb)] for i in range(na)]
    sc.surface(grid(x, 0, math.pi, 0, 2 * math.pi, na, nb), width=0.05, k=(0.5, 0.92),
               colors=lambda i, j: "series1" if fa[i][j] > 0 else "series2")
    # a finer grid for the lines
    M, N = 72, 144
    ps, ts = np.linspace(1e-3, math.pi - 1e-3, M + 1), np.linspace(0, 2 * math.pi, N + 1) + 0.0123
    P = np.array([x(p, t) for p in ps for t in ts])
    F = np.array([f(p, t) for p in ps for t in ts])
    for k in range(-3, 4):
        for line in levels(P, grid_triangles(M, N), F, k / 4 if k else 1e-6):
            on_surface(sc, thin(line, 0.06), lambda p: p / np.array([1, 1, c * c]), color="ink", width=1.4 if k == 0 else 0.6)
    sc.draw()
    ax.caption = f"$c = {c:g}$: ${text}$"


@figure("g8-boch-eigenvalue", size=(FULL, 2.6), panels=3, share=True, view=(-20, 18), alt=ALT)
def picture(*axes):
    for ax, d in zip(axes, DATA):
        scene(ax, *d)
