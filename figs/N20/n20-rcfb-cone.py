"""N20, Chapter 4, fig:rcfb-cone. A set, a cone at one of its points and a Lipschitz graph through a part of it.

T is the horizontal axis and the opening is 0.6. The program checks that the part of the set in the disc lies in the cone, that the
graph has the Lipschitz constant 0.5, and that the other part is off the graph and off the cone.
"""

import math

import numpy as np

from mhb.figlib import FULL, figure

A, R = 0.6, 1.25


def g(x):
    return 0.32 * math.sin(1.4 * x) + 0.03 * x * x


PIECES = [(-2.3, -1.75), (-1.5, -1.0), (-0.8, -0.35), (-0.15, 0.3), (0.55, 0.8), (1.0, 1.55), (1.9, 2.3)]
ON = [[(x, g(x)) for x in np.linspace(a, b, 25)] for a, b in PIECES]
OFF = [[(0.35 + 0.12 * math.sin(6 * t), 1.38 + 0.6 * t) for t in np.linspace(0, 1, 25)],
       [(-0.6 + 0.8 * t, -1.45 - 0.35 * t * t) for t in np.linspace(0, 1, 25)]]
assert g(0) == 0
xs = np.linspace(-2.5, 2.5, 2001)
assert max(abs((g(b) - g(a)) / (b - a)) for a, b in zip(xs, xs[1:])) < 0.61
for p in ON:
    for x, y in p:
        if math.hypot(x, y) < R:
            assert abs(y) <= A * abs(x) + 1e-12
for p in OFF:
    for x, y in p:
        assert math.hypot(x, y) > R and abs(y) > A * abs(x)
ALT = ("A shaded double cone with its axis horizontal and its tip at a point x. A circle is drawn around x. Seven pieces of a "
       "wavy curve go from left to right through x and stay in the cone inside the circle. A thin dashed graph joins them. "
       "Two more pieces lie outside the circle, above and below the cone, and the graph misses them.")


@figure("n20-rcfb-cone", size=(FULL * 0.85, 2.7), alt=ALT)
def draw(c):
    e = 2.5
    for s in (-1, 1):
        c.region([(0, 0), (s * e, A * e), (s * e, -A * e)], color="accent", k=0.86)
        c.segment((-s * e, -A * e), (s * e, A * e), color="muted", width=0.5) if s == 1 else \
            c.segment((-e, A * e), (e, -A * e), color="muted", width=0.5)
    c.circle((0, 0), R, color="muted", width=0.7)
    c.path([(x, g(x)) for x in np.linspace(-e, e, 160)], color="ink", width=0.6, dash="dashed")
    for p in ON + OFF:
        c.path(p, color="accent", width=1.8)
    c.point((0, 0), r=2.2)
    c.label((0, 0), "x", pos="above", gap=6)
    c.label((-1.95, 0.62), "X(x, T, a)", pos="center")
    c.label((R * math.cos(-0.95), R * math.sin(-0.95)), "B(x, r_x)", pos="below right", gap=3)
    c.label((0.5, 1.75), "E", pos="right", color="accent", gap=5)
    c.label((e, g(e)), r"\operatorname{graph}(\varphi)", pos="right", gap=3)
