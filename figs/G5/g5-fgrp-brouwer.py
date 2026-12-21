"""G5, Chapter 2, fig:fgrp-brouwer. The retraction r built from a map g of the disc with no fixed point.

For a point x with g(x) != x, r(x) = x + lambda u with u = (x - g(x)) / |x - g(x)| and
lambda = -x.u + sqrt((x.u)^2 + 1 - |x|^2), the formula of the proof. The picture takes x = (-0.15, 0.2) with the
value g(x) = (0.35, -0.3), and a point y = (cos 2.4, sin 2.4) of the circle with g(y) = (0.1, -0.05). The program
checks that r(x) lies on the circle, on the ray from g(x) through x beyond x, and that r(y) = y.
"""

import math

import numpy as np

from mhb.figlib import HALF, figure


def r(x, gx):
    x, gx = np.asarray(x, float), np.asarray(gx, float)
    u = (x - gx) / np.linalg.norm(x - gx)
    xu = x @ u
    lam = -xu + math.sqrt(xu * xu + 1 - x @ x)
    assert lam >= -1e-12
    return x + lam * u, lam


X, GX = np.array([-0.15, 0.2]), np.array([0.35, -0.3])
Y, GY = np.array([math.cos(2.4), math.sin(2.4)]), np.array([0.1, -0.05])
RX, lx = r(X, GX)
RY, ly = r(Y, GY)
assert abs(np.linalg.norm(RX) - 1) < 1e-12 and lx > 0
v, w = RX - GX, X - GX
assert abs(v[0] * w[1] - v[1] * w[0]) < 1e-12
assert v @ w > 0
assert np.allclose(RY, Y) and abs(ly) < 1e-12

ALT = ("A disc. Inside it a point g(x) and a point x; a ray starts at g(x), passes through x and meets the circle "
       "at the point r(x). On the circle a point y, with a dashed segment from g(y) inside the disc to y, which is "
       "its own image r(y).")


@figure("g5-fgrp-brouwer", size=(HALF, 2.3), alt=ALT)
def plot(c):
    c.region([(math.cos(t), math.sin(t)) for t in np.linspace(0, 2 * math.pi, 145)], color="accent")
    c.circle((0, 0), 1.0, color="ink", width=0.8)
    c.arrow(GX, RX, color="accent", width=1.1)
    c.point(GX, "g(x)", pos="below right")
    c.point(X, "x", pos="right")
    c.point(RX, "r(x)", pos="above left")
    c.segment(GY, Y, color="muted", width=0.6, dash="dashed")
    c.point(GY, "g(y)", pos="below left")
    c.point(Y, "y = r(y)", pos="left")
    c.label((0.75, -0.75), "D^2", pos="below right")
