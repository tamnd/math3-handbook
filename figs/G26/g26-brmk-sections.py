"""G26, Chapter 5, fig:brmk-sections. The tetrahedron of ex:brmk-tetrahedron and three of its sections.

T is the convex hull of (0,0,0), (1,0,0), (0,0,1), (0,1,1). Its section at height s is the rectangle
[0, 1 - s] x [0, s]. Panel (a) draws T with the sections at s = 1/4, 1/2, 3/4. Panel (b) draws the two outer
sections and the middle one in the plane, and the program checks that the middle one is half of the sum of the two
outer ones and that the square root of the area is concave at these three heights.
"""

import math

from mhb.figlib import FULL, figure

O, P, Q, R = (0.0, 0.0, 0.0), (1.0, 0.0, 0.0), (0.0, 0.0, 1.0), (0.0, 1.0, 1.0)
FACES = [(O, P, Q), (O, P, R), (O, Q, R), (P, Q, R)]
HEIGHTS = (0.25, 0.5, 0.75)


def section(s):
    """The section at height s as (x0, x1, y0, y1)."""
    return (0.0, 1.0 - s, 0.0, s)


def area(b):
    return (b[1] - b[0]) * (b[3] - b[2])


def lerp(p, q, s):
    return tuple(a + s * (b - a) for a, b in zip(p, q))


# The section is the hull of the points where the four edges from height 0 to height 1 cross the plane.
for s in HEIGHTS:
    cross = [lerp(O, Q, s), lerp(O, R, s), lerp(P, Q, s), lerp(P, R, s)]
    x0, x1, y0, y1 = section(s)
    assert sorted((round(p[0], 12), round(p[1], 12)) for p in cross) == sorted(
        [(x0, y0), (x0, y1), (x1, y0), (x1, y1)])
lo, mid, hi = (section(s) for s in HEIGHTS)
half_sum = tuple((a + b) / 2 for a, b in zip(lo, hi))
assert all(math.isclose(a, b) for a, b in zip(half_sum, mid))
assert math.isclose(area(lo), 3 / 16) and math.isclose(area(hi), 3 / 16) and math.isclose(area(mid), 1 / 4)
assert math.sqrt(area(mid)) >= (math.sqrt(area(lo)) + math.sqrt(area(hi))) / 2


def rect(b):
    return [(b[0], b[2]), (b[1], b[2]), (b[1], b[3]), (b[0], b[3])]


def rect3(s):
    x0, x1, y0, y1 = section(s)
    return [(x0, y0, s), (x1, y0, s), (x1, y1, s), (x0, y1, s)]


ALT = ("Two panels. Left: a tetrahedron in space with two horizontal edges, one at the bottom along the x-axis and one "
       "at the top along the y-direction, cut by three horizontal planes; the sections are rectangles, wide near the "
       "bottom, square in the middle and tall near the top. Right: the wide rectangle of width three quarters and "
       "height one quarter, the tall rectangle of width one quarter and height three quarters, and the square of side "
       "one half drawn on them with a tint and a dashed outline, so that the outlines of both rectangles show "
       "through; the square is half of the sum of the two rectangles.")


@figure("g26-brmk-sections", size=(FULL, 2.6), panels=2, share=False, ratios=(1.2, 1.0), view=(-50.0, 18.0), alt=ALT)
def sections(a, b):
    for f in FACES:
        a.polygon3(f, fill="light", k=0.5, opacity=0.35, edge="ink")
    for s in HEIGHTS:
        a.polygon3(rect3(s), fill="accent", k=0.8 if s == 0.5 else 0.45, opacity=0.8, edge="accent")
    a.axes3(length=(1.35, 1.35, 1.3), labels=("x", "y", "s"))
    for s, name in zip(HEIGHTS, (r"s = \tfrac14", r"s = \tfrac12", r"s = \tfrac34")):
        a.label((1.0 - s, s, s), name, pos="right", gap=4, size="footnotesize")
    a.label(R, "T", pos="above", gap=4)
    b.view(-0.15, 0.95, -0.15, 0.9)
    b.region(rect(mid), color="accent")
    b.polygon(rect(lo), color="ink")
    b.polygon(rect(hi), color="ink")
    b.polygon(rect(mid), color="accent", dash="dashed")
    b.label((0.62, 0.125), r"T(\tfrac14)", pos="center", size="footnotesize")
    b.label((0.125, 0.66), r"T(\tfrac34)", pos="center", size="footnotesize")
    b.label((0.36, 0.38), r"T(\tfrac12)", pos="center", size="footnotesize", halo=True)
    b.segment((0.0, 0.0), (0.9, 0.0), color="muted", width=0.4)
    b.segment((0.0, 0.0), (0.0, 0.85), color="muted", width=0.4)
