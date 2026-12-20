"""C4, Chapter 8, fig:qnwt-trust-region. The dogleg path in a trust region.

The model is m(p) = g^T p + p^T B p / 2 with g = (-1.5, -2) and B = diag(1, 4), and the radius is Delta = 1.1. The
model has its minimizer at the Newton point p^B = -B^{-1} g = (1.5, 0.5), outside the ball (|p^B| = 1.581), with
m(p^B) = -1.625. The minimizer along -g is p^U = -(g^T g / g^T B g) g = (25/73)(1.5, 2), inside the ball (|p^U| = 0.856),
so p^U is also the Cauchy point. The dogleg path runs from 0 to p^U and on to p^B; it leaves the ball at the dogleg
point (0.916, 0.610), where the model is -1.430, against -1.070 at p^U. The level curves m = c are the ellipses
(p - p^B)^T B (p - p^B) = 2 (c + 1.625). The program checks |dogleg point| = Delta, that p^U is the Cauchy point of
prop:qnwt-cauchy-point, and the order m(p^B) < m(dogleg) < m(p^U)."""

import math

import numpy as np

from mhb.figlib import WIDE, figure

g = np.array([-1.5, -2.0])
B = np.diag([1.0, 4.0])
DELTA = 1.1
LEVELS = (-1.55, -1.43, -1.2, -0.9, -0.55)


def m(p):
    return g @ p + p @ B @ p / 2


PB = -np.linalg.solve(B, g)
PU = -(g @ g) / (g @ B @ g) * g
d = PB - PU
a, b, cc = d @ d, 2 * PU @ d, PU @ PU - DELTA ** 2
PD = PU + (-b + math.sqrt(b * b - 4 * a * cc)) / (2 * a) * d
assert np.allclose(PB, [1.5, 0.5]) and np.allclose(PU, [37.5 / 73, 50 / 73])
assert np.linalg.norm(PU) < DELTA < np.linalg.norm(PB)
assert abs(np.linalg.norm(PD) - DELTA) < 1e-12
gn, gBg = np.linalg.norm(g), g @ B @ g
tau = min(gn ** 3 / (DELTA * gBg), 1)
assert np.allclose(-tau * DELTA / gn * g, PU)                      # the Cauchy point is p^U here
assert m(PB) < m(PD) < m(PU) < 0 and abs(m(PB) + 1.625) < 1e-12
assert abs(m(PD) + 1.43026) < 1e-5 and np.allclose(PD, [0.91566, 0.60956], atol=1e-5)


def ellipse(cv, n=200):
    r = math.sqrt(2 * (cv - m(PB)))
    s = np.linspace(0, 2 * math.pi, n, endpoint=False)
    pts = [PB + np.array([r * math.cos(t), r / 2 * math.sin(t)]) for t in s]
    assert all(abs(m(p) - cv) < 1e-12 for p in pts)
    return pts


ALT = ("A circle of radius 1.1 around the origin and nested ellipses, the level curves of a quadratic model, "
       "centred at the Newton point (1.5, 0.5) outside the circle. A path of two segments, the dogleg, goes from the "
       "origin to the point p^U inside the circle, along the negative gradient, and then bends toward the Newton "
       "point. The dogleg point, where the path crosses the circle, is marked.")


@figure("c4-qnwt-trust-region", size=(WIDE, 2.5), alt=ALT)
def trust_region(c):
    c.view(-1.3, 3.15, -1.25, 1.4)
    c.axes(-1.2, 2.85, -1.15, 1.15, xlabel="p_1", ylabel="p_2", xticks=(), yticks=(), zero="")
    for cv in LEVELS:
        c.polygon(ellipse(cv), color="muted", width=0.6)
    c.circle((0, 0), DELTA, color="ink", width=0.9)
    c.path([(0, 0), PU, PB], color="accent", width=1.0, dash="dashed")
    c.path([(0, 0), PU, PD], color="accent", width=1.4)
    c.point((0, 0), color="ink")
    c.point(PU, color="accent")
    c.label(PU, "p^U", pos="above left", halo=True)
    c.point(PB, color="ink")
    c.label(PB, "p^B", pos="below", halo=True)
    c.point(PD, color="accent")
    c.label(PD, r"\text{dogleg point}", pos="above right", halo=True)
    q = DELTA * np.array([-math.cos(math.radians(50)), -math.sin(math.radians(50))])
    c.segment((0, 0), q, color="ink", width=0.5)
    c.label(q / 2, r"\Delta", pos="left", halo=True)
