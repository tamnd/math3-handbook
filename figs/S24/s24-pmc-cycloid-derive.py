"""S24, Chapter 6, fig:pmc-cycloid-derive (03-pmc-cycloid.md).

Why the cycloid is x = r(t - sin t), y = r(1 - cos t). Here r = 1 and t = 2.2. The wheel has rolled the distance
OT = rt, equal to the arc TP of the rim (both thick). The centre is C = (rt, r), and P lies at the angle t from the
downward radius CT, so P = C + (-r sin t, -r cos t).
"""
import math

from mhb.figlib import WIDE, figure

T = 2.2
C = (T, 1.0)
P = (T - math.sin(T), 1 - math.cos(T))
assert abs(math.dist(C, P) - 1) < 1e-12

ALT = ("A ground line with the origin O at the left. A circle of radius 1 stands on the ground at the point T, about "
       "2.2 to the right of O, with its centre C above T. A point P on the upper left of the circle is joined to C, "
       "and the angle t at C between the radius down to T and the radius to P is marked. The ground segment from O to "
       "T and the arc of the circle from T to P are thick: they have the same length t. A dashed arch, the cycloid, "
       "runs from O through P.")


@figure("s24-pmc-cycloid-derive", size=(WIDE, 2.3), aspect="equal", alt=ALT)
def derive(c):
    c.segment((-0.6, 0), (5.2, 0), color="ink")
    c.curve([(s - math.sin(s), 1 - math.cos(s)) for s in [5.0 * i / 100 for i in range(101)]], color="muted",
            dash="dashed", width=1.0)
    c.circle(C, 1, color="ink")
    c.segment((0, 0), (T, 0), color="accent", width=2.4)
    c.arc(C, 1, 270 - math.degrees(T), 270, color="accent", width=2.4)
    c.segment(C, (T, 0), color="muted")
    c.segment(C, P, color="ink")
    c.angle(C, P, (T, 0), label="t", r=13)
    c.helper(P, (P[0], 1))
    c.helper((P[0], 1), C)
    c.point((0, 0), "O", pos="below left")
    c.point((T, 0), "T", pos="below")
    c.point(C, "C", pos="right")
    c.point(P, "P", pos="above left", color="accent")
    c.label(((T + 0) / 2, 0), "rt", pos="below", size="footnotesize")
