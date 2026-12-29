"""F11, Chapter 8, fig:scir-degree. Four maps of the circle, drawn as loops in the target circle.

Four copies of the target circle in a row. In the first, the constant map is a dot at base. In the second, the
identity goes once around counterclockwise. In the third, m_2 goes twice around, drawn as a curve with two turns
whose radius grows a little so that both turns show. In the fourth, m_{-1} goes once around clockwise. Below each
is its degree. The program computes the winding number of each drawn curve around the center from the sum of its
angle steps, and checks that it is 0, 1, 2 and -1.
"""

import math

import numpy as np

from mhb.figlib import figure

W, H = 5.0, 1.75
R = 0.4
CENTERS = [np.array([0.7 + 1.2 * i, 1.0]) for i in range(4)]
DEGS = [0, 1, 2, -1]


def image(i, d):
    """The image of the map of degree d, as points; for d = 0 one point."""
    c = CENTERS[i]
    if d == 0:
        return np.array([c + np.array([R + 0.12, 0.0])])
    t = np.linspace(0, 1, 241)
    a = 2 * math.pi * d * t
    r = R - 0.07 + 0.14 * t if abs(d) > 1 else np.full_like(t, R)
    return np.stack([c[0] + r * np.cos(a), c[1] + r * np.sin(a)], axis=1)


def winding(pts, c):
    if len(pts) < 2:
        return 0
    ang = np.unwrap(np.arctan2(pts[:, 1] - c[1], pts[:, 0] - c[0]))
    return round((ang[-1] - ang[0]) / (2 * math.pi))


IMAGES = [image(i, d) for i, d in enumerate(DEGS)]
assert [winding(p, CENTERS[i]) for i, p in enumerate(IMAGES)] == DEGS
assert all(CENTERS[i + 1][0] - CENTERS[i][0] > 2 * (R + 0.12) + 0.1 for i in range(3))   # the circles keep apart

ALT = ("Four circles in a row. In the first a single dot at base, degree 0. In the second a loop once around "
       "counterclockwise, degree 1. In the third a loop twice around, degree 2. In the fourth a loop once around "
       "clockwise, degree minus 1.")


@figure("f11-scir-degree", size=(W, H), alt=ALT)
def degree(c):
    c.view(0, W, 0, H)
    names = [r"\mathrm{const}", r"\mathrm{id}", "m_2", "m_{-1}"]
    for i, d in enumerate(DEGS):
        ctr = CENTERS[i]
        c.circle(ctr, R + 0.12, color="light", width=0.5)
        pts = IMAGES[i]
        if d == 0:
            c.point(pts[0], r=2.4, color="accent")
        else:
            c.curve(pts, width=1.1)
            k = int(len(pts) * 0.3)
            c.arrow(pts[k - 6], pts[k], color="accent", width=1.1)
        if d != 0:
            c.point(ctr + np.array([R + 0.12, 0.0]), r=1.4)
        c.label(ctr + np.array([0, R + 0.14]), names[i], pos="above", size="footnotesize")
        c.label(ctr - np.array([0, R + 0.14]), r"\deg = %d" % d, pos="below", size="footnotesize")
