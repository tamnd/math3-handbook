"""G3, Chapter 5, fig:gmap-meusnier.

The paraboloid z = x^2/2 + y^2/5 at p = 0, with N = (0, 0, 1) and the tangent T = (1, 0, 0), where the normal curvature
is k_n = 1. The planes through the tangent line that make the angle theta = 0, 35 and 60 degrees with N cut the
surface in curves with the common tangent T. Their osculating circles have the radii cos(theta), and by
thm:gmap-meusnier they lie on the sphere of radius 1/k_n = 1 with the centre p + N. Left: the surface, the three
curves, their osculating circles and the sphere. Right: the view along T, where the osculating planes are lines
through p and the circles are chords of a great circle of the sphere.

The method: each section is x e1 + t n(theta) with n(theta) = (0, sin theta, cos theta), and t solves
t cos(theta) = x^2/2 + (t sin(theta))^2 / 5, the root near 0. The program checks the curvature of each section at p
by central differences against 1 / cos(theta), and that each osculating circle lies on the sphere.
"""

import math

import numpy as np

from g3kit import Scene, derivs, grid
from mhb.figlib import FULL, figure

ANG = [0, 35, 60]
COL = ["series1", "series2", "series3"]
X = 0.9                                     # the half length of the sections in x


def surf(x, y):
    return np.array([x, y, x * x / 2 + y * y / 5])


def section(th):
    c, s = math.cos(math.radians(th)), math.sin(math.radians(th))

    def g(x):
        q = s * s / 5                       # q t^2 - c t + x^2/2 = 0, the root near 0
        rhs = x * x / 2
        t = rhs / c if q == 0 else (c - math.sqrt(c * c - 4 * q * rhs)) / (2 * q)
        return np.array([x, t * s, t * c])
    return g


def circle(th, n=145):
    c, s = math.cos(math.radians(th)), math.sin(math.radians(th))
    nv = np.array([0, s, c])
    ctr = c * nv                             # p + n / kappa with kappa = 1 / cos(theta)
    return [ctr + c * (math.cos(t) * np.array([1.0, 0, 0]) - math.sin(t) * nv) for t in np.linspace(0, 2 * math.pi, n)]


for th in ANG:
    g = section(th)
    p = g(0.4)
    assert abs(p[2] - (p[0] ** 2 / 2 + p[1] ** 2 / 5)) < 1e-12
    d1, d2, _ = derivs(g, 0.0)
    k = np.linalg.norm(np.cross(d1, d2)) / np.linalg.norm(d1) ** 3
    assert abs(k - 1 / math.cos(math.radians(th))) < 1e-5
    for q in circle(th, 13):
        assert abs(np.linalg.norm(q - np.array([0, 0, 1])) - 1) < 1e-12
ALT = ("Two panels. Left: a bowl-shaped surface with three curves through its lowest point, all with the same "
       "horizontal tangent, cut by planes tilted at different angles; each curve has a circle that hugs it, and the "
       "three circles lie on a large wire sphere resting on the bowl. Right: the view along the common tangent, a "
       "circle with three chords from its lowest point, the circles seen edge on.")


@figure("g3-gmap-meusnier", size=(FULL, 2.7), panels=2, ratios=(1.25, 0.75), share=False, view=(-25, 18), alt=ALT)
def meusnier(a, b):
    s = Scene(a)
    s.surface(grid(surf, -X, X, -1.0, 1.0, 16, 16), color="muted", edge="muted", width=0.03, k=(0.5, 0.93),
              opacity=0.85)
    ball = lambda u, v: np.array([math.cos(v) * math.cos(u), math.cos(v) * math.sin(u), 1 + math.sin(v)])
    for d in range(0, 360, 30):
        s.curve([ball(math.radians(d), v) for v in np.linspace(-math.pi / 2, math.pi / 2, 49)], color="light",
                width=0.3, bias=0)
    for d in range(-60, 61, 30):
        s.curve([ball(u, math.radians(d)) for u in np.linspace(0, 2 * math.pi, 97)], color="light", width=0.3, bias=0)
    for th, col in zip(ANG, COL):
        g = section(th)
        s.curve([g(x) for x in np.linspace(-X, X, 61)], color=col, width=1.1, bias=0.1)
        s.curve(circle(th), color=col, width=0.5, bias=0.1, dash="dashed")
    s.arrow((0, 0, 0), (0.75, 0, 0), bias=5, color="ink", width=0.8)
    s.dot((0, 0, 0), r=0.03, bias=5)
    s.draw()
    a.label((0.75, 0, 0), r"\mathbf{T}", pos="below")
    a.label((0, 0, 0), r"\mathbf{p}", pos="below left")
    b.circle((0, 1), 1, color="muted", width=0.5)
    b.path([(-1.3, 0), (1.3, 0)], color="muted", width=0.4)
    b.arrow((0, 0), (0, 0.5), color="ink", width=0.8, label=r"\mathbf{N}", pos="left")
    for th, col in zip(ANG, COL):
        c, sn = math.cos(math.radians(th)), math.sin(math.radians(th))
        b.path([(0, 0), (-2 * c * sn, 2 * c * c)], color=col, width=1.1)
        b.label((-2 * c * sn, 2 * c * c), f"{th}^\\circ", pos="above left" if th else "above", size="footnotesize", halo=True)
    b.point((0, 0), r"\mathbf{p}", pos="below")
    b.point((0, 1), r"\mathbf{p} + \mathbf{N}/k_n", pos="right")
