"""N7, Chapter 4, fig:hahn-opening. The unit balls of three norms on the plane and their supporting lines at (1, 0).

The functional f(t, 0) = t on the first axis has the norm 1 for the norms ||.||_1, ||.||_2 and ||.||_inf. An extension
F(x, y) = x + c y has the norm 1 exactly when the line F = 1 touches the unit ball at (1, 0) and leaves the ball on one
side. This happens for each c in [-1, 1] with ||.||_1, and only for c = 0 with ||.||_2 and ||.||_inf. The program
checks on many points of each unit circle that max F = 1 for these c, and that max F > 1 for c just outside.
"""

import math

from mhb.figlib import FULL, figure

N = 720
CIRCLE = [(math.cos(2 * math.pi * i / N), math.sin(2 * math.pi * i / N)) for i in range(N)]


def sphere(norm):
    return [(x / norm(x, y), y / norm(x, y)) for x, y in CIRCLE]


NORMS = {
    "1": lambda x, y: abs(x) + abs(y),
    "2": lambda x, y: math.hypot(x, y),
    "inf": lambda x, y: max(abs(x), abs(y)),
}
CS = {"1": [-1, -0.5, 0, 0.5, 1], "2": [0], "inf": [0]}


def top(name, c):
    pts = sphere(NORMS[name]) + ([(1, 1), (1, -1)] if name == "inf" else [])
    return max(x + c * y for x, y in pts)


for name, cs in CS.items():
    for c in cs:
        assert abs(top(name, c) - 1) < 1e-12
    for c in (min(cs) - 0.05, max(cs) + 0.05):
        assert top(name, c) > 1 + 1e-4

ALT = ("Three panels, each with the unit ball of a norm in the plane and the point (1, 0) marked. Left, the square on "
       "its corner for the norm with index 1; five lines pass through the corner (1, 0): the "
       "vertical line, two lines of slope 1 and -1, and two grey lines of slope 2 and -2. Each leaves the square on one "
       "side. Middle, the circle, with the one vertical tangent line x = 1. Right, the "
       "square with sides parallel to the axes, with the one line x = 1 that contains its right side.")


def panel(c, name, caption):
    c.view(-1.35, 1.75, -1.4, 1.4)
    c.path([(-1.3, 0), (1.7, 0)], color="muted", width=0.4)
    c.path([(0, -1.3), (0, 1.3)], color="muted", width=0.4)
    if name == "inf":
        ball = [(1, -1), (1, 1), (-1, 1), (-1, -1)]
    else:
        ball = sphere(NORMS[name])
    c.region(ball, color="series1", k=0.82, edge="series1", width=0.9)
    for s in CS[name]:
        colour = "series2" if s in (-1, 1) or name != "1" else "muted"
        if s == 0:
            c.segment((1, -1.3), (1, 1.3), color="series2", width=0.9)
        else:
            c.segment((1 - s * 1.3, 1.3), (1 + s * 1.3, -1.3), color=colour, width=0.7)
    c.point((1, 0), r=1.5)
    if name == "1":
        c.label((0.78, -0.13), "(1, 0)", pos="left", size="scriptsize", gap=0)
    else:
        c.label((1, 0), "(1, 0)", pos="below right", size="scriptsize", gap=2)
    c.caption = caption


@figure("n7-hahn-opening", size=(FULL, 1.95), panels=3, share=True, aspect="equal", alt=ALT)
def opening(a, b, d):
    panel(a, "1", r"$\lVert \cdot \rVert_1$")
    panel(b, "2", r"$\lVert \cdot \rVert_2$")
    panel(d, "inf", r"$\lVert \cdot \rVert_\infty$")
