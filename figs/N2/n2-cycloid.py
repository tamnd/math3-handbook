"""N2, Chapter 3, fig:cur-cycloid.

The cycloid gamma(t) = (t - sin t, 1 - cos t) for 0 <= t <= 4 pi, two arches with cusps on the x-axis. The wheel of
radius 1 is drawn at t = 2.2 with its centre (2.2, 1), the radius to the point gamma(2.2) on the rim, and the velocity
(1 - cos t, sin t) at that point, scaled by 0.6.

The method: the program checks that the point gamma(2.2) lies on the wheel, that the speed is 2|sin(t/2)|, and that
the velocity is orthogonal to the segment from the point of contact (2.2, 0) to gamma(2.2).
"""

import math

import numpy as np

from mhb.figlib import FULL, figure

T0 = 2.2


def gamma(t):
    return np.array([t - math.sin(t), 1 - math.cos(t)])


def vel(t):
    return np.array([1 - math.cos(t), math.sin(t)])


CURVE = [gamma(t) for t in np.linspace(0, 4 * math.pi, 401)]
P, C, G = gamma(T0), np.array([T0, 1.0]), np.array([T0, 0.0])
assert abs(np.linalg.norm(P - C) - 1) < 1e-12
assert abs(np.linalg.norm(vel(T0)) - 2 * abs(math.sin(T0 / 2))) < 1e-12
assert abs(np.dot(vel(T0), P - G)) < 1e-12
ALT = ("Two arches of a cycloid above a horizontal line, each of width 2 pi and height 2, with sharp points where they "
       "touch the line at 0, 2 pi and 4 pi. On the first arch a circle of radius 1 stands on the line, with its "
       "centre marked, a radius to a point on the rim that lies on the arch, and an arrow at that point showing the "
       "velocity along the arch.")


@figure("n2-cycloid", size=(FULL, 1.7), alt=ALT)
def cycloid(c):
    c.axes(-0.3, 4 * math.pi + 0.3, 0, 2.3, xticks=(math.pi, 2 * math.pi, 3 * math.pi, 4 * math.pi),
           xticklabels=(r"\pi", r"2\pi", r"3\pi", r"4\pi"), yticks=(1, 2))
    c.circle(C, 1, color="muted", width=0.8)
    c.segment(C, P, color="muted", width=0.6)
    c.point(C, r=1.2, color="muted")
    c.curve(CURVE)
    c.arrow(P, P + 0.6 * vel(T0), color="ink", width=0.9)
    c.point(P, r"\boldsymbol{\gamma}(t)", pos="above left")
    c.point(G, r=1.2, color="muted")
