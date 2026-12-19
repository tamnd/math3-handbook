"""S24, Chapter 7, fig:plr-circles-lines (03-plr-curves.md).

(a) The circle r = 2 about the pole, and the circles r = 2 cos theta (centre (1, 0)) and r = 2 sin theta (centre (0, 1))
through it. (b) The line r cos(theta - pi/3) = 2, with the foot N = (2, pi/3) of the perpendicular from O and a point P
of the line, for which r cos(theta - pi/3) = ON = 2.
"""
import math

from mhb.figlib import WIDE, figure

AL = math.pi / 3
N = (2 * math.cos(AL), 2 * math.sin(AL))
D = (-math.sin(AL), math.cos(AL))
P = (N[0] + 1.6 * D[0], N[1] + 1.6 * D[1])
rP, tP = math.hypot(*P), math.atan2(P[1], P[0])
assert abs(rP * math.cos(tP - AL) - 2) < 1e-12

ALT = ("Two panels. Panel a: axes with a large circle of radius 2 about the pole, a circle of radius 1 centred at "
       "(1, 0) and a circle of radius 1 centred at (0, 1); the two small circles pass through the pole. Panel b: "
       "axes with a line crossing the first and second quadrants. The segment from O to the nearest point N of the "
       "line meets it at a right angle, at the angle pi/3. A second point P of the line is joined to O.")


@figure("s24-plr-circles-lines", size=(WIDE, 2.2), panels=2, aspect="equal", alt=ALT)
def circles(a, b):
    a.axes(-2.4, 2.4, -2.4, 2.4, xticks=(), yticks=(), zero="")
    a.circle((0, 0), 2, color="muted", width=1.0)
    a.circle((1, 0), 1, color="accent", width=1.2)
    a.circle((0, 1), 1, color="ink", width=1.2)
    a.label((math.sqrt(2), -math.sqrt(2)), "r = 2", pos="below right", size="footnotesize")
    a.label((0.8, -1.25), r"r = 2\cos\theta", pos="center", size="footnotesize")   # between the y axis and r = 2
    a.label((-0.75, 1.7), r"r = 2\sin\theta", pos="above left", size="footnotesize")
    a.caption = r"circles"
    b.axes(-1.6, 2.8, -0.6, 3.4, xticks=(), yticks=(), zero="")
    b.view(-1.6, 3.2, -0.6, 3.9)
    b.line((N[0] - 3 * D[0], N[1] - 3 * D[1]), (N[0] + 3 * D[0], N[1] + 3 * D[1]), color="accent", width=1.2)
    b.segment((0, 0), N, color="ink")
    b.right_angle(N, (0, 0), P)
    b.helper((0, 0), P)
    b.angle((0, 0), (1, 0), N, label=r"\frac{\pi}{3}", r=14)
    b.label((0.7 * N[0], 0.7 * N[1]), "2", pos="left")
    b.point((0, 0), "O", pos="below left")
    b.point(N, "N", pos="above right")
    b.point(P, "P", pos="below left", color="accent")
    b.caption = r"a line"
