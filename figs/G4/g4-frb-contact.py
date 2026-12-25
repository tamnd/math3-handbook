"""G4, Chapter 11, fig:frb-contact.

The planes ker(dz - y dx) along two lines. (a) Along the x-axis, at x = -2, ..., 2, where y = 0: every plane is
horizontal. (b) Along the line x = 0, z = 0, at y = -2, ..., 2: the plane at (0, y, 0) is spanned by (0, 1, 0)
and (1, 0, y), so it contains the line and has the slope y in the direction of x. It turns about the line as y
grows and is never vertical.

The program checks that the spanning vectors are killed by dz - y dx, that the normal (-y, 0, 1) of each plane
of (b) has a positive z component, and that the angle of the plane with the horizontal is arctan y, which is
below a right angle for every y.
"""

import math

import numpy as np

from g4kit import Scene, patch
from mhb.figlib import FULL, figure

TS = (-2.0, -1.0, 0.0, 1.0, 2.0)
R = 0.32


def theta(p, v):
    return v[2] - p[1] * v[0]


def frame(p):
    e1 = np.array([1.0, 0.0, p[1]])
    return e1 / np.linalg.norm(e1), np.array([0.0, 1.0, 0.0])


A_PTS = [np.array([t, 0.0, 0.0]) for t in TS]
B_PTS = [np.array([0.0, t, 0.0]) for t in TS]
for p in A_PTS + B_PTS:
    e1, e2 = frame(p)
    assert abs(theta(p, e1)) < 1e-12 and abs(theta(p, e2)) < 1e-12
    n = np.cross(e1, e2)
    assert n[2] > 0 and abs(n @ np.array([-p[1], 0.0, 1.0]) / np.linalg.norm([-p[1], 0, 1]) - 1) < 1e-12
    assert abs(math.atan2(math.hypot(n[0], n[1]), n[2]) - math.atan(abs(p[1]))) < 1e-12
for p in A_PTS:
    assert np.allclose(frame(p)[0], (1, 0, 0))
ALT = ("Two panels in space. On the left, five flat horizontal tiles sit on a line running left to right. On the "
       "right, five tiles sit on a line running into the page; each contains the line, the middle one is flat, and "
       "the others tilt more steeply the farther they are from it, one way on one side and the opposite way on the "
       "other, like the blades of a twisted ribbon.")


def axes(s, o, L=0.7):
    o = np.asarray(o, float)
    for k, name in enumerate("xyz"):
        e = np.zeros(3)
        e[k] = L
        s.arrow(o, o + e, color="muted", width=0.5)
        s.ax.label(o + 1.3 * e, name, pos="center", color="muted", size="footnotesize")


@figure("g4-frb-contact", size=(FULL, 2.3), panels=2, view=(-55, 24), share=False, alt=ALT)
def contact(a, b):
    for ax, pts, col in ((a, A_PTS, "series1"), (b, B_PTS, "series2")):
        s = Scene(ax)
        axes(s, (-1.5, -2.6, -0.9) if ax is b else (-2.6, -0.9, -0.6))
        d = np.array([1.0, 0, 0]) if ax is a else np.array([0, 1.0, 0])
        s.curve([-2.6 * d, 2.6 * d], color="ink", width=0.6, bias=-0.02)
        for p in pts:
            e1, e2 = frame(p)
            s.surface(patch(p, e1, e2, R, n=1), color=col, edge=col, width=0.4, k=(0.45, 0.75))
            s.dot(p, r=0.035)
        s.draw()
        for p in pts:
            if ax is b:
                ax.label(p + np.array([0.45, 0.35 if p[1] == 1 else 0.0, 0]), f"y = {int(p[1])}", pos="right", size="scriptsize",
                         color="muted")
