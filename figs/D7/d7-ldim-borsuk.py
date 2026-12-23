"""D7, Chapter 8, fig:ldim-borsuk. A hexagon in three parts of smaller diameter, and the map from x to x tensor x.

The method: the hexagon has opposite sides at distance 1. Each part is a pentagon with the center, two middle points of
sides and two corners, and its diameter is the largest distance of its corners. For a unit vector x = (cos t, sin t) the
point x tensor x is (1 + cos 2t, sin 2t, sin 2t, 1 - cos 2t) / 2, so it moves on a circle with the angle 2t.
"""

from itertools import combinations
from math import cos, dist, pi, sin, sqrt

from mhb.figlib import FULL, figure

R = 1 / sqrt(3)
CORNER = [(R * cos(pi / 6 + k * pi / 3), R * sin(pi / 6 + k * pi / 3)) for k in range(6)]


def middle(k):
    (a, b), (c, d) = CORNER[k % 6], CORNER[(k + 1) % 6]
    return ((a + c) / 2, (b + d) / 2)


assert abs(dist(middle(0), middle(3)) - 1) < 1e-12
PARTS = [[(0.0, 0.0), middle(k), CORNER[(k + 1) % 6], CORNER[(k + 2) % 6], middle(k + 2)] for k in (0, 2, 4)]


def diameter(q):
    return max(dist(a, b) for a, b in combinations(q, 2))


assert all(abs(diameter(q) - sqrt(3) / 2) < 1e-12 for q in PARTS)
assert abs(dist(middle(0), middle(2)) - sqrt(3) / 2) < 1e-12


def tensor(t):
    x = (cos(t), sin(t))
    return [a * b for a in x for b in x]


T = pi / 9
assert dist(tensor(T), tensor(T + pi)) < 1e-12
assert abs(dist(tensor(T), tensor(T + pi / 2)) - sqrt(2)) < 1e-12
assert all(dist(tensor(T), tensor(T + k * pi / 90)) <= sqrt(2) + 1e-12 for k in range(180))
ALT = ("Left: a regular hexagon cut into three equal parts by segments from the center to the middle points of three sides. A "
       "dashed segment joins two of these points. Middle: a circle with a vector x, the opposite vector and the vector y "
       "perpendicular to x. Right: a circle where x and its opposite have the same image, and the image of y is the "
       "opposite point.")


def big(u):
    """The hexagon is drawn 1.7 times larger than the unit of the circles."""
    return (1.7 * u[0], 1.7 * u[1])


def at(t, r=1.0):
    return (r * cos(t), r * sin(t))


@figure("d7-ldim-borsuk", size=(FULL, 1.9), panels=3, aspect="equal", alt=ALT)
def borsuk(a, b, c):
    for q, k in zip(PARTS, ("accent!30", "accent!12", "white"), strict=True):
        a.polygon([big(u) for u in q], fill=k, color="ink", width=0.9)
    a.segment(big(middle(0)), big(middle(2)), color="accent", width=1.2, dash="dashed")
    a.point((0, 0), r=1.8, color="ink")
    b.circle((0, 0), 1.0, color="muted", width=0.6)
    for t, name, col in ((T, "x", "accent"), (T + pi, "-x", "accent"), (T + pi / 2, "y", "ink")):
        b.arrow((0, 0), at(t), color=col, width=1.2)
        b.label(at(t, 1.24), name, pos="center", size="footnotesize", color=col)
    b.right_angle((0, 0), at(T), at(T + pi / 2))
    c.circle((0, 0), 1.0, color="muted", width=0.6)
    c.segment(at(2 * T), at(2 * T + pi), color="muted", width=0.8, dash="dashed")
    c.point(at(2 * T), r=2.6, color="accent")
    c.point(at(2 * T + pi), r=2.6, color="ink")
    c.label(at(2 * T, 1.3), r"x \otimes x", pos="center", size="footnotesize", color="accent")
    c.label(at(2 * T + pi, 1.3), r"y \otimes y", pos="center", size="footnotesize")
