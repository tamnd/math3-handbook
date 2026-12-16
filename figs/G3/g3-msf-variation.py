"""G3, Chapter 11, fig:msf-variation.

A piece x(D) of the saddle z = (u^2 - v^2)/4 over the square D = [-1, 1]^2 and the surface x^t = x + t phi N of a
normal variation (def:msf-normal-variation) with phi(u, v) = (1 - u^2)(1 - v^2) and t = 0.6, with arrows t phi N at
some points. The surface x^t is drawn as a grid of curves so that x(D) shows below it.

The method: N is the unit normal x_u x x_v / |x_u x x_v| by central differences. The program checks that x^t = x on
the boundary of D, that each arrow is normal to x_u and x_v, and that its length is t phi.
"""

import numpy as np

from g3kit import Scene, grid, partials, unit_normal
from mhb.figlib import figure

T = 0.6


def x(u, v):
    return np.array([u, v, (u * u - v * v) / 4])


def phi(u, v):
    return (1 - u * u) * (1 - v * v)


def xt(u, v):
    return x(u, v) + T * phi(u, v) * unit_normal(x, u, v)


for s in np.linspace(-1, 1, 9):
    for u, v in ((s, -1), (s, 1), (-1, s), (1, s)):
        assert np.linalg.norm(xt(u, v) - x(u, v)) < 1e-12
ARROWS = [(u, v) for u in (-0.5, 0, 0.5) for v in (-0.5, 0, 0.5)]
for u, v in ARROWS:
    a = xt(u, v) - x(u, v)
    xu, xv = partials(x, u, v)
    assert abs(a @ xu) < 1e-8 and abs(a @ xv) < 1e-8 and abs(np.linalg.norm(a) - T * phi(u, v)) < 1e-8
ALT = ("A gently saddle shaped square sheet in grey, and above it a coloured grid of curves with the same edges "
       "that bulges upward in the middle. Short arrows go up from points of the grey sheet to the coloured one, longest at the "
       "centre.")


@figure("g3-msf-variation", size=(4.2, 2.4), view=(-60, 12), alt=ALT)
def variation(ax):
    s = Scene(ax)
    s.surface(grid(x, -1, 1, -1, 1, 16, 16), color="muted", edge="muted", width=0.08, k=(0.25, 0.7))
    Q = grid(xt, -1, 1, -1, 1, 40, 40)
    for i in range(0, 41, 5):
        s.curve(Q[i, :], color="accent", width=0.8, bias=0.02)
        s.curve(Q[:, i], color="accent", width=0.8, bias=0.02)
    for u, v in ARROWS:
        s.arrow(x(u, v), xt(u, v), color="ink", width=0.7)
    s.draw()
