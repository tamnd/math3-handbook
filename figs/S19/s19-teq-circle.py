"""S19, Chapter 12, fig:teq-circle (01-teq-basic.md).

(a) The line y = a with a = 0.6 meets the unit circle at the points of the angles alpha = arcsin 0.6 and pi - alpha.
(b) The line x = a with a = 0.6 meets the unit circle at the points of the angles beta = arccos 0.6 and -beta.
"""
import math

from mhb.figlib import FULL, figure

A = 0.6
al = math.asin(A)
be = math.acos(A)
P1 = (math.cos(al), math.sin(al))
P2 = (math.cos(math.pi - al), math.sin(math.pi - al))
Q1 = (math.cos(be), math.sin(be))
Q2 = (math.cos(-be), math.sin(-be))
assert abs(P1[1] - A) < 1e-12 and abs(P2[1] - A) < 1e-12 and abs(P1[0] + P2[0]) < 1e-12
assert abs(Q1[0] - A) < 1e-12 and abs(Q2[0] - A) < 1e-12 and abs(Q1[1] + Q2[1]) < 1e-12


@figure("s19-teq-circle", size=(FULL, 2.8), panels=2, share=False, aspect="equal", alt="Two unit circles. (a) A dashed horizontal line at the height a meets the circle at two points, symmetric about the y-axis. The radius to the right point makes the angle alpha with the positive x-axis; the radius to the left point makes the angle pi minus alpha. (b) A dashed vertical line at x = a meets the circle at two points, symmetric about the x-axis, with the angles beta and minus beta.")
def circle(a, b):
    for c in (a, b):
        c.axes(-1.35, 1.35, -1.3, 1.3, xticks=(), yticks=(), zero="")
        c.circle((0, 0), 1, color="muted")
    a.segment((-1.3, A), (1.3, A), dash="dashed", color="muted")
    a.label((1.3, A), "y = a", pos="above left", size="footnotesize")
    a.segment((0, 0), P1, color="accent")
    a.segment((0, 0), P2, color="accent")
    a.point(P1, color="accent")
    a.point(P2, color="accent")
    a.angle((0, 0), (1, 0), P1, "\\alpha", r=16)
    a.label(P2, "\\pi - \\alpha", pos="above left", color="accent", size="footnotesize")
    b.segment((A, -1.25), (A, 1.25), dash="dashed", color="muted")
    b.label((A, 1.25), "x = a", pos="right", size="footnotesize")
    b.segment((0, 0), Q1, color="accent")
    b.segment((0, 0), Q2, color="accent")
    b.point(Q1, color="accent")
    b.point(Q2, color="accent")
    b.angle((0, 0), (1, 0), Q1, "\\beta", r=16)
    b.label(Q2, "-\\beta", pos="below right", color="accent", size="footnotesize")
