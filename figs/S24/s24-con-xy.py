"""S24, Chapter 4, fig:con-xy (03-con-hyperbola.md).

The curve y = 1/x is a hyperbola turned by 45 degrees: its axis is the line y = x, its vertices are (1, 1) and
(-1, -1), its foci are (sqrt 2, sqrt 2) and (-sqrt 2, -sqrt 2), and its asymptotes are the coordinate axes.
"""
import math

from mhb.figlib import WIDE, figure

r = math.sqrt(2)
F = (r, r)
for x in (0.3, 1.0, 2.5):
    P = (x, 1 / x)
    assert abs(abs(math.dist(P, (-r, -r)) - math.dist(P, F)) - 2 * math.sqrt(2)) < 1e-12

ALT = ("Axes with x and y from -4 to 4. The two branches of y = 1/x, one in the first quadrant and one in the third. "
       "The dashed line y = x crosses them at the vertices (1, 1) and (-1, -1). The foci are dots at about (1.41, 1.41) "
       "and (-1.41, -1.41).")


@figure("s24-con-xy", size=(3.2, 2.8), aspect="equal", alt=ALT)
def xy(cv):
    cv.axes(-4, 4, -4, 4, xticks=[-1, 1], yticks=[-1, 1], zero="")
    cv.label((0, 0), "0", pos="below right", size="footnotesize", gap=2.6)   # off the dashed line y = x
    cv.segment((-3.8, -3.8), (3.8, 3.8), color="muted", dash="dashed")
    cv.function(lambda x: 1 / x, 0.25, 4)
    cv.function(lambda x: 1 / x, -4, -0.25)
    cv.point((1, 1), color="ink")
    cv.point((-1, -1), color="ink")
    cv.point(F, "F_2", pos="right", color="accent")
    cv.point((-r, -r), "F_1", pos="left", color="accent")
