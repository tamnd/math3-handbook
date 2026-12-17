"""N4, Chapter 9, fig:lzn-conjugacy. A conjugacy that bends the grid.

The system x' = -x, y' = y + x^2 has the solutions x = x0 e^{-t}, y = (y0 + x0^2/3) e^t - x0^2 e^{-2t}/3, and
h(x, y) = (x, y + x^2/3) carries its orbits to the orbits of u' = -u, v' = v. Left: the linear saddle with a grid and
some orbits, the stable axis in accent and the unstable axis dashed accent. Right: the images of the same lines and
orbits under h^{-1}(u, v) = (u, v - u^2/3), orbits of the nonlinear system; the stable axis becomes the parabola
y = -x^2/3. The program checks that h(phi_t(p)) = e^{tA} h(p) on the grid points.
"""

import math

import numpy as np
from n4kit import draw_orbit, frame, pieces, rk4

from mhb.figlib import FULL, figure, style

BOX = (-2.0, 2.0, -2.0, 2.0)


def f(t, z):
    return [-z[0], z[1] + z[0] ** 2]


def h(p):
    return (p[0], p[1] + p[0] ** 2 / 3)


def hinv(p):
    return (p[0], p[1] - p[0] ** 2 / 3)


for x0 in (-1.5, -0.5, 0.7):
    for y0 in (-1.0, 0.3, 1.2):
        ts, xs = rk4(f, np.array([x0, y0]), 0.0, 1.5, 600)
        for t, p in zip(ts[::100], xs[::100], strict=True):
            u, v = h((x0, y0))
            assert np.allclose(h(p), (u * math.exp(-t), v * math.exp(t)), atol=1e-8)
            assert abs(p[1] - ((y0 + x0 ** 2 / 3) * math.exp(t) - x0 ** 2 * math.exp(-2 * t) / 3)) < 1e-8

GRID = [k / 2 for k in range(-4, 5) if k != 0]
LINES = ([[(g, s) for s in np.linspace(-6, 6, 241)] for g in GRID]
         + [[(s, g) for s in np.linspace(-6, 6, 241)] for g in GRID])
ORB = []
for c in (0.3, 1.0, 2.0):
    for sx, sy in ((1, 1), (1, -1), (-1, 1), (-1, -1)):
        t = np.linspace(-6, 6, 1201)
        ORB.append([(sx * math.sqrt(c) * math.exp(-s), sy * math.sqrt(c) * math.exp(s)) for s in t])
STABLE = [[(s * x, 0.0) for x in np.linspace(3, 0, 301)] for s in (1, -1)]
UNSTABLE = [[(0.0, s * y) for y in np.linspace(0, 3, 301)] for s in (1, -1)]

ALT = ("Two square panels. Left: a square grid, hyperbolas in the four quadrants with arrows towards the vertical "
       "axis and away from the horizontal one, the horizontal axis in accent and the vertical axis dashed accent. "
       "Right: the same picture with the horizontal grid lines and the horizontal axis bent into downward parabolas; "
       "the vertical lines and the vertical axis stay straight.")
H_IN = 2.4


def draw(c, m):
    frame(c, *BOX)
    for ln in LINES:
        for q in pieces([m(p) for p in ln], BOX):
            c.path(q, color="light", width=style.GRID)
    for o in ORB:
        draw_orbit(c, [m(p) for p in o], BOX, at=0.5, width=style.VECTOR)
    for s in STABLE:
        draw_orbit(c, [m(p) for p in s], BOX, at=0.5, color="accent", width=style.CTRL)
    for u in UNSTABLE:
        draw_orbit(c, [m(p) for p in u], BOX, at=0.5, color="accent", width=style.CTRL, dash="dashed")
    c.point((0.0, 0.0), hollow=True, r=2.0)


@figure("n4-lzn-conjugacy", size=(FULL * 0.8, H_IN), panels=2, share=False, alt=ALT)
def conjugacy(a, b):
    draw(a, lambda p: p)
    a.caption = r"$u' = -u$, $v' = v$"
    draw(b, hinv)
    b.caption = r"$x' = -x$, $y' = y + x^2$"
