"""G4, Chapter 7, fig:tlie-gradient.

Two panels. (a) The upright torus x(u, v) = ((2 + cos v) cos u, sin v, (2 + cos v) sin u) of Chapter 3, with arrows of
the gradient of the height h = z for the induced metric (2 + cos v)^2 du^2 + dv^2, and its four zeros. (b) The field
grad h = cos u/(2 + cos v) d/du - sin u sin v d/dv in the square [-pi, pi]^2 of the angles, with integral curves and
arrows of the field on the lines u = 0 and u = +-pi. The curves start on the lines u = 0 and u = +-pi and run both ways by the classical Runge-Kutta
method; a curve that leaves the square through u = +-pi comes back through the other side. The lines u = +-pi/2 and
v = +-pi consist of integral curves that end at the zeros of heights 1 and -1.

The program checks that the zeros are the four points (pi/2, 0), (pi/2, pi), (-pi/2, pi), (-pi/2, 0) of the heights
3, 1, -1, -3, that the gradient in R^3, x_u (grad h)^u + x_v (grad h)^v, is the tangential part of e_z at 300 points
to 1e-6, and that h increases along each integral curve.
"""

import math

import numpy as np

from g4kit import Scene, grid, partials
from mhb.figlib import FULL, figure


def torus(u, v):
    return np.array([(2 + math.cos(v)) * math.cos(u), math.sin(v), (2 + math.cos(v)) * math.sin(u)])


def h(u, v):
    return (2 + math.cos(v)) * math.sin(u)


def grad(p):
    u, v = p
    return np.array([math.cos(u) / (2 + math.cos(v)), -math.sin(u) * math.sin(v)])


def grad3(u, v):
    xu, xv = partials(torus, u, v)
    g = grad((u, v))
    return g[0] * xu + g[1] * xv


CRIT = [(math.pi / 2, 0.0), (math.pi / 2, math.pi), (-math.pi / 2, math.pi), (-math.pi / 2, 0.0)]
for (u, v), c in zip(CRIT, (3, 1, -1, -3)):
    assert np.linalg.norm(grad((u, v))) < 1e-12 and abs(h(u, v) - c) < 1e-12
RNG = np.random.default_rng(7)
for u, v in RNG.uniform(-math.pi, math.pi, (300, 2)):
    xu, xv = partials(torus, u, v)
    n = np.cross(xu, xv)
    n /= np.linalg.norm(n)
    ez = np.array([0.0, 0.0, 1.0])
    assert np.linalg.norm(grad3(u, v) - (ez - (ez @ n) * n)) < 1e-6


def wrap(x):
    return (x + math.pi) % (2 * math.pi) - math.pi


def flow(p, t, n):
    """The integral curve from p for the time t in n steps of RK4, split where it crosses u = +-pi."""
    hstep = t / n
    p = np.array(p, float)
    runs, run = [], [p.copy()]
    for _ in range(n):
        k1 = grad(p)
        k2 = grad(p + hstep / 2 * k1)
        k3 = grad(p + hstep / 2 * k2)
        k4 = grad(p + hstep * k3)
        q = p + hstep * (k1 + 2 * k2 + 2 * k3 + k4) / 6
        if abs(q[0]) > math.pi:
            q[0] = wrap(q[0])
            runs.append(run)
            run = []
        run.append(q.copy())
        p = q
    runs.append(run)
    return [r for r in runs if len(r) > 1]


SEEDS = [(u0, v0) for u0 in (0.0, math.pi - 1e-9) for v0 in np.linspace(-math.pi, math.pi, 9)[1:-1]]
CURVES = []
for s in SEEDS:
    for t in (12.0, -12.0):
        for r in flow(s, t, 600):
            hs = [h(*q) for q in r]
            assert all((b - a) * t >= -1e-9 for a, b in zip(hs, hs[1:]))
            CURVES.append(r)
SEP = [[(math.pi / 2, v) for v in np.linspace(-math.pi, math.pi, 50)],
       [(-math.pi / 2, v) for v in np.linspace(-math.pi, math.pi, 50)]]
for line in SEP:
    for q in line:
        assert abs(grad(q)[0]) < 1e-12
for u in np.linspace(-math.pi, math.pi, 50):
    assert abs(grad((u, math.pi))[1]) < 1e-12
S = grid(torus, -math.pi, math.pi, -math.pi, math.pi, 48, 24)
ARR = [(u, v) for u in np.linspace(-math.pi, math.pi, 12, endpoint=False) + 0.13
       for v in np.linspace(-math.pi, math.pi, 8, endpoint=False) + 0.2]
MARKS = [(u0, v0) for u0 in (0.0, math.pi - 0.05, -math.pi + 0.05)
         for v0 in np.linspace(-math.pi, math.pi, 9)[1:-1]]
ALT = ("Two panels. On the left, a torus standing upright, covered with arrows that point upwards along its surface, "
       "with four dots on its vertical axis. On the right, a square with curves that carry arrows; most curves run "
       "from one dot at the left middle to one dot at the right middle, and two upright straight lines, each through "
       "a dot of the middle and a dot on the top edge, split the square.")


@figure("g4-tlie-gradient", size=(FULL, 2.6), panels=2, view=(-72, 12), share=False, alt=ALT)
def gradient(a, b):
    s = Scene(a)
    s.surface(S, color="series4", edge="series4", width=0.05, opacity=0.9)
    for u, v in ARR:
        p = torus(u, v)
        s.arrow(p, p + 0.35 * grad3(u, v), color="series1", width=0.6)
    for u, v in CRIT:
        s.dot(torus(u, v), r=0.09, bias=5.0)
    s.draw()
    b.view(-math.pi, math.pi, -math.pi, math.pi)
    b.path([(-math.pi, -math.pi), (math.pi, -math.pi), (math.pi, math.pi), (-math.pi, math.pi)], color="muted",
           width=0.5, closed=True)
    for r in CURVES:
        b.path(r, color="series1", width=0.6)
    for line in SEP:
        b.path(line, color="series2", width=0.9)
    for v in (-math.pi, math.pi):
        b.segment((-math.pi, v), (math.pi, v), color="series2", width=0.9)
    for p in MARKS:
        g = grad(p)
        g = 0.22 * g / np.linalg.norm(g)
        b.arrow(p, (p[0] + g[0], p[1] + g[1]), color="series1", width=0.6)
    for (u, v), c, pos in zip(CRIT, (3, 1, -1, -3), ("above right", "below right", "below right", "above left")):
        b.point((u, v))
        b.label((u, v), str(c), pos=pos, gap=3.5, halo=True, size="footnotesize")
    b.label((math.pi, -math.pi), "u", pos="below", size="footnotesize")
    b.label((-math.pi, math.pi), "v", pos="left", size="footnotesize")
