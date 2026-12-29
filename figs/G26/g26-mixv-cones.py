"""G26, Chapter 6, fig:mixv-cones. A polygon as a signed sum of the triangles from 0 over its edges.

Panel (a): a pentagon with 0 inside and the five triangles over its edges. Panel (b): the triangle T + (1, 1) with
T = conv{0, (2, 0), (0, 1)}, and 0 outside. The program checks the cone formula 2 area = sum h(u) length(F(u)) in
both panels, and the signed areas 5/2 - 1 - 1/2 = 1 of panel (b).
"""

import math

from mhb.figlib import FULL, figure

PENT = [(-1.0, -0.8), (1.1, -0.9), (1.5, 0.4), (0.3, 1.3), (-1.2, 0.6)]
TRI = [(1.0, 1.0), (3.0, 1.0), (1.0, 2.0)]


def area(pts):
    return 0.5 * sum(p[0] * q[1] - q[0] * p[1] for p, q in zip(pts, pts[1:] + pts[:1]))


def cone_sum(pts):
    """Sum of h(u) |F(u)| over the edges of a counterclockwise polygon."""
    s = 0.0
    for p, q in zip(pts, pts[1:] + pts[:1]):
        ex, ey = q[0] - p[0], q[1] - p[1]
        L = math.hypot(ex, ey)
        u = (ey / L, -ex / L)
        s += (p[0] * u[0] + p[1] * u[1]) * L
    return s


assert area(PENT) > 0 and area(TRI) > 0
assert math.isclose(cone_sum(PENT), 2 * area(PENT))
assert math.isclose(cone_sum(TRI), 2 * area(TRI)) and math.isclose(area(TRI), 1.0)
signed = [area([(0.0, 0.0), p, q]) for p, q in zip(TRI, TRI[1:] + TRI[:1])]
assert sorted(round(s, 12) for s in signed) == [-1.0, -0.5, 2.5]

ALT = ("Two panels. Left: a pentagon around the origin, cut into five triangles that join the origin to the five edges. "
       "Right: a right triangle with vertices (1, 1), (3, 1) and (1, 2) and the origin below and to the left of it; "
       "the large triangle from the origin to the long edge is shaded in one colour, and the two thin triangles from "
       "the origin to the two short edges are grey. The thin triangles lie inside the large one, so only the right "
       "triangle keeps the colour, and the areas of the thin triangles count as negative.")


@figure("g26-mixv-cones", size=(FULL, 2.4), panels=2, share=False, ratios=(1.0, 1.25), alt=ALT)
def conesfig(a, b):
    a.view(-1.6, 1.9, -1.3, 1.6)
    for k, (p, q) in enumerate(zip(PENT, PENT[1:] + PENT[:1])):
        a.region([(0.0, 0.0), p, q], color="accent", k=0.3 + 0.12 * (k % 3), edge="accent")
    a.polygon(PENT, color="ink")
    a.point((0.0, 0.0), "0", pos="below right")
    b.view(-0.4, 3.4, -0.4, 2.4)
    b.region([(0.0, 0.0), TRI[1], TRI[2]], color="accent", k=0.35, edge="accent")
    b.region([(0.0, 0.0), TRI[0], TRI[1]], color="muted", k=0.6, edge="muted")
    b.region([(0.0, 0.0), TRI[2], TRI[0]], color="muted", k=0.6, edge="muted")
    b.polygon(TRI, color="ink", width=1.0)
    b.point((0.0, 0.0), "0", pos="below left")
    b.label((1.55, 1.3), "+", pos="center")
    b.label((1.33, 0.67), "-", pos="center")
    b.label((0.67, 1.0), "-", pos="center")
