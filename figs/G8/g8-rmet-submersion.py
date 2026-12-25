"""G8, Chapter 1, fig:rmet-submersion.

The Riemannian submersion pi(x, y, z) = (r, z) with r = sqrt(x^2 + y^2) from R^3 without the z-axis onto the half-plane
r > 0. Left: the fibre through p = (1.5, 0, 0.6), a circle about the axis, and at p and at the point p' of the angle
100 degrees the horizontal planes, spanned by the unit vectors e_r and e_z, with the unit circle scaled to the radius
0.45 and the horizontal lifts of one vector w = 0.45 (cos 35, sin 35). Right: the base with q = pi(p) = (1.5, 0.6),
the vector w and the circle of the radius 0.45.

The program checks by differences that dpi maps the lifts at both points to w and that the tangent of the fibre goes to
0 and is orthogonal to e_r and e_z.
"""

import math

import numpy as np

from mhb.figlib import FULL, figure
from rmetkit import Scene

R0, Z0, RHO = 1.5, 0.6, 0.45
W = RHO * np.array([math.cos(math.radians(35)), math.sin(math.radians(35))])
ANG = [math.radians(-10), math.radians(100)]


def pi(p):
    return np.array([math.hypot(p[0], p[1]), p[2]])


def frame(t):
    er, ez = np.array([math.cos(t), math.sin(t), 0.0]), np.array([0.0, 0.0, 1.0])
    return R0 * er + Z0 * ez, er, ez


for t in ANG:
    p, er, ez = frame(t)
    lift = W[0] * er + W[1] * ez
    h = 1e-6
    assert np.allclose((pi(p + h * lift) - pi(p - h * lift)) / (2 * h), W, atol=1e-8)
    fib = np.array([-math.sin(t), math.cos(t), 0.0])
    assert np.allclose((pi(p + h * fib) - pi(p - h * fib)) / (2 * h), 0, atol=1e-8)
    assert abs(fib @ er) + abs(fib @ ez) < 1e-12
TS = np.linspace(0, 2 * math.pi, 73)
ALT = ("Two panels. On the left, a vertical axis with a circle around it. At two points of the circle stands a square "
       "patch at a right angle to the circle, with a small circle and an arrow in it. On the right, a half-plane with "
       "one point, one small circle of the same size and one arrow.")


@figure("g8-rmet-submersion", size=(FULL, 2.3), panels=2, ratios=(1.5, 1), share=False, view=(-50, 22), alt=ALT)
def submersion(a, b):
    s = Scene(a)
    s.curve([(0, 0, -0.6), (0, 0, 1.7)], color="muted", width=0.5)
    s.curve([(R0 * math.cos(t), R0 * math.sin(t), Z0) for t in TS], color="series1", width=1.1)
    for t in ANG:
        p, er, ez = frame(t)
        k = 0.62
        quad = np.array([[p + x * er + y * ez for y in (-k, 0, k)] for x in (-k, 0, k)])
        s.surface(quad, color="series3", edge="series3", width=0.1, k=(0.75, 0.85), opacity=0.8)
        s.curve([p + RHO * (math.cos(u) * er + math.sin(u) * ez) for u in TS], color="series3", width=0.9, bias=0.3)
        s.arrow(p, p + W[0] * er + W[1] * ez, bias=0.4, color="series2", width=1.0)
        s.dot(p, r=0.04, bias=0.5)
    s.draw()
    for t, n, pos in ((ANG[0], "p", "below left"), (ANG[1], "p'", "below right")):
        a.label(frame(t)[0], n, pos=pos, size="footnotesize", gap=3)
    a.label((0, 0, 1.7), "z", pos="right", size="footnotesize")
    a.label((-R0 * 0.7071, -R0 * 0.7071, Z0), r"\pi^{-1}(q)", pos="below left", size="footnotesize", color="series1")
    b.camera = None
    b.region([(0, -0.6), (2.6, -0.6), (2.6, 1.7), (0, 1.7)], color="series3", k=0.9)
    b.axes(0, 2.6, -0.6, 1.7, xlabel="r", ylabel="z", xticks=(), yticks=(), zero="", over=0.2)
    q = np.array([R0, Z0])
    b.path([q + RHO * np.array([math.cos(u), math.sin(u)]) for u in TS], color="series3", width=0.9, closed=True)
    b.arrow(q, q + W, color="series2", width=1.0)
    b.point(q, r=1.5)
    b.label(q, "q", pos="below left", size="footnotesize")
    b.label(q + W, "w", pos="above right", size="footnotesize", color="series2")
