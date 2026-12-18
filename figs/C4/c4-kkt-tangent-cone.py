"""C4, Chapter 3, fig:kkt-tangent-cone. The tangent cones of the opening region at three points.

The region is x^2 + y^2 <= 5, y <= 1. At the interior point (-1, -1/2) the tangent cone is the plane, drawn as a
small tinted disc. At (-1, -2), on the circle, it is the half-plane {d : <(-1, -2), d> <= 0}, drawn as a half-disc. At
the corner (2, 1) it is {d : <(4, 2), d> <= 0, d_2 <= 0}, the wedge from the direction (-1, 0) counterclockwise to the
direction (1, -2). The program checks the points, and checks each drawn cone against these inequalities on a sample
of directions."""

import math

from mhb.figlib import WIDE, figure, tint

R = math.sqrt(5)
A0 = math.degrees(math.asin(1 / R))
SWEEP = 180 + 2 * A0
REGION = [(R * math.cos(math.radians(A0 - t)), R * math.sin(math.radians(A0 - t)))
          for t in [k * SWEEP / 300 for k in range(301)]]
P_IN, P_EDGE, P_CORNER = (-1, -0.5), (-1, -2), (2, 1)
assert (-1) ** 2 + 0.25 < 5 and -0.5 < 1 and 1 + 4 == 5 and 4 + 1 == 5
RHO = 0.65


def in_cone(p, d):
    if p == P_EDGE:
        return -d[0] - 2 * d[1] <= 1e-12
    if p == P_CORNER:
        return 4 * d[0] + 2 * d[1] <= 1e-12 and d[1] <= 1e-12
    return True


def sector(p, a0, a1, n=60):
    """The sector of radius RHO at p from the angle a0 to a1 (degrees, counterclockwise)."""
    pts = [p]
    for k in range(n + 1):
        a = math.radians(a0 + (a1 - a0) * k / n)
        pts.append((p[0] + RHO * math.cos(a), p[1] + RHO * math.sin(a)))
    return pts


EDGE_A = math.degrees(math.atan2(-2, -1)) % 360            # the outer normal (-1, -2)
CORNER_A1 = math.degrees(math.atan2(-2, 1)) % 360          # the direction (1, -2)
CONES = [(P_EDGE, EDGE_A + 90, EDGE_A + 270), (P_CORNER, 180, CORNER_A1)]
for p, a0, a1 in CONES:
    for k in range(1, 100):
        a = math.radians(a0 + (a1 - a0) * k / 100)
        assert in_cone(p, (math.cos(a), math.sin(a)))
    for k in range(1, 100):                                # directions outside the drawn sector are not tangent
        a = math.radians(a1 + (360 - (a1 - a0)) * k / 100)
        assert not in_cone(p, (math.cos(a), math.sin(a)))

ALT = ("The opening region, a disc with its top cut off, lightly tinted. At an interior point on the left a small full "
       "disc is drawn. At a point on the lower left of the circle a half-disc is drawn on the inner side of the "
       "tangent line. At the right corner, where the circle meets the cut, a wedge is drawn that opens down and to "
       "the left, between the cut line and the tangent of the circle.")


@figure("c4-kkt-tangent-cone", size=(WIDE, 2.7), alt=ALT)
def tangent_cone(c):
    c.region(REGION, color="muted", k=0.9, edge="ink")
    c.circle(P_IN, RHO, color="accent", width=0.6, fill=tint("accent", 0.65))
    for p, a0, a1 in CONES:
        c.polygon(sector(p, a0, a1), color="accent", width=0.6, fill=tint("accent", 0.65))
    d = (2 / R, -1 / R)                                    # the tangent line at (-1, -2) has the direction (2, -1)
    c.segment((-1 - 1.1 * d[0], -2 - 1.1 * d[1]), (-1 + 1.1 * d[0], -2 + 1.1 * d[1]), color="muted", width=0.5)
    for p, lab, pos in ((P_IN, "(-1, -\\tfrac12)", "above"), (P_EDGE, "(-1, -2)", "below left"),
                        (P_CORNER, "(2, 1)", "above right")):
        c.point(p, label=lab, pos=pos, color="ink")
