"""G4, Chapter 7, fig:tlie-lie-derivative.

Two panels for the rotation field X = -y d/dx + x d/dy of the plane, whose flow theta_t is the rotation by t, and the
constant field Y = d/dx. (a) The flow line of X through p = (1, 0), the unit circle, with the vectors Y at the points
theta_t(p) = (cos t, sin t) for t = 0, 0.5 and 1, and the same vectors carried back to p by d theta_{-t}, the
rotation by -t, which gives (cos t, -sin t) at p. (b) At p, the tips of the carried vectors move on the unit circle
about p as t runs over [0, 1]; their velocity at t = 0 is (0, -1).

The program integrates X by RK4 to check theta_t(p) = (cos t, sin t), checks that the carried vectors are
(cos t, -sin t), and checks that their derivative at t = 0 by central differences is (0, -1), which is the bracket
[X, Y] = -d/dy at p, computed from the formula [X, Y]^i = X^j d_j Y^i - Y^j d_j X^i by finite differences.
"""

import math

import numpy as np

from mhb.figlib import FULL, figure


def X(p):
    return np.array([-p[1], p[0]])


def Y(p):
    return np.array([1.0, 0.0])


def rot(t):
    return np.array([[math.cos(t), -math.sin(t)], [math.sin(t), math.cos(t)]])


def flow(p, t, n=200):
    hs = t / n
    p = np.array(p, float)
    for _ in range(n):
        k1 = X(p)
        k2 = X(p + hs / 2 * k1)
        k3 = X(p + hs / 2 * k2)
        k4 = X(p + hs * k3)
        p = p + hs * (k1 + 2 * k2 + 2 * k3 + k4) / 6
    return p


P = np.array([1.0, 0.0])
TS = (0.0, 0.5, 1.0)
for t in TS:
    assert np.linalg.norm(flow(P, t) - np.array([math.cos(t), math.sin(t)])) < 1e-10


def carried(t):
    return rot(-t) @ Y(flow(P, t))


for t in TS:
    assert np.linalg.norm(carried(t) - np.array([math.cos(t), -math.sin(t)])) < 1e-10
H = 1e-5
LIE = (carried(H) - carried(-H)) / (2 * H)
assert np.linalg.norm(LIE - np.array([0.0, -1.0])) < 1e-8


def jac(F, p):
    return np.array([(F(p + H * e) - F(p - H * e)) / (2 * H) for e in np.eye(2)]).T


BR = jac(Y, P) @ X(P) - jac(X, P) @ Y(P)
assert np.linalg.norm(BR - LIE) < 1e-8
ALT = ("Two panels. On the left, an arc of the unit circle from a point p on the right, with three equal "
       "horizontal arrows at three points of the arc, and three arrows at p that turn downwards. On the right, the "
       "point p with arrows of length one that turn clockwise; their tips lie on a circle, and a short downward "
       "arrow at the first tip is the velocity of the tips.")
COL = {0.0: "series1", 0.5: "series2", 1.0: "series3"}


@figure("g4-tlie-lie-derivative", size=(FULL, 2.4), panels=2, share=True, alt=ALT)
def lie_derivative(a, b):
    a.circle((0, 0), 1.0, color="light", width=0.5)
    a.arc((0, 0), 1.0, -10, 75, color="muted", width=0.9)
    a.point((0, 0), r=1.0)
    for t in TS:
        q = flow(P, t)
        a.arrow(q, q + 0.6 * Y(q), color=COL[t], width=0.8)
        a.arrow(P, P + 0.6 * carried(t), color=COL[t], width=0.8, dash="dashed")
        a.point(q, r=1.2)
    a.label(P, "p", pos="below left", size="footnotesize")
    a.label(flow(P, 1.0), r"\theta_1(p)", pos="below left", gap=3.0, size="footnotesize")
    b.circle(P, 1.0, color="light", width=0.5)
    b.arc(P, 1.0, -60, 0, color="muted", width=0.9)
    for t in TS:
        b.arrow(P, P + carried(t), color=COL[t], width=0.8)
        b.label(P + carried(t), f"t = {t:g}", pos={0.0: "above right", 0.5: "left", 1.0: "below right"}[t], gap=4.0,
                size="footnotesize", halo=True)
    b.arrow(P + carried(0.0), P + carried(0.0) + 0.5 * LIE, color="ink", width=1.1)
    b.label(P + carried(0.0) + 0.3 * LIE, r"(\mathcal{L}_X Y)_p", pos="right", size="footnotesize")
    b.point(P, label="p", pos="left", size="footnotesize")
