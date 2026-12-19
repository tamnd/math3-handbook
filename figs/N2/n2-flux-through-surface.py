"""N2, Chapter 14, fig:surf-flux-through-surface.

A constant field crosses a surface. The surface is the graph of f(x, y) = 0.3 sin(x) cos(y) over the square [-1.5,
1.5]^2, oriented upward. At a grid of 4 x 4 points of the surface the program draws the field F = (0.4, 0.2, 1) in
grey and the unit normal n = (-f_x, -f_y, 1)/|(-f_x, -f_y, 1)| in colour, both from the point and both at the length
0.42 times their true length.

The method: the program draws the graph as small cells from back to front and the arrows on top; all arrows point up
and out of the side of the surface that faces the eye. It checks that F . n > 0 at every point of the square, since
F . (-f_x, -f_y, 1) = 1 - 0.4 f_x - 0.2 f_y >= 1 - 0.18, and it checks this bound on a fine grid.
"""

import math

import numpy as np

from mhb.figlib import figure, tint

L = 1.5
F = np.array([0.4, 0.2, 1.0])
VIEW = (-60, 24)
SCALE = 0.42


def f(x, y):
    return 0.3 * math.sin(x) * math.cos(y)


def r(x, y):
    return np.array([x, y, f(x, y)])


def unit_normal(x, y):
    n = np.array([-0.3 * math.cos(x) * math.cos(y), 0.3 * math.sin(x) * math.sin(y), 1.0])
    return n / np.linalg.norm(n)


for x in np.linspace(-L, L, 61):
    for y in np.linspace(-L, L, 61):
        n = np.array([-0.3 * math.cos(x) * math.cos(y), 0.3 * math.sin(x) * math.sin(y), 1.0])
        assert F @ n >= 1 - 0.18 - 1e-12
        assert F @ unit_normal(x, y) > 0
ALT = ("A gently waving surface over a square, seen from above at an angle. At sixteen points of the surface two "
       "arrows start: a grey arrow, the same at every point, that leans a little to one side, and an arrow in "
       "colour at right angles to the surface. At each point the two arrows point to the same side of the surface.")


@figure("n2-flux-through-surface", size=(3.8, 2.6), view=VIEW, alt=ALT)
def flux(c):
    cam = c.camera
    light = cam.eye + 0.6 * cam.up - 0.4 * cam.right
    light /= np.linalg.norm(light)
    quads = []
    n = 26
    g = np.linspace(-L, L, n + 1)
    for i in range(n):
        for j in range(n):
            pts = [r(g[i], g[j]), r(g[i + 1], g[j]), r(g[i + 1], g[j + 1]), r(g[i], g[j + 1])]
            nn = unit_normal((g[i] + g[i + 1]) / 2, (g[j] + g[j + 1]) / 2)
            assert nn @ cam.eye > 0
            k = 0.62 + 0.3 * max(0.0, float(nn @ light))
            quads.append((float(cam.depth(np.mean(pts, axis=0))), pts, k))
    quads.sort(key=lambda q: q[0])
    for _, pts, k in quads:
        c.path(cam.project(np.array(pts)), color=tint("accent", k - 0.05), width=0.12, closed=True,
               fill=tint("accent", k))
    s = np.linspace(-L, L, 61)
    for a in (-L, L):
        c.path([r(x, a) for x in s], color="muted", width=0.5)
        c.path([r(a, y) for y in s], color="muted", width=0.5)
    base = []
    for x in np.linspace(-1.1, 1.1, 4):
        for y in np.linspace(-1.1, 1.1, 4):
            base.append((float(cam.depth(r(x, y))), x, y))
    base.sort()
    for _, x, y in base:
        p = r(x, y)
        c.path([p, p + SCALE * F], color="muted", width=0.8, arrow="->")
        c.path([p, p + SCALE * unit_normal(x, y)], color="accent", width=0.9, arrow="->")
        c.point(p, r=1.0)
    x, y = 1.1, -1.1
    c.label(r(x, y) + 0.6 * SCALE * F, r"\mathbf{F}", pos="right", color="muted")
    c.label(r(x, y) + 0.6 * SCALE * unit_normal(x, y), r"\mathbf{n}", pos="left", color="accent")
