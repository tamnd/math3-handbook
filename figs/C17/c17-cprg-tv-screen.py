"""C17, Chapter 8, fig:cprg-tv-screen. The set x1^4 + x2^4 <= 1 and its quartic along a line through 0.

(a) The boundary r(theta) (cos theta, sin theta) with r(theta) = (cos^4 theta + sin^4 theta)^(-1/4), the unit circle
(dashed) and the line through 0 in the direction e = (cos 30 deg, sin 30 deg), which meets the boundary at +-r e.
(b) g(t) = f(t e) = c t^4 - 1 with c = cos^4 30 deg + sin^4 30 deg = 5/8. Its real zeros are +-c^(-1/4), and the
other two zeros are +-i c^(-1/4).
"""

import math

import numpy as np

from mhb.figlib import FULL, figure

TH = math.radians(30)
E = np.array([math.cos(TH), math.sin(TH)])
CE = math.cos(TH) ** 4 + math.sin(TH) ** 4
assert abs(CE - 5 / 8) < 1e-12
R = CE ** -0.25


def radius(t):
    return (math.cos(t) ** 4 + math.sin(t) ** 4) ** -0.25


BOUNDARY = [(radius(t) * math.cos(t), radius(t) * math.sin(t)) for t in np.linspace(0, 2 * math.pi, 241)[:-1]]
for x, y in BOUNDARY:
    assert abs(x ** 4 + y ** 4 - 1) < 1e-12
P = R * E
assert abs(P[0] ** 4 + P[1] ** 4 - 1) < 1e-12

ALT = ("Two panels. Left: a rounded square, the set where x1 to the fourth plus x2 to the fourth is at most 1, "
       "with the unit circle dashed inside it and touching it at the four points on the axes. A line through the "
       "origin at 30 degrees meets the boundary at two marked points. Right: the graph of a quartic function of t "
       "that equals minus 1 at t = 0 and crosses zero only at two points, plus and minus about 1.12.")


@figure("c17-cprg-tv-screen", size=(FULL, 2.4), panels=2, share=False, alt=ALT)
def tv(a, b):
    a.view(-1.45, 1.45, -1.45, 1.45)
    a.segment((-1.4, 0), (1.4, 0), color="muted", width=0.5, arrow="->")
    a.segment((0, -1.4), (0, 1.4), color="muted", width=0.5, arrow="->")
    a.region(BOUNDARY, color="accent", k=0.85, edge="accent", width=1.2)
    a.circle((0, 0), 1.0, color="muted", width=0.8, dash="dashed")
    a.segment(tuple(-1.3 * E), tuple(1.3 * E), color="ink", width=0.7)
    a.point(tuple(P), "r e", pos="below right")
    a.point(tuple(-P), "-r e", pos="above left")
    a.label((1.4, 0), "x_1", pos="below", gap=3)
    a.label((0, 1.4), "x_2", pos="left", gap=3)
    a.caption = r"$x_1^4 + x_2^4 \le 1$"

    b.view(-1.6, 1.6, -1.3, 1.7)
    b.axes(-1.5, 1.5, -1.2, 1.6, xlabel="t", ylabel="", xticks=(), yticks=(), over=0.08)
    ts = np.linspace(-1.37, 1.37, 121)
    b.path([(t, CE * t ** 4 - 1) for t in ts], color="accent", width=1.3)
    b.point((R, 0), "r", pos="below right")
    b.point((-R, 0), "-r", pos="below left")
    b.label((0, -1), "-1", pos=60, gap=5)
    b.caption = r"$t \mapsto f(t e)$"
