"""A7, Chapter 1, fig:prsp-spec-plane. The points of Spec k[x, y]: closed points, curves with generic points, and (0).

Two irreducible curves are drawn by their real points: the circle x^2 + y^2 - 1 and the line x - 2y + 1. Each
carries a light band for its generic point. The program checks that the sample points lie on their curves, and that
the labeled closed point (a, b) = (-1.2, 1.1) lies on neither curve.
"""

import math

from mhb.figlib import WIDE, figure, tint


def circle(x, y):
    return x * x + y * y - 1


def line(x, y):
    return x - 2 * y + 1


CIRC = [(math.cos(2 * math.pi * k / 120), math.sin(2 * math.pi * k / 120)) for k in range(121)]
LINE = [(-1.5 + 0.0375 * k, (-0.5 + 0.0375 * k) / 2) for k in range(81)]
assert all(abs(circle(*p)) < 1e-12 for p in CIRC) and all(abs(line(*p)) < 1e-12 for p in LINE)
AB = (-1.2, 1.1)
assert abs(circle(*AB)) > 0.1 and abs(line(*AB)) > 0.1
OTHERS = [(1.3, -0.6), (0.4, 1.3), (-0.5, -1.4)]
assert all(abs(circle(*p)) > 0.1 and abs(line(*p)) > 0.1 for p in OTHERS)

ALT = ("A lightly shaded square, labeled (0) in a corner, the generic point of the plane. In it a circle and a rising "
       "line, each inside a light band, labeled with their generic points (x^2 + y^2 - 1) and (x - 2y + 1). A few "
       "dots off the curves are closed points; one is labeled (x - a, y - b).")

COL = "accent"
R = 1.6


@figure("a7-prsp-spec-plane", size=(WIDE * 0.75, 2.4), alt=ALT)
def spec_plane(c):
    c.region([(-R, -R), (R, -R), (R, R), (-R, R)], color=COL, k=0.9)
    c.label((R, R), "(0)", pos="below left", size="footnotesize")
    for pts in (CIRC, LINE):
        c.path(pts, color=tint(COL, 0.7), width=7, layer=1)
        c.curve(pts, color=COL)
    c.label((math.cos(-0.7), math.sin(-0.7)), "(x^2 + y^2 - 1)", pos="below right", size="footnotesize", halo=True)
    c.label(LINE[-1], "(x - 2y + 1)", pos="below", size="footnotesize", halo=True)
    c.point(AB, color=COL)
    c.label(AB, "(x - a, y - b)", pos="above", size="footnotesize")
    c.points(OTHERS, color=COL)
