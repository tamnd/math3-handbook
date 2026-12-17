"""G3, Chapter 9, fig:lgb-small-loop.

The holonomy angle divided by the area (prop:lgb-small-loop) for the circles (u, v) = (rho cos t, v0 + rho sin t) of
the (u, v) plane of the torus x(u, v) = ((2 + cos v) cos u, (2 + cos v) sin u, sin v), with v0 = 0.6, 1.8 and pi and
rho from 0.02 to 1. The dashed lines are K(v0) = cos(v0) / (2 + cos(v0)): 0.2921, -0.1282 and -1.

The method: the program solves the equation psi' = -(a u' + b v') for the angle of a parallel field, from
eq:lgb-frame-derivative, around the circle by the classical Runge-Kutta method with 400 steps. For this chart E =
(2 + cos v)^2, F = 0, G = 1, so a = sin v and b = 0 by eq:lgb-ab. The holonomy angle is psi(2 pi) - psi(0), since the
frame does not turn around a loop that bounds a disc in the chart. The area is the integral of 2 + cos v over the
disc, by the midpoint rule in polar coordinates. The program checks the holonomy against the integral of
K sqrt(EG) = cos v over the disc (thm:lgb-holonomy), and checks that the quotient differs from K(v0) by at most
0.3 rho^2.
"""

import math

import numpy as np

from mhb.figlib import FULL, figure

V0S = [0.6, 1.8, math.pi]


def kappa(v):
    return math.cos(v) / (2 + math.cos(v))


def holonomy(v0, rho, n=400):
    """psi(2 pi) - psi(0) for psi' = -sin(v) u' along u = rho cos t, v = v0 + rho sin t."""
    f = lambda t: math.sin(v0 + rho * math.sin(t)) * rho * math.sin(t)     # -sin(v) u'
    h = 2 * math.pi / n
    psi = 0.0
    for i in range(n):
        t = i * h
        psi += h / 6 * (f(t) + 4 * f(t + h / 2) + f(t + h))
    return psi


def disc(g, v0, rho, n=80):
    """The integral of g(v) over the disc of radius rho about (0, v0), by the midpoint rule in polar coordinates."""
    rs = (np.arange(n) + 0.5) * rho / n
    ts = (np.arange(2 * n) + 0.5) * math.pi / n
    R, T = np.meshgrid(rs, ts)
    return float((g(v0 + R * np.sin(T)) * R).sum() * (rho / n) * (math.pi / n))


RHOS = np.linspace(0.02, 1.0, 50)
CURVES = []
for v0 in V0S:
    q = []
    for rho in RHOS:
        hol = holonomy(v0, rho)
        assert abs(hol - disc(np.cos, v0, rho)) < 1e-4 * rho * rho
        q.append(hol / disc(lambda v: 2 + np.cos(v), v0, rho))
    q = np.array(q)
    assert np.all(np.abs(q - kappa(v0)) <= 0.3 * RHOS ** 2)
    CURVES.append(q)
assert [round(kappa(v), 4) for v in V0S] == [0.2921, -0.1282, -1.0]

# page units: rho to 3 units per 1, quotient to 1.6 units per 1
SX, SY = 3.0, 1.6
ALT = ("A graph against the radius rho from 0 to 1 with three curves and three dashed horizontal lines. Each curve "
       "starts on its dashed line at rho = 0 and moves slowly away from it as rho grows. The lines are at about "
       "0.29, -0.13 and -1.")


@figure("g3-lgb-small-loop", size=(FULL * 0.8, 2.3), alt=ALT)
def small_loop(a):
    a.aspect = "auto"
    a.axes(0, SX, -1.1 * SY, 0.45 * SY, xlabel=r"\rho", ylabel=r"\Delta / A", xticks=[0.5 * SX, SX],
           xticklabels=["0.5", "1"], yticks=[-SY, -0.5 * SY, kappa(0.6) * SY],
           yticklabels=["-1", "-0.5", "0.29"], origin=(0, -1.1 * SY), zero="")
    for v0, q, col in zip(V0S, CURVES, ("series1", "series2", "series3")):
        a.path([(0, kappa(v0) * SY), (SX, kappa(v0) * SY)], color="muted", width=0.4, dash="dashed")
        a.path([(r * SX, y * SY) for r, y in zip(RHOS, q)], color=col, width=1.1)
    labels = [r"v_0 = 0.6", r"v_0 = 1.8", r"v_0 = \pi"]
    for v0, q, lab, col in zip(V0S, CURVES, labels, ("series1", "series2", "series3")):
        a.label((SX, q[-1] * SY), lab, pos="right", size="footnotesize", color=col)
