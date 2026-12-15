"""N2, Chapter 12, fig:li-angle-field.

The angle field A(x, y) = (-y, x)/(x^2 + y^2) on the plane without the origin, as arrows of length 0.22 |A| capped at
0.32, so that the arrows near the origin stay readable. The circle C of radius 1.3 runs counterclockwise around the
origin and has the line integral 2 pi. The loop L, a circle of radius 0.5 about (1.6, 1.2), does not go around the
origin and has the line integral 0.

The method: the program computes both line integrals by Simpson's rule and checks that A is closed by central
differences.
"""

import math

import numpy as np

from mhb.figlib import FULL, figure


def A(p):
    x, y = p
    r2 = x * x + y * y
    return np.array([-y / r2, x / r2])


def loop(c, r, n=400):
    h = lambda t: A(c + r * np.array([math.cos(t), math.sin(t)])) @ (r * np.array([-math.sin(t), math.cos(t)]))
    return (h(0) + h(2 * math.pi) + sum((4 if k % 2 else 2) * h(2 * math.pi * k / n) for k in range(1, n))) * (
        2 * math.pi) / (3 * n)


assert abs(loop(np.array([0.0, 0.0]), 1.3) - 2 * math.pi) < 1e-10
assert abs(loop(np.array([1.6, 1.2]), 0.5)) < 1e-8
for p in [(0.7, -0.4), (-1.2, 0.9), (2.0, 1.5)]:
    h = 1e-5
    dq_dx = (A((p[0] + h, p[1]))[1] - A((p[0] - h, p[1]))[1]) / (2 * h)
    dp_dy = (A((p[0], p[1] + h))[0] - A((p[0], p[1] - h))[0]) / (2 * h)
    assert abs(dq_dx - dp_dy) < 1e-6
ALT = ("Arrows on a grid go around the origin counterclockwise; they are long near the origin and short far away. "
       "A circle about the origin is drawn with a direction arrow, and a small circle up and to the right, which "
       "does not enclose the origin, is drawn dashed with its own direction arrow.")


@figure("n2-angle-field", size=(3.6, 2.9), alt=ALT)
def angle(c):
    c.view(-2.3, 2.5, -1.9, 2.0)
    c.segment((-2.2, 0), (2.4, 0), color="light", width=0.4)
    c.segment((0, -1.8), (0, 1.9), color="light", width=0.4)
    for x in np.arange(-2, 2.3, 0.4):
        for y in np.arange(-1.6, 1.9, 0.4):
            if x * x + y * y < 0.01:
                continue
            v = A((x, y))
            L = np.linalg.norm(v)
            s = min(0.22 * L, 0.32) / L
            c.arrow((x, y), (x + s * v[0], y + s * v[1]), color="muted", width=0.5)
    t = np.linspace(0, 2 * math.pi, 181)
    c.curve([(1.3 * math.cos(s), 1.3 * math.sin(s)) for s in t])
    c.arrow((1.3 * math.cos(2.0), 1.3 * math.sin(2.0)), (1.3 * math.cos(2.1), 1.3 * math.sin(2.1)), color="accent",
            width=1.2)
    cen = np.array([1.6, 1.2])
    c.curve([tuple(cen + 0.5 * np.array([math.cos(s), math.sin(s)])) for s in t], color="ink", width=0.8,
            dash="dashed")
    c.arrow(tuple(cen + 0.5 * np.array([math.cos(3.0), math.sin(3.0)])),
            tuple(cen + 0.5 * np.array([math.cos(3.1), math.sin(3.1)])), color="ink", width=0.8)
    c.point((0, 0), r"\mathbf{0}", pos="below left", hollow=True)
    c.label((1.3 * math.cos(-0.7), 1.3 * math.sin(-0.7)), r"C", pos="below right", color="accent", halo=True)
    c.label(tuple(cen + np.array([0.5, -0.4])), r"L", pos="right", halo=True)
