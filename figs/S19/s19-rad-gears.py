"""S19, Chapter 6, fig:rad-gears (02-rad-arcs.md).

The chain of a bicycle joins the front sprocket (radius r1) and the rear sprocket (radius r2). The chain moves with
one speed v, so v = r1*w1 = r2*w2. The straight parts of the chain are the outer common tangents of the two circles.
"""
import math

from mhb.figlib import figure

c1, r1 = (0.0, 0.0), 0.9
c2, r2 = (3.0, 0.0), 0.4
dx = c2[0] - c1[0]
ang = math.asin((r1 - r2) / dx)                   # tilt of the upper tangent


def touch(c, r, sign):
    t = math.pi / 2 - ang if sign > 0 else -(math.pi / 2 - ang)
    return (c[0] + r * math.cos(t), c[1] + r * math.sin(t))


up1, up2 = touch(c1, r1, 1), touch(c2, r2, 1)
lo1, lo2 = touch(c1, r1, -1), touch(c2, r2, -1)
for (p, q, c, r) in ((up1, up2, c1, r1), (up2, up1, c2, r2)):
    # the radius to the point of contact is perpendicular to the chain
    assert abs((p[0] - c[0]) * (q[0] - p[0]) + (p[1] - c[1]) * (q[1] - p[1])) < 1e-12
w1 = 2.0
w2 = r1 * w1 / r2
assert abs(r1 * w1 - r2 * w2) < 1e-12 and w2 > w1


@figure("s19-rad-gears", size=(3.6, 1.6), alt="Two circles joined by a chain, as on a bicycle. The big front sprocket on the left has the radius r1 and turns with the angular speed omega1. The small rear sprocket on the right has the radius r2 and turns with the angular speed omega2. The two straight parts of the chain touch both circles.")
def gears(k):
    k.circle(c1, r1, color="ink")
    k.circle(c2, r2, color="ink")
    k.segment(up1, up2, color="accent", width=1.4)
    k.segment(lo1, lo2, color="accent", width=1.4)
    k.arc(c1, r1, math.degrees(math.pi / 2 - ang), 360 - math.degrees(math.pi / 2 - ang), color="accent", width=1.4)
    k.arc(c2, r2, -math.degrees(math.pi / 2 - ang), math.degrees(math.pi / 2 - ang), color="accent", width=1.4)
    k.point(c1)
    k.point(c2)
    k.segment(c1, (c1[0] - r1 * 0.6, c1[1] - r1 * 0.8), color="ink")
    k.label((c1[0] - 0.42, c1[1] - 0.25), "r_1", size="footnotesize")
    k.segment(c2, (c2[0] + r2 * 0.6, c2[1] - r2 * 0.8), color="ink")
    k.label((c2[0] + 0.22, c2[1] - 0.05), "r_2", size="footnotesize")
    k.label((c1[0] + 0.25, c1[1] + 0.2), "\\omega_1", size="footnotesize")
    k.label((c2[0] - 0.12, c2[1] + 0.16), "\\omega_2", size="footnotesize")
    m = ((up1[0] + up2[0]) / 2, (up1[1] + up2[1]) / 2)
    k.arrow((m[0] + 0.15, m[1] + 0.12), (m[0] - 0.35, m[1] + 0.2), color="accent")
    k.label((m[0] - 0.1, m[1] + 0.18), "v", pos="above", color="accent")
