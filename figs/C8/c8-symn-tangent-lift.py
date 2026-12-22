"""C8, Chapter 5, fig:symn-tangent-lift. A map h of the plane and its tangent lift.

h(x, y) = (x + 0.22 y^2, y + 0.18 x^2 - 0.1 x) is a diffeomorphism near the drawn square: the program asserts that its
Jacobian determinant is at least 0.4 there. The curve is c(t) = (t, 0.35 sin 2t + 0.1). The program compares dh(c')
with the difference quotient of h(c(t)).
"""

import math

import numpy as np
from symnkit import points

from mhb.figlib import figure, style


def h(q):
    x, y = q
    return np.array([x + 0.22 * y * y, y + 0.18 * x * x - 0.1 * x])


def dh(q):
    x, y = q
    return np.array([[1.0, 0.44 * y], [0.36 * x - 0.1, 1.0]])


def c(t):
    return np.array([t, 0.35 * math.sin(2 * t) + 0.1])


T0 = 0.35
P0 = c(T0)
V = np.array([1.0, 0.7 * math.cos(2 * T0)])
W = dh(P0) @ V
assert np.max(np.abs((h(c(T0 + 1e-6)) - h(c(T0 - 1e-6))) / 2e-6 - W)) < 1e-8
for x in np.linspace(-1, 1.5, 11):
    for y in np.linspace(-1, 1, 9):
        assert np.linalg.det(dh((x, y))) > 0.4
TS = np.linspace(-0.9, 1.35, 181)
XS, YS = np.arange(-1, 1.51, 0.25), np.arange(-1, 1.01, 0.25)

ALT = ("Two panels. The first shows a square grid with a wavy curve, and an arrow that touches it at a point p. The "
       "second shows the grid with bent lines, the image of the curve and the image of the arrow, which touches the "
       "new curve at the image of p.")


def panel(k, f, p, v, names):
    k.view(-1.35, 1.95, -1.25, 1.5)
    for x in XS:
        k.path(points([f((x, y)) for y in np.linspace(-1, 1, 41)]), color="muted", width=style.CTRL)
    for y in YS:
        k.path(points([f((x, y)) for x in np.linspace(-1, 1.5, 51)]), color="muted", width=style.CTRL)
    k.path(points([f(c(t)) for t in TS]), color="accent", width=style.CURVE)
    k.arrow(tuple(p), tuple(p + 0.75 * v), color="ink", width=style.CURVE)
    k.point(tuple(p), color="ink", r=2.2)
    k.label(tuple(p), names[0], pos="below right", gap=3)
    k.label(tuple(p + 0.75 * v), names[1], pos="above", gap=4)


@figure("c8-symn-tangent-lift", size=(5.2, 2.4), panels=2, alt=ALT)
def lift(a, b):
    panel(a, lambda q: np.asarray(q, float), P0, V, ("p", "v"))
    panel(b, h, h(P0), W, ("h(p)", "dh_p(v)"))
