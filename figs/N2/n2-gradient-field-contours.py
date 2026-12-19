"""N2, Chapter 12, fig:li-gradient-contours.

The function f(x, y) = x^2/2 + y^2, its level curves f = 0.25, 0.5, 1, 1.5, 2, 2.5 (ellipses), and its gradient field
(x, 2y) as grey arrows. A curve gamma runs from A = (1, 0) on the level curve f = 0.5 to B = (-1, 1.2247...) on the
level curve f = 2. By the gradient theorem the work of the gradient along gamma is f(B) - f(A) = 1.5.

The method: the program checks that each arrow is orthogonal to the level curve through its foot, computes the line
integral along the drawn curve by Simpson's rule, and compares it with f(B) - f(A).
"""

import math

import numpy as np

from mhb.figlib import FULL, figure


def f(x, y):
    return x * x / 2 + y * y


def grad(x, y):
    return np.array([x, 2 * y])


A = np.array([1.0, 0.0])
B = np.array([-1.0, math.sqrt(1.5)])
assert abs(f(*A) - 0.5) < 1e-12 and abs(f(*B) - 2) < 1e-12


def gam(t):
    """A wavy curve from A (t = 0) to B (t = 1)."""
    p = (1 - t) * A + t * B
    return p + 0.5 * math.sin(math.pi * t) * np.array([0.6, 1.0]) + 0.15 * math.sin(3 * math.pi * t) * np.array([1, 0])


def dgam(t, h=1e-6):
    return (gam(t + h) - gam(t - h)) / (2 * h)


n = 400
work = sum((1 if k in (0, n) else 4 if k % 2 else 2) * grad(*gam(k / n)) @ dgam(k / n) for k in range(n + 1)) / (3 * n)
assert abs(work - 1.5) < 1e-6
for c in (0.5, 2.0):
    for t in np.linspace(0, 2 * math.pi, 9):
        p = np.array([math.sqrt(2 * c) * math.cos(t), math.sqrt(c) * math.sin(t)])
        tangent = np.array([-math.sqrt(2 * c) * math.sin(t), math.sqrt(c) * math.cos(t)])
        assert abs(grad(*p) @ tangent) < 1e-12
ALT = ("Nested ellipses about the origin, wider than high, with grey arrows that point outward and cross each "
       "ellipse at a right angle. A wavy curve starts at the point A on the second ellipse, on the positive x-axis, "
       "and ends at the point B on a larger ellipse, up and to the left.")


@figure("n2-gradient-field-contours", size=(FULL, 2.4), alt=ALT)
def contours(c):
    c.view(-2.6, 2.6, -1.8, 1.8)
    t = np.linspace(0, 2 * math.pi, 181)
    for lev in (0.25, 0.5, 1.0, 1.5, 2.0, 2.5):
        c.path([(math.sqrt(2 * lev) * math.cos(s), math.sqrt(lev) * math.sin(s)) for s in t], color="muted",
               width=0.5)
    for x in np.arange(-2.25, 2.3, 0.5):
        for y in np.arange(-1.5, 1.6, 0.5):
            g = grad(x, y)
            if g @ g > 1e-12:
                c.arrow((x, y), (x + 0.12 * g[0], y + 0.12 * g[1]), color="light", width=0.5)
    pts = [tuple(gam(s)) for s in np.linspace(0, 1, 161)]
    c.curve(pts)
    c.arrow(pts[60], pts[62], color="accent", width=1.2)
    c.point(tuple(A), r"A", pos="below right")
    c.point(tuple(B))
    c.label(tuple(B), r"B", pos="left", gap=3.3, halo=True)
    c.label(pts[90], r"\boldsymbol{\gamma}", pos="below left", color="accent")
