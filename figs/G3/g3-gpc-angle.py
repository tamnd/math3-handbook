"""G3, Chapter 2, fig:gpc-angle.

Left: the Euler spiral beta(s) = (int_0^s cos(u^2/2) du, int_0^s sin(u^2/2) du) for -3.5 <= s <= 3.5, with its
unit tangent e(s^2/2) at s = -2, -1, 0, 1, 2. Right: its angle function theta(s) = s^2/2, with the level pi and the
parameters s = +-sqrt(2 pi) where the tangent is (-1, 0).

The method: the program integrates the spiral by the trapezoid rule on a fine grid, checks that the computed signed
curvature is s (ex:gpc-clothoid), that the tangent at sqrt(2 pi) is (-1, 0), and that the curve at s = 60 is within
0.02 of the limit point (sqrt(pi)/2, sqrt(pi)/2) of the Fresnel integrals.
"""

import math

import numpy as np

from mhb.figlib import FULL, figure


def spiral(s1, n=20000):
    """The points of the Euler spiral on [0, s1] (or [s1, 0]) by the trapezoid rule."""
    u = np.linspace(0, s1, n + 1)
    th = u * u / 2
    dx = (np.cos(th[1:]) + np.cos(th[:-1])) / 2 * np.diff(u)
    dy = (np.sin(th[1:]) + np.sin(th[:-1])) / 2 * np.diff(u)
    return u, np.concatenate([[0], np.cumsum(dx)]), np.concatenate([[0], np.cumsum(dy)])


U, X, Y = spiral(3.5)
UM, XM, YM = spiral(-3.5)
PTS = [(x, y) for x, y in zip(XM[::-40], YM[::-40])] + [(x, y) for x, y in zip(X[40::40], Y[40::40])]


def at(s):
    u, x, y = spiral(s, 4000)
    return np.array([x[-1], y[-1]])


for s in (0.5, 1.0, 2.0):
    h = 1e-3
    a, b, c = at(s - h), at(s), at(s + h)
    d1, d2 = (c - a) / (2 * h), (c - 2 * b + a) / h ** 2
    assert abs((d1[0] * d2[1] - d1[1] * d2[0]) / np.linalg.norm(d1) ** 3 - s) < 1e-3
r = math.sqrt(2 * math.pi)
assert np.allclose([math.cos(r * r / 2), math.sin(r * r / 2)], [-1, 0])
_, xl, yl = spiral(60.0, 600000)
assert np.linalg.norm([xl[-1] - math.sqrt(math.pi) / 2, yl[-1] - math.sqrt(math.pi) / 2]) < 0.02

MARKS = (-2, -1, 0, 1, 2)
SX, SY = 0.6, 0.35       # page units per unit of s and of theta in the right panel
ALT = ("Two panels. Left: a curve shaped like an S that winds into a point at its upper right end and into the "
       "mirror point at its lower left end, with five tangent arrows. Right: the upward parabola theta = s^2/2 for s "
       "from -3.5 to 3.5, with a dashed horizontal line at the height pi that it crosses at s about -2.51 and 2.51.")


@figure("g3-gpc-angle", size=(FULL, 2.6), panels=2, share=False, ratios=(1, 1.1), alt=ALT)
def angle(a, b):
    a.path(PTS, color="ink", width=1.1)
    for s in MARKS:
        p = at(s) if s else np.zeros(2)
        a.arrow(p, p + 0.35 * np.array([math.cos(s * s / 2), math.sin(s * s / 2)]), color="accent", width=0.9)
        a.point(p, r=1.2)
    a.label(at(2), "s = 2", pos="right", size="footnotesize")
    a.label(np.zeros(2), "s = 0", pos="below right", size="footnotesize")
    b.axes(-3.6 * SX, 3.6 * SX, 0, 6.5 * SY, xlabel="s", ylabel=r"\theta", xticks=[-3 * SX, -2 * SX, -1 * SX, SX,
           3 * SX], xticklabels=["-3", "-2", "-1", "1", "3"], yticks=[math.pi * SY],
           yticklabels=[r"\pi"], halo=True)
    ss = np.linspace(-3.5, 3.5, 200)
    b.path([(SX * s, SY * s * s / 2) for s in ss if s * s / 2 <= 6.4], color="accent", width=1.1)
    b.segment((-3.6 * SX, math.pi * SY), (3.6 * SX, math.pi * SY), color="muted", width=0.6, dash="dashed")
    for s in (-r, r):
        b.point((SX * s, SY * math.pi), r=1.3)
        b.segment((SX * s, 0), (SX * s, SY * math.pi), color="muted", width=0.5, dash="dotted")
    b.label((SX * r, 0), r"\sqrt{2\pi}", pos="below", size="footnotesize")
