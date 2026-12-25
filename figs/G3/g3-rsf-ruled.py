"""G3, Chapter 3, fig:rsf-ruled.

Left: the helicoid (v cos t, v sin t, c t) with c = 0.3, |v| <= 1, 0 <= t <= 2 pi, and some of its rulings.
Middle: the hyperboloid x^2 + y^2 - z^2 = 1 for |z| <= 1.2 and the two families of lines alpha(t) + v (alpha'(t) +- e3)
of prop:rsf-hyperboloid-ruled, with alpha(t) = (cos t, sin t, 0). Right: the tube of radius r = 0.3 about the helix
(cos t, sin t, 0.4 t), 0 <= t <= 4 pi. On the hyperboloid a piece of a line is drawn when the ray from it
to the eye does not meet the drawn surface again.

The method: the program checks that the lines lie on the hyperboloid, that each point of a grid of the hyperboloid
lies on one line of each family (with v = +-z and t found by a rotation), that the helix has the curvature
1/1.16, so that r kappa rounds to 0.26, and that the tube map has x_s x x_theta = -r (1 - r kappa cos theta) n of
eq:rsf-tube-normal, with s the arc length.
"""

import math

import numpy as np

from g3kit import Scene, grid, partials
from mhb.figlib import FULL, figure

C = 0.3
A, B = 1.0, 0.4                                  # the helix (A cos t, A sin t, B t)
W = math.sqrt(A * A + B * B)
KAPPA = A / W ** 2
RT = 0.3


def helicoid(t, v):
    return np.array([v * math.cos(t), v * math.sin(t), C * t])


def line(t, v, sign):
    return np.array([math.cos(t) - v * math.sin(t), math.sin(t) + v * math.cos(t), sign * v])


def hyper(u, s):
    return np.array([math.cosh(s) * math.cos(u), math.cosh(s) * math.sin(u), math.sinh(s)])


def frame(s):
    t = s / W
    T = np.array([-A * math.sin(t), A * math.cos(t), B]) / W
    N = np.array([-math.cos(t), -math.sin(t), 0.0])
    Bv = np.array([B * math.sin(t), -B * math.cos(t), A]) / W
    return np.array([A * math.cos(t), A * math.sin(t), B * t]), T, N, Bv


def tube(s, th):
    p, _, N, Bv = frame(s)
    return p + RT * (math.cos(th) * N + math.sin(th) * Bv)


for t in np.linspace(0, 6, 7):
    for v in np.linspace(-2, 2, 5):
        for sg in (1, -1):
            q = line(t, v, sg)
            assert abs(q[0] ** 2 + q[1] ** 2 - q[2] ** 2 - 1) < 1e-12
for u in np.linspace(0, 6, 7):
    for s in np.linspace(-1, 1, 5):
        p = hyper(u, s)
        for sg in (1, -1):
            v = sg * p[2]
            t = math.atan2(p[1], p[0]) - math.atan2(v, 1)    # the angle that turns (1, v) into (p1, p2)
            assert np.allclose(line(t, v, sg), p)
assert round(RT * KAPPA, 2) == 0.26
for s in np.linspace(0.3, 6, 5):
    for th in np.linspace(0, 6, 5):
        xs, xt = partials(tube, s, th)
        _, T, N, Bv = frame(s)
        n = math.cos(th) * N + math.sin(th) * Bv
        assert np.allclose(np.cross(xs, xt), -RT * (1 - RT * KAPPA * math.cos(th)) * n, atol=1e-7)
ALT = ("Three panels. Left: a helicoid, a spiral ramp made of horizontal lines through a vertical axis. Middle: a "
       "waisted hyperboloid with two families of straight lines on it, slanting one way and the other way. Right: a "
       "thin tube that winds twice around a vertical axis like a spring.")


def seen(m, e):
    """True when the ray from the point m of the hyperboloid towards the eye does not meet the drawn piece |z| <= sinh 1
    again. On the ray m + l e the equation of the hyperboloid is a l^2 + b l = 0."""
    a = e[0] ** 2 + e[1] ** 2 - e[2] ** 2
    b = 2 * (m[0] * e[0] + m[1] * e[1] - m[2] * e[2])
    if abs(a) < 1e-12:
        return True
    lam = -b / a
    return lam <= 1e-6 or abs(m[2] + lam * e[2]) > math.sinh(1.0)


@figure("g3-rsf-ruled", size=(FULL, 2.2), panels=3, share=False, view=(-55, 28), alt=ALT)
def ruled(a, b, c):
    s = Scene(a)
    s.surface(grid(helicoid, 0, 2 * math.pi, -1, 1, 48, 6), color="accent", edge="accent", width=0.04,
              k=(0.3, 0.85))
    for t in np.linspace(0, 2 * math.pi, 13):
        s.curve([helicoid(t, -1), helicoid(t, 1)], color="muted", width=0.5, bias=0.02)
    s.curve([helicoid(t, 0) for t in np.linspace(0, 2 * math.pi, 49)], color="ink", width=0.7, bias=0.02)
    s.draw()
    s = Scene(b)
    s.surface(grid(hyper, 0, 2 * math.pi, -1.0, 1.0, 36, 12), color="muted", edge="muted", width=0.04,
              k=(0.55, 0.95))
    L = math.sinh(1.0)
    for t in np.linspace(0, 2 * math.pi, 17)[:-1]:
        for sg, col, wd in ((1, "accent", 0.8), (-1, "ink", 0.5)):
            q = [line(t, v, sg) for v in np.linspace(-L, L, 24)]
            for p0, p1 in zip(q[:-1], q[1:]):
                m = (p0 + p1) / 2
                if seen(m, s.cam.eye):
                    s.curve([p0, p1], color=col, width=wd, bias=0.3)
    s.draw()
    s = Scene(c)
    s.surface(grid(tube, 0, 4 * math.pi * W, 0, 2 * math.pi, 144, 12), color="accent", edge="accent", width=0.04,
              k=(0.3, 0.85))
    s.draw()
