"""G8, Chapter 4, fig:rcur-second-form.

The paraboloid z = (x^2 + y^2)/2 with the unit normal nu = (-x, -y, 1)/sqrt(1 + x^2 + y^2), and the field X = (1, 0, x) along
the curve y = 0. (a) At x = 0.8 the derivative of X along X is (0, 0, 1). Its normal part is II(X, X) = nu/sqrt(1 + x^2), and its
tangent part is x X/(1 + x^2). (b) The same curve in the plane y = 0 with nu at five points, and S_nu X = X/(1 + x^2)^{3/2}.

The program checks the two parts, their right angle and their sum, the derivative of nu by a difference quotient, and
<S_nu X, X> = <II(X, X), nu>.
"""

import math

import numpy as np

from g8lcckit import Scene, grid
from mhb.figlib import FULL, figure


def X(x):
    return np.array([1.0, 0.0, x])


def nu(x):
    return np.array([-x, 0.0, 1.0]) / math.hypot(1, x)


def S(x):
    return X(x) / math.hypot(1, x) ** 3


def pt(x):
    return np.array([x, 0.0, x * x / 2])


for x in np.linspace(-1.2, 1.2, 13):
    h = 1e-5
    dX, dnu = (X(x + h) - X(x - h)) / (2 * h), (nu(x + h) - nu(x - h)) / (2 * h)
    II, T = nu(x) / math.hypot(1, x), x * X(x) / (1 + x * x)
    assert np.allclose(dX, II + T) and abs(II @ T) < 1e-12 and abs(T @ nu(x)) < 1e-12
    assert np.allclose(-dnu, S(x), atol=1e-8) and abs(S(x) @ X(x) - II @ nu(x)) < 1e-12
Q = 0.8
ALT = ("Two panels. On the left a bowl with a curve through its lowest point. At a point of the curve a vertical arrow is "
       "the diagonal of a rectangle of a tangent arrow and a normal arrow. On the right the curve in its plane, with unit "
       "normals at five points that lean towards the axis, and tangent arrows that are longest at the lowest point.")


@figure("g8-rcur-second-form", size=(FULL, 2.6), panels=2, ratios=(1.0, 1.1), share=False, view=(-68, 16), alt=ALT)
def second(a, b):
    b.camera = None
    s = Scene(a)
    P = grid(lambda r, t: (r * math.cos(t), r * math.sin(t), r * r / 2), 0.0, 1.3, 0, 2 * math.pi, 10, 40)
    s.surface(P, color="light", edge="muted", width=0.06, k=(0.3, 0.85), opacity=0.8)
    s.curve([pt(x) for x in np.linspace(-1.3, 1.3, 40)], color="ink", width=1.0, bias=3)
    p, II, T = pt(Q), nu(Q) / math.hypot(1, Q), Q * X(Q) / (1 + Q * Q)
    s.arrow(p, p + II, color="ink", width=1.2, bias=4)
    s.arrow(p, p + T, color="ink", width=1.2, bias=4)
    s.curve([p + II, p + II + T, p + T], color="muted", width=0.6, bias=4)
    s.arrow(p, p + np.array([0, 0, 1.0]), color="accent", width=1.6, bias=5)
    s.dot(p, r=0.025, bias=6)
    s.draw()
    a.label(p + II, r"\mathrm{II}(X, X)", pos="left", size="footnotesize", gap=2, halo=True)
    a.label(p + T, r"\nabla_X X", pos="right", size="footnotesize", gap=3)
    a.label(p + np.array([0, 0, 1.0]), r"\bar{\nabla}_X X", pos="above", size="footnotesize", gap=3, color="accent")

    def f(v):
        return np.array([v[0], v[2]])

    b.curve([f(pt(x)) for x in np.linspace(-1.4, 1.4, 60)], color="ink", width=1.0)
    for x in (-1.1, -0.55, 0.0, 0.55, 1.1):
        b.arrow(f(pt(x)), f(pt(x) + 0.8 * nu(x)), color="ink", width=1.0)
        b.arrow(f(pt(x)), f(pt(x) + 0.55 * S(x)), color="accent", width=1.4)
        b.point(f(pt(x)), r=1.4)
    b.label(f(pt(0) + 0.8 * nu(0)), r"\nu", pos="above", size="footnotesize", gap=2)
    b.label(f(pt(0) + 0.45 * S(0)), r"S_\nu X", pos="below", size="footnotesize", gap=4, color="accent")
