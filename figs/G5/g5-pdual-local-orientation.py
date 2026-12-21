"""G5, Chapter 11, fig:pdual-local-orientation. One generator over a ball gives the local orientations at its points.

The surface M is drawn as the smooth closed curve r(t) = 1.9 + 0.25 cos 3t + 0.15 sin 2t, stretched by 1.5 in x.
The ball B is the disc with centre (0.2, 0) and radius 0.95. The points x = (-0.25, 0.15) and y = (0.6, -0.25) lie
in B, and each carries a small circle of radius 0.2 with an arrow in the counterclockwise sense, the image of mu_B.
The program checks that B lies inside the outline of M, that x and y lie in B together with their small circles,
and that the two small circles do not meet.
"""

import math

import numpy as np

from mhb.figlib import FULL, figure

T = np.linspace(0, 2 * math.pi, 361)
R = 1.9 + 0.25 * np.cos(3 * T) + 0.15 * np.sin(2 * T)
OUT = np.stack([1.5 * R * np.cos(T), R * np.sin(T)], axis=1)
BC, BR = np.array([0.2, 0.0]), 0.95
X, Y, r = np.array([-0.25, 0.15]), np.array([0.6, -0.25]), 0.2


def in_m(p):
    t = math.atan2(p[1], p[0] / 1.5)
    rad = 1.9 + 0.25 * math.cos(3 * t) + 0.15 * math.sin(2 * t)
    return (p[0] / 1.5) ** 2 + p[1] ** 2 < rad ** 2


A = np.linspace(0, 2 * math.pi, 73)
assert all(in_m(BC + BR * np.array([math.cos(a), math.sin(a)])) for a in A)
assert np.linalg.norm(X - BC) + r < BR and np.linalg.norm(Y - BC) + r < BR
assert np.linalg.norm(X - Y) > 2 * r

ALT = ("A rounded blob labelled M stands for a surface. Inside it a shaded disc B carries the class mu B. Two points "
       "x and y of the disc each have a small circle round them with an arrow turning counterclockwise, labelled mu "
       "x and mu y. The two arrows turn the same way.")


@figure("g5-pdual-local-orientation", size=(FULL * 0.75, 2.1), alt=ALT)
def plot(c):
    c.path(OUT, color="ink", width=0.9, closed=True)
    c.region(np.array([BC + BR * np.array([math.cos(a), math.sin(a)]) for a in A]), color="accent", k=0.8,
             edge="accent", width=0.8)
    for p, name in ((X, "x"), (Y, "y")):
        c.arc(p, r, 20, 340, color="accent", width=1.1, arrow="->")
        c.point(p, r=1.5)
        c.label(p + np.array([r + 0.02, 0]), name, pos="right", size="footnotesize", gap=1.0)
    c.label(X + np.array([-0.05, r]), r"\mu_x", pos="above", size="footnotesize", color="accent")
    c.label(Y + np.array([0.05, -r]), r"\mu_y", pos="below", size="footnotesize", color="accent")
    c.label(BC + np.array([0.68, 0.68]), r"B, \ \mu_B", pos="above right", size="footnotesize", color="accent")
    c.label((-2.6, 1.35), "M", pos="center", size="footnotesize")
    c.view(-3.3, 3.3, -2.15, 2.15)
