"""N11, Chapter 9, fig:edg-oscillation. The band of values of r^(1/2) cos(theta) in balls with the radii 4^-j."""

import math

from mhb.figlib import FULL, figure


def u(x, y):
    return x / math.hypot(x, y) ** 0.5


for J in range(5):
    BALL = [u(4.0 ** -J * s * math.cos(t), 4.0 ** -J * s * math.sin(t)) for s in (0.3, 0.7, 1.0)
            for t in (math.pi * i / 30 for i in range(60))]
    assert abs(max(BALL) - 2.0 ** -J) < 1e-9 and abs(min(BALL) + 2.0 ** -J) < 1e-9

ALT = ("The graph of the solution along the first axis, with a vertical tangent at 0. Five boxes around the origin, "
       "one inside the other. Each box touches the graph with two corners. Each is a quarter as wide and half as "
       "high as the one before.")


@figure("n11-edg-oscillation", size=(FULL * 0.75, 2.5), aspect="auto", alt=ALT)
def draw(c):
    c.axes(-1, 1, -1, 1, xlabel="x_1", ylabel="u", xticks=(), yticks=(), zero="", over=0.12)
    for v, name in ((-1, "-1"), (-0.25, r"-\frac14"), (0.25, r"\frac14"), (1, "1")):
        c.path([(v, -1), (v, -1.04)], color="ink", width=0.8)
        c.label((v, -1.04), name, pos="below")
    for v, name in ((-1, "-1"), (-0.5, r"-\frac12"), (0.5, r"\frac12"), (1, "1")):
        c.path([(-1, v), (-1.02, v)], color="ink", width=0.8)
        c.label((-1.02, v), name, pos="left")
    for j in range(5):
        a, b = 4.0 ** -j, 2.0 ** -j
        c.polygon([(-a, -b), (a, -b), (a, b), (-a, b)], color="ink", width=0.8)
    pts = [(s * abs(s), s) for s in (-1 + i / 60 for i in range(121))]
    c.path(pts, color="accent", width=1.4)
