"""N11, Chapter 7, fig:ecz-opening. Level lines of the Laplacian and of the mixed derivative of xy log r.

With t = 2 theta the Laplacian is 2 sin t, so its level lines are rays. The mixed derivative is
log r + 1 - sin(t)^2 / 2, so its level line for c is r = exp(c - 1 + sin(t)^2 / 2). Both formulas are checked
against difference quotients.
"""

import math

from mhb.figlib import FULL, figure
from mhb.figlib.tikz import tint


def u(x, y):
    return x * y * math.log(math.hypot(x, y))


def laplacian(t):
    return 2 * math.sin(2 * t)


def level(c, t):
    return math.exp(c - 1 + math.sin(2 * t) ** 2 / 2)


H = 1e-4
for X, Y in ((0.3, 0.2), (-0.5, 0.1), (0.05, 0.07)):
    T, R = math.atan2(Y, X), math.hypot(X, Y)
    assert abs((u(X + H, Y) + u(X - H, Y) + u(X, Y + H) + u(X, Y - H) - 4 * u(X, Y)) / H ** 2 - laplacian(T)) < 1e-4
    C = (u(X + H, Y + H) - u(X + H, Y - H) - u(X - H, Y + H) + u(X - H, Y - H)) / (4 * H * H)
    assert abs(level(C, T) - R) < 1e-4

LEVELS = [i / 2 for i in range(-10, 2)]


def edge(t):
    return 1 / max(abs(math.cos(t)), abs(math.sin(t)))


def polar(r, t):
    return r * math.cos(t), r * math.sin(t)


def shade(c):
    """The share of white for the values between c and c + 1/2: low values are dark."""
    return min(0.97, 0.62 + 0.09 * (c + 2))


ALT = ("Two squares with level lines and shading, dark for low values. (a) Rays from the center: the value is 0 on "
       "the axes, 2 on one diagonal and -2 on the other. (b) Closed curves around the center, one inside the other. "
       "The values go down from 1/2 near the edge through 0, -1 and -2, and the curves shrink to the center.")


@figure("n11-ecz-opening", size=(FULL * 0.9, 2.5), panels=2, aspect="equal", alt=ALT)
def draw(one, two):
    turn = [2 * math.pi * i / 360 for i in range(360)]
    for c in (one, two):
        c.view(-1.18, 1.18, -1.18, 1.18)
    for v in [i / 2 for i in range(-4, 4)]:
        a, b = math.asin(v / 2) / 2, math.asin((v + 0.5) / 2) / 2
        for s, e in ((a, b), (math.pi / 2 - b, math.pi / 2 - a)):
            for h in (0, math.pi):
                arc = [s + h + (e - s) * i / 12 for i in range(13)]
                one.path([(0, 0)] + [polar(edge(t), t) for t in arc], color=None, closed=True,
                         fill=tint("accent", shade(v)), layer=0)
                one.segment((0, 0), polar(edge(s + h), s + h), color="accent", width=0.7)
                one.segment((0, 0), polar(edge(e + h), e + h), color="accent", width=0.7)
    two.path([(-1, -1), (1, -1), (1, 1), (-1, 1)], color=None, closed=True, fill=tint("accent", shade(0.5)), layer=0)
    for v in reversed(LEVELS):
        pts = [polar(min(level(v, t), edge(t)), t) for t in turn]
        two.path(pts, color="accent", width=0.7, closed=True, fill=tint("accent", max(0.1, shade(v - 0.5))), layer=0)
    for c in (one, two):
        c.path([(-1, -1), (1, -1), (1, 1), (-1, 1)], color="ink", width=0.8, closed=True)
    for p, s in (((1.09, 0), "0"), ((0, 1.09), "0"), ((1.09, 1.09), "2"), ((-1.09, 1.09), "-2")):
        one.label(p, s, pos="center", size="footnotesize")
    for v, name in ((0.5, r"\frac12"), (0, "0"), (-0.5, r"-\frac12")):
        two.label(polar(level(v, math.pi / 4), math.pi / 4), name, pos="center", size="scriptsize", halo=True)
