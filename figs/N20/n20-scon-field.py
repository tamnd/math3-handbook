"""N20, Chapter 12, fig:scon-field. The field of the Simons cone for k = 3 in the quarter plane, with the size of its divergence.

The program compares the formula for the divergence with (uv)^(-3) times central differences of (uv)^3 xi, and checks its sign. The
shading is darkest where the size is 3 or more.
"""

import math

import numpy as np

from mhb.figlib import FULL, figure, tint

K, TOP, N = 3, 1.6, 26


def xi(u, v):
    w = np.hypot(u ** 3, v ** 3)
    return u ** 3 / w, -(v ** 3) / w


def div(u, v):
    s, p = u * u + v * v, u * u * v * v
    return (u * u - v * v) * s * (K * s * s - 3 * (K + 1) * p) / (u ** 6 + v ** 6) ** 1.5


rng = np.random.default_rng(12)
U, V = rng.uniform(0.2, 1.6, (2, 4000))
H = 1e-5
num = ((((U + H) * V) ** K * xi(U + H, V)[0] - ((U - H) * V) ** K * xi(U - H, V)[0])
       + ((U * (V + H)) ** K * xi(U, V + H)[1] - (U * (V - H)) ** K * xi(U, V - H)[1])) / (2 * H * (U * V) ** K)
assert np.abs(num - div(U, V)).max() < 1e-4
assert (div(U, V) * (U - V) >= -1e-12).all() and abs(div(2.0, 1.0) - 0.7728) < 5e-5
ALT = ("A quarter plane with the diagonal from the origin. Small arrows of the same length point to the right near the horizontal axis, "
       "down near the vertical axis, and at a right angle to the diagonal on the diagonal, from the upper region E to the lower one. "
       "The lower region has one color, the upper one another, and both are palest near the diagonal and darkest near the origin.")


@figure("n20-scon-field", size=(FULL * 0.7, 3.4), alt=ALT)
def draw(a):
    h = TOP / N
    for i in range(N):
        for j in range(N):
            if i == j:
                continue
            d = div((i + 0.5) * h, (j + 0.5) * h)
            k = 1 - 0.6 * min(1.0, abs(d) / 3) ** 0.7
            if k < 0.985:
                p = [(i * h, j * h), ((i + 1) * h, j * h), ((i + 1) * h, (j + 1) * h), (i * h, (j + 1) * h)]
                a.path(p, closed=True, color=None, width=0, fill=tint("series1" if d > 0 else "series2", round(k, 2)), layer=0)
    a.axes(0, TOP, 0, TOP, xlabel=r"|x|", ylabel=r"|y|", xticks=(1,), yticks=(1,), over=0.12)
    a.segment((0, 0), (TOP, TOP), color="ink", width=1.3)
    g = np.linspace(0.12, 1.48, 7)
    for u in g:
        for v in g:
            x, y = xi(u, v)
            a.vector((u - 0.07 * x, v - 0.07 * y), (0.14 * x, 0.14 * y), color="ink", width=0.7)
    a.label((0.46, 1.25), "E", pos="center", halo=True)
    a.label((1.24, 0.46), "+", pos="center", halo=True, color="series1")
    a.label((0.46, 1.03), "-", pos="center", halo=True, color="series2")
