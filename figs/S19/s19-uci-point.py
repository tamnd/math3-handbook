"""S19, Chapter 5, fig:uci-point (04-uci-coordinates.md).

The point Q = (-3, 4) at the distance r = 5 from O. The point P on the unit circle on the ray OQ is (-3/5, 4/5),
so Q = (r cos theta, r sin theta) with cos theta = -3/5 and sin theta = 4/5.
"""
import math

from mhb.figlib import figure

Q = (-3.0, 4.0)
r = math.hypot(*Q)
Pu = (Q[0] / r, Q[1] / r)
assert r == 5 and abs(Pu[0] + 0.6) < 1e-12 and abs(Pu[1] - 0.8) < 1e-12
th = math.degrees(math.atan2(Q[1], Q[0]))
assert abs(th - 126.8698976) < 1e-6


@figure("s19-uci-point", size=(3.0, 2.8), alt="Axes with the point Q at (-3, 4) and the segment OQ of length 5. A small unit circle at O meets the segment at P, with the coordinates (-3/5, 4/5). Dotted lines from Q and from P drop to the x-axis and make two similar right triangles.")
def point(a):
    a.axes(-4, 2, -1, 5, xticks=[-3, -2, -1, 1], yticks=[1, 2, 3, 4], halo=True)
    a.circle((0, 0), 1, color="muted")
    a.segment((0, 0), Q, color="accent", width=1.2)
    a.segment(Q, (Q[0], 0), color="muted", dash="dotted")
    a.segment(Pu, (Pu[0], 0), color="muted", dash="dotted")
    a.point(Q, "Q(-3, 4)", pos="left")
    a.point(Pu, "P", pos="left", size="footnotesize")
    a.label(((Q[0]) / 2 + 0.1, Q[1] / 2 + 0.1), "r = 5", pos="above right", size="footnotesize")
    a.angle((0, 0), (1, 0), Q, r=10, color="accent")
    a.label((0.45, 0.6), "\\theta", size="footnotesize", color="accent")
