"""S16, Chapter 1, fig:prf-ruler, fig:prf-sides, fig:prf-angle, fig:prf-vertical and fig:prf-perpendicular.

fig:prf-ruler: a line with a ruler on it; the points A, B, C have the numbers -1, 1.5 and 4, so B is between A and C.
fig:prf-sides: a line l and its two sides; P and Q on one side (PQ does not meet l), R on the other (PR meets l at X).
fig:prf-angle: (a) the angle AOB with its interior shaded and a point D inside it; (b) a linear pair AOC, COB.
fig:prf-vertical: two lines AB and CD that cross at O, with the angles 1 (AOC), 2 (COB) and 3 (BOD).
fig:prf-perpendicular: a line l, a point P on it, and two lines m and n through P that would both be perpendicular
to l; the rays PQ and PR are on one side of l.

Method: points from angles and lengths with numpy; the script checks the numbers that the captions quote.
"""
import math

import numpy as np

from mhb.figlib import FULL, figure
from mhb.figlib.style import tint


def ray(o, deg, r):
    return (o[0] + r * math.cos(math.radians(deg)), o[1] + r * math.sin(math.radians(deg)))


ALT_PRF_RULER = ("A number line with ticks numbered from minus 3 to 6. Dots mark A at minus 1, B halfway between 1 "
                 "and 2, and C at 4.")


@figure("s16-prf-ruler", size=(FULL, 0.85), alt=ALT_PRF_RULER)
def ruler(c):
    c.segment((-3.3, 0), (6.3, 0), arrow="<->", width=0.8)
    for k in range(-3, 7):
        c.tick((k, 0), length=5.0)
        c.label((k, -0.12), f"{k}", pos="below", size="small")
    pts = {"A": -1.0, "B": 1.5, "C": 4.0}
    for name, x in pts.items():
        c.point((x, 0), r=2.4, color="series1")
        c.label((x, 0.1), name, pos="above")
    ab, bc, ac = abs(pts["A"] - pts["B"]), abs(pts["B"] - pts["C"]), abs(pts["A"] - pts["C"])
    assert ab + bc == ac == 5.0


ALT_PRF_SIDES = ("A horizontal line l. The region above it is shaded and labelled side 1; the region below is "
                 "labelled side 2. P and Q are above l, joined by a segment. R is below l; the segment PR crosses l "
                 "at X.")


@figure("s16-prf-sides", size=(2.6, 1.6), alt=ALT_PRF_SIDES)
def sides(c):
    c.region([(-0.2, 0), (4.2, 0), (4.2, 1.5), (-0.2, 1.5)], color="series1")
    c.segment((-0.2, 0), (4.2, 0), width=0.9)
    c.label((4.2, 0), r"\ell", pos="right")
    P, Q, R = np.array([0.8, 1.0]), np.array([2.9, 1.25]), np.array([2.3, -1.1])
    c.segment(P, Q, color="series1")
    c.segment(P, R, color="series2")
    t = P[1] / (P[1] - R[1])
    X = P + t * (R - P)
    assert abs(X[1]) < 1e-12 and 0 < t < 1
    c.point(P, "P", pos="above left")
    c.point(Q, "Q", pos="above")
    c.point(R, "R", pos="below")
    c.point(X, "X", pos="below left")
    c.text((3.6, 1.25), "side 1", size="small")
    c.text((3.6, -0.8), "side 2", size="small")


ALT_PRF_ANGLE = ("(a) the interior of the angle: rays OA to the right and OB up to the right from O, the region "
                 "between them shaded; D inside it, on a dashed ray from O. (b) a linear pair, x + y = 180: a line "
                 "AOB with a ray OC rising to the right; arc x marks angle AOC, arc y angle COB.")


@figure("s16-prf-angle", size=(FULL, 1.6), panels=2, alt=ALT_PRF_ANGLE)
def angle(a, b):
    O = (0, 0)
    A, B = ray(O, 0, 2.6), ray(O, 62, 2.4)
    a.region([O, ray(O, 0, 2.6), ray(O, 31, 2.9), ray(O, 62, 2.4)], color="series1")
    a.segment(O, A, arrow="->")
    a.segment(O, B, arrow="->")
    D = ray(O, 30, 1.7)
    a.segment(O, ray(O, 30, 2.4), color="series1", dash="dashed")
    a.point(O, "O", pos="below left")
    a.point(ray(O, 0, 2.0), "A", pos="below")
    a.point(ray(O, 62, 1.9), "B", pos="left")
    a.point(D, "D", pos="above left")
    a.caption = "the interior of the angle"
    A2, B2, C2 = (-2.0, 0), (2.0, 0), ray((0, 0), 58, 1.6)
    b.segment((-2.4, 0), (2.4, 0), arrow="<->")
    b.segment((0, 0), ray((0, 0), 58, 2.0), arrow="->")
    b.angle((0, 0), B2, C2, label=r"y", r=13, color="series2")
    b.angle((0, 0), C2, A2, label=r"x", r=10, color="series1")
    b.point((0, 0), "O", pos="below")
    b.point(A2, "A", pos="below")
    b.point(B2, "B", pos="below")
    b.point(C2, "C", pos="right")
    b.caption = "a linear pair: $x + y = 180$"


ALT_PRF_VERTICAL = ("Lines AB and CD cross at O: A at the lower left, B upper right, C upper left, D lower right. "
                    "Arcs at O mark angle 1 between OA and OC, angle 2 between OC and OB, and angle 3 between OB "
                    "and OD.")


@figure("s16-prf-vertical", size=(2.4, 1.6), alt=ALT_PRF_VERTICAL)
def vertical(c):
    O = (0, 0)
    A, B = ray(O, 200, 1.8), ray(O, 20, 1.8)
    C, D = ray(O, 125, 1.6), ray(O, 305, 1.6)
    c.segment(A, B, arrow="<->")
    c.segment(C, D, arrow="<->")
    c.angle(O, C, A, label="1", r=12, color="series1")
    c.angle(O, B, C, label="2", r=10, color="series2")
    c.angle(O, D, B, label="3", r=12, color="series1")
    for p, n, pos in ((A, "A", "left"), (B, "B", "right"), (C, "C", "above"), (D, "D", "below"), (O, "O", "below")):
        c.point(p, n, pos=pos)


ALT_PRF_PERPENDICULAR = ("A horizontal line l with A at the left and P near the middle. A vertical line m through P "
                         "has a right-angle mark and Q on it. A dashed line n through P tilts slightly to the "
                         "right, with R on it near Q.")


@figure("s16-prf-perpendicular", size=(2.6, 1.7), alt=ALT_PRF_PERPENDICULAR)
def perpendicular(c):
    P = (0, 0)
    c.segment((-1.9, 0), (1.9, 0), arrow="<->")
    c.label((1.9, 0), r"\ell", pos="right")
    Q, R = ray(P, 90, 1.4), ray(P, 74, 1.45)
    c.segment(ray(P, 270, 0.5), Q, color="series1", arrow="->")
    c.segment(ray(P, 254, 0.5), R, color="series2", dash="dashed", arrow="->")
    c.right_angle(P, Q, (-1, 0), color="series1")
    c.label(Q, "m", pos="above left", color="series1")
    c.label(R, "n", pos="above right", color="series2")
    c.point(P, "P", pos="below left")
    c.point((-1.3, 0), "A", pos="below")
    c.point(ray(P, 90, 1.0), "Q", pos="left")
    c.point(ray(P, 74, 1.0), "R", pos="right")
