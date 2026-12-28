"""G14, Chapter 2, fig:cech-nerve. Three open sets with their intersections, and the triangle that belongs to them."""

from math import cos, pi, sin

from mhb.figlib import FULL, figure

R, DIST = 1.45, 0.95
ANGLE = {1: 210, 2: 330, 3: 90}
CENTER = {i: (DIST * cos(pi * a / 180), DIST * sin(pi * a / 180)) for i, a in ANGLE.items()}


def inside(p):
    return {i for i, z in CENTER.items() if (p[0] - z[0]) ** 2 + (p[1] - z[1]) ** 2 < R * R}


def polar(r, a, o=(0, 0)):
    return (o[0] + r * cos(pi * a / 180), o[1] + r * sin(pi * a / 180))


PAIR = {(1, 2): polar(1.13, 270), (2, 3): polar(1.13, 30), (1, 3): polar(1.13, 150)}
ONE = {i: polar(1.75, a) for i, a in ANGLE.items()}
assert inside((0, 0)) == {1, 2, 3}
assert all(inside(p) == set(s) for s, p in PAIR.items()) and all(inside(p) == {i} for i, p in ONE.items())

ALT = ("Left: three circles that overlap. The parts carry the names U_1, U_2, U_3, then U_12, U_13, U_23 for the "
       "overlaps of two, and U_123 in the middle. Right: a filled triangle with the corners U_1, U_2 and U_3, the "
       "edges U_12, U_13 and U_23, and U_123 in the middle.")


@figure("g14-cech-nerve", size=(FULL, 2.2), alt=ALT)
def nerve(c):
    for i, color in ((1, "series1"), (2, "series2"), (3, "series3")):
        c.circle(CENTER[i], R, color=color, width=1.2)
        c.label(ONE[i], f"U_{i}", pos="center", color=color)
    for (i, j), p in PAIR.items():
        c.label(p, f"U_{{{i}{j}}}", pos="center", size="footnotesize")
    c.label((0, 0), "U_{123}", pos="center", size="footnotesize", color="ink")
    o = (6.6, -0.25)
    corner = {i: polar(1.95, a, o) for i, a in ANGLE.items()}
    c.region([corner[1], corner[2], corner[3]], color="muted", k=0.86)
    for (i, j), side in (((1, 2), "below"), ((2, 3), "above right"), ((1, 3), "above left")):
        p, q = corner[i], corner[j]
        c.segment(p, q, color="ink", width=1.1)
        c.label(((p[0] + q[0]) / 2, (p[1] + q[1]) / 2), f"U_{{{i}{j}}}", pos=side, size="small")
    for i, side, color in ((1, "left", "series1"), (2, "right", "series2"), (3, "above", "series3")):
        c.point(corner[i], f"U_{i}", pos=side, r=2.4, color=color, lcolor=color)
    c.label(o, "U_{123}", pos="center", color="ink")
