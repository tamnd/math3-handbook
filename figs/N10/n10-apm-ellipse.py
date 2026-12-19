"""N10, Chapter 12, fig:apm-ellipse. Billiard orbits in the ellipse x^2/4 + y^2 = 1 and their caustics.

The orbits start at the point with the parameter t of (2 cos t, sin t), at the angle alpha to the tangent: (a) t =
0.3 and alpha = 0.9, (b) t = 1.2 and alpha = 0.8; 40 chords are drawn (apmkit.ellipse_bounce). The program checks
the Joachimsthal integral J = <Ax, v> = -0.439989 and -0.681119, as the Go package examples/N10/symplectic gives,
kept to 1e-12 over the 40 bounces, and that every chord touches the confocal conic x^2/(4 - lambda) + y^2/(1 -
lambda) = 1 with lambda = a^2 b^2 J^2 = 0.774 and 1.856, to 1e-9: in (a) lambda < b^2 = 1 and the conic is an
ellipse, which the chords wrap around; in (b) b^2 < lambda < a^2 and it is a hyperbola, and the chords pass between
the foci (+-sqrt 3, 0).
"""

import math

import numpy as np

from apmkit import ellipse_bounce

from mhb.figlib import FULL, figure, style

A, B = 2.0, 1.0


def start(T0, alpha):
    x = np.array([A * math.cos(T0), B * math.sin(T0)])
    tg = np.array([-A * math.sin(T0), B * math.cos(T0)])
    tg /= np.linalg.norm(tg)
    v = np.array([math.cos(alpha) * tg[0] - math.sin(alpha) * tg[1], math.sin(alpha) * tg[0] + math.cos(alpha) * tg[1]])
    return x, v


def joach(x, v):
    return x[0] * v[0] / A ** 2 + x[1] * v[1] / B ** 2


def tangency(lam, x, v):
    p, q = 1 / (A * A - lam), 1 / (B * B - lam)
    bxv = p * x[0] * v[0] + q * x[1] * v[1]
    return bxv * bxv - (p * v[0] ** 2 + q * v[1] ** 2) * (p * x[0] ** 2 + q * x[1] ** 2 - 1)


ORB, LAM = [], []
for t0, alpha, J in ((0.3, 0.9, -0.439989), (1.2, 0.8, -0.681119)):
    x, v = start(t0, alpha)
    J0 = joach(x, v)
    assert abs(J0 - J) < 5e-7
    lam = A * A * B * B * J0 * J0
    pts = [x]
    for _ in range(40):
        assert abs(tangency(lam, x, v)) < 1e-9
        x, v = ellipse_bounce(A, B, x, v)
        assert abs(joach(x, v) - J0) < 1e-12
        pts.append(x)
    ORB.append(pts)
    LAM.append(lam)
assert round(LAM[0], 3) == 0.774 and round(LAM[1], 3) == 1.856
F = math.sqrt(A * A - B * B)

ALT = ("Two copies of an ellipse twice as wide as it is tall, with its two foci marked. (a) Forty accent chords wind "
       "round the table and leave an empty elliptical hole in the middle, bounded by a dashed confocal ellipse that "
       "every chord touches. (b) Forty chords cross the middle between the foci, and the dashed curve that they "
       "touch is the two branches of a confocal hyperbola; the regions near the ends of the long axis stay empty.")


def table(c):
    c.view(-2.15, 2.15, -1.15, 1.15)
    ts = np.linspace(0, 2 * math.pi, 240)
    c.path([(A * math.cos(t), B * math.sin(t)) for t in ts], color="ink", closed=True, width=style.CURVE)
    for s in (-1, 1):
        c.point((s * F, 0), r=1.6)


@figure("n10-apm-ellipse", size=(FULL, 1.6), panels=2, share=False, aspect="equal", alt=ALT)
def ellipse(a, b):
    for c, pts, lam in ((a, ORB[0], LAM[0]), (b, ORB[1], LAM[1])):
        table(c)
        c.path([tuple(p) for p in pts], color="accent", width=style.CONSTR)
        ts = np.linspace(0, 2 * math.pi, 240)
        if lam < B * B:
            c.path([(math.sqrt(A * A - lam) * math.cos(t), math.sqrt(B * B - lam) * math.sin(t)) for t in ts],
                   color="ink", closed=True, width=style.VECTOR, dash="dashed")
        else:
            u = np.linspace(-1.5, 1.5, 150)
            for s in (-1, 1):
                pts2 = [(s * math.sqrt(A * A - lam) * math.cosh(w), math.sqrt(lam - B * B) * math.sinh(w)) for w in u]
                c.path([p for p in pts2 if p[0] ** 2 / A ** 2 + p[1] ** 2 / B ** 2 <= 1.0], color="ink",
                       width=style.VECTOR, dash="dashed")
    a.caption = r"$\lambda = 0.774$"
    b.caption = r"$\lambda = 1.856$"
