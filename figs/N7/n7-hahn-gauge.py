"""N7, Chapter 4, fig:hahn-gauge. The level sets of the gauge of a triangle.

C is the triangle with the corners (-1, -1), (2, -1) and (-1, 2), given by x >= -1, y >= -1 and x + y <= 1. Its gauge
is p_C(x, y) = max(-x, -y, x + y). The level set p_C = t is the triangle tC. The point x = (1, 1/2) has p_C(x) = 3/2,
and the ray from 0 through x leaves C at (2/3, 1/3). The program checks the formula against the definition by bisection
on many points, and the two facts about x.
"""

from mhb.figlib import figure

CORNERS = [(-1.0, -1.0), (2.0, -1.0), (-1.0, 2.0)]


def inside(x, y):
    return x >= -1 - 1e-12 and y >= -1 - 1e-12 and x + y <= 1 + 1e-12


def gauge(x, y):
    return max(-x, -y, x + y)


def gauge_by_definition(x, y):
    lo, hi = 0.0, 100.0
    for _ in range(80):
        mid = (lo + hi) / 2
        if inside(x / mid, y / mid):
            hi = mid
        else:
            lo = mid
    return hi


for i in range(-12, 13):
    for j in range(-12, 13):
        if (i, j) != (0, 0):
            x, y = i / 4, j / 4
            assert abs(gauge(x, y) - gauge_by_definition(x, y)) < 1e-9
X = (1.0, 0.5)
assert gauge(*X) == 1.5 and gauge(2 / 3, 1 / 3) == 1.0
assert gauge(1, 1) == 2 and gauge(-1, -1) == 1                       # p_C(x) and p_C(-x) differ

LEVELS = [0.5, 1.0, 1.5]
STYLE = {0.5: ("dashed", 0.7), 1.0: ("solid", 1.0), 1.5: ("dotted", 0.9)}

ALT = ("Three triangles around the origin, each a scaled copy of the next: the level sets of the gauge at the values "
       "1/2, 1 and 3/2. The middle one, shaded, is the triangle C with the corners (-1, -1), (2, -1) and (-1, 2). A "
       "dot marks v = (1, 1/2) on the outer triangle, and a ray from the origin to v crosses the edge of C at "
       "(2/3, 1/3).")


LABEL_X = {0.5: 0.55, 1: 0.8, 1.5: 1.3}
LABEL = {0.5: r"p_C = \tfrac12", 1: "p_C = 1", 1.5: r"p_C = \tfrac32"}


@figure("n7-hahn-gauge", size=(2.8, 2.8), aspect="equal", alt=ALT)
def gauge_levels(c):
    c.view(-1.8, 3.3, -2.1, 3.3)
    c.path([(-1.7, 0), (3.2, 0)], color="muted", width=0.4)
    c.path([(0, -2.0), (0, 3.2)], color="muted", width=0.4)
    c.region(CORNERS, color="series1", k=0.82)
    for t in LEVELS:
        dash, width = STYLE[t]
        c.path([(t * x, t * y) for x, y in CORNERS], color="series1", width=width, dash=dash, closed=True)
        c.label((LABEL_X[t], -t), LABEL[t], pos="below",
                size="scriptsize", color="series1", gap=2)
    c.segment((0, 0), X, color="ink", width=0.7)
    c.point((2 / 3, 1 / 3), r=1.3, hollow=True)
    c.point(X, r=1.5)
    c.point((0, 0), r=1.2)
    c.label(X, "v", pos="above right", size="footnotesize", gap=2)
    c.label((-0.78, 0.4), "C", pos="center", size="footnotesize")
