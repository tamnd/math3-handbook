"""S24, Chapter 7, fig:plr-conic-derive (05-plr-conics.md).

The ellipse r = 3 / (2 - cos theta), with e = 1/2, p = 3, the focus F at the pole and the directrix x = -3. The point
P at theta = pi/3 has r = 2, P = (1, sqrt 3), and its distance to the directrix is r cos theta + p = 4.
"""
import math

from mhb.figlib import WIDE, figure


def pt(t):
    r = 3 / (2 - math.cos(t))
    return (r * math.cos(t), r * math.sin(t))


P = pt(math.pi / 3)
assert abs(math.hypot(*P) - 2) < 1e-12 and abs(P[0] + 3 - 4) < 1e-12

ALT = ("Axes with an ellipse whose left vertex is at (-1, 0) and right vertex at (3, 0), and a vertical dashed line "
       "x = -3 on the left, the directrix. The focus F is at the origin. A point P of the ellipse in the upper half "
       "is joined to F by a segment labelled 2, and to the directrix by a horizontal segment labelled 4.")


@figure("s24-plr-conic-derive", size=(WIDE, 2.2), aspect="equal", alt=ALT)
def derive(c):
    c.axes(-3.6, 4.0, -2.0, 2.2, xticks=(-3, -1, 1, 3), xticklabels=("", "", "1", ""), yticks=(), zero="")
    for x, pos in ((-3, "below left"), (-1, "below left"), (3, "below right")):   # off the directrix and the ellipse
        c.label((x, 0), str(x), pos=pos, size="footnotesize", gap=2.6)
    c.segment((-3, -2.0), (-3, 2.2), color="ink", dash="dashed")
    c.label((-3, -2.0), "x = -3", pos="right", size="footnotesize")
    n = 300
    c.curve([pt(2 * math.pi * i / n) for i in range(n + 1)])
    c.segment((0, 0), P, color="ink")
    c.segment((-3, P[1]), P, color="ink")
    c.right_angle((-3, P[1]), P, (-3, 0))
    c.label((P[0] / 2, P[1] / 2), "2", pos="right")
    c.label(((P[0] - 3) / 2, P[1]), "4", pos="above")
    c.point((0, 0), "F", pos="below right")
    c.point(P, "P", pos="above right", color="accent")
