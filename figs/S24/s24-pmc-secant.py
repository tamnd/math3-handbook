"""S24, Chapter 6, fig:pmc-secant (05-pmc-speed.md).

Average velocities on the unit circle x = cos t, y = sin t, at t = 0.6. For h = 1.2, 0.6 and 0.3 the arrow from P(t)
is (P(t + h) - P(t))/h, the chord divided by the time. Its length is 2 sin(h/2)/h < 1, and it turns toward the tangent
arrow (-sin t, cos t) of length 1 (thick).
"""
import math

from mhb.figlib import WIDE, figure

T = 0.6
P = (math.cos(T), math.sin(T))
HS = (1.2, 0.6, 0.3)


def avg(h):
    q = (math.cos(T + h), math.sin(T + h))
    return ((q[0] - P[0]) / h, (q[1] - P[1]) / h)


for h in HS:
    v = avg(h)
    assert abs(math.hypot(*v) - 2 * math.sin(h / 2) / h) < 1e-12 and math.hypot(*v) < 1

ALT = ("The unit circle with a point P at the angle 0.6. Three thin chords from P to later points of the circle, and "
       "from P three thin arrows along these chords, each the chord divided by the time h = 1.2, 0.6 and 0.3. The "
       "arrows turn toward a thick arrow of length 1 along the tangent at P, at right angles to the radius.")


@figure("s24-pmc-secant", size=(WIDE, 2.5), aspect="equal", alt=ALT)
def secant(c):
    c.axes(-1.4, 1.6, -0.5, 1.6, xticks=(), yticks=(), zero="")
    c.arc((0, 0), 1, -20, 200, color="ink")
    c.segment((0, 0), P, color="muted")
    for h in HS:
        q = (math.cos(T + h), math.sin(T + h))
        c.segment(P, q, color="muted", dash="dashed")
        c.point(q, color="muted", r=1.4)
        v = avg(h)
        c.arrow(P, (P[0] + v[0], P[1] + v[1]), color="muted", width=0.9)
    tv = (-math.sin(T), math.cos(T))
    c.arrow(P, (P[0] + tv[0], P[1] + tv[1]), color="accent", width=1.8, label=r"(-\sin t, \cos t)",
            pos="above right")   # right of the tip, clear of the y axis
    c.point(P, "P", pos="right", color="ink")
    c.label((math.cos(T + 1.2), math.sin(T + 1.2)), "h = 1.2", pos="above left", size="footnotesize", color="muted")
