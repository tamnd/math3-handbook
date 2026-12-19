"""N2, Chapter 4, fig:tot-bad-function.

The graph of f(x, y) = xy/(x^2 + y^2) over the unit disc, without the origin. In polar coordinates f is
(1/2) sin 2 theta, so over each ray from the origin the graph is a horizontal segment. The figure draws these
segments for 32 directions and the curve of the graph over the unit circle. The
segments over the axes lie at the height 0.

The method: the program checks the polar form of f at the points that it draws, and checks that the heights run from
-1/2 to 1/2, with the largest value at theta = pi/4 and the smallest at theta = -pi/4.
"""

import math

import numpy as np

from mhb.figlib import figure


def f(x, y):
    return x * y / (x * x + y * y)


ANGLES = np.linspace(0, 2 * math.pi, 32, endpoint=False)
for t in ANGLES:
    for r in (0.1, 0.5, 1.0):
        assert abs(f(r * math.cos(t), r * math.sin(t)) - 0.5 * math.sin(2 * t)) < 1e-12
assert abs(f(1, 1) - 0.5) < 1e-12 and abs(f(1, -1) + 0.5) < 1e-12
FINE = np.linspace(0, 2 * math.pi, 241)
ALT = ("A view in space of the graph of xy over x squared plus y squared on the unit disc. It is made of horizontal "
       "segments that start on the z axis and go out along rays, each at its own height between -1/2 and 1/2, and of a "
       "wavy closed curve over the unit circle, which rises and falls twice. The segments over the x and y axes are "
       "drawn thick at height 0. Around the z axis the segments climb and fall like the steps of a spiral stair.")


@figure("n2-bad-function", size=(3.6, 2.8), view=(-60, 24), alt=ALT)
def bad(c):
    c.axes3((1.4, 1.4, 0.95), labels=("x", "", "z"))
    c.label((0, 1.4, 0), "y", pos=-45, color="muted", gap=7)
    c.segment3((0, 0, -0.6), (0, 0, 0), color="muted", width=0.5)
    for r in (1.0,):
        c.path([(r * math.cos(t), r * math.sin(t), 0.5 * math.sin(2 * t)) for t in FINE], color="muted",
               width=0.5)
    for t in ANGLES:
        h = 0.5 * math.sin(2 * t)
        axis = abs(h) < 1e-9
        c.segment((0, 0, h), (math.cos(t), math.sin(t), h), color="ink" if axis else "accent",
                  width=1.1 if axis else 0.6)
    q = 0.25 * math.pi
    c.label((math.cos(q), math.sin(q), 0.5), r"\tfrac12", pos="above", size="small")
    c.label((math.cos(-q), math.sin(-q), -0.5), r"-\tfrac12", pos="below", size="small")
