"""N9, Chapter 4, fig:pgn-ball-image. The image point in a circle, with the two similar triangles.

Here r = 1 and |x| = 0.6, so the image point has the distance 5/3 from the center. The program checks
|y - x| = (|x|/r) |y - image| for the drawn y and for 60 other points of the circle.
"""

import math

from mhb.figlib import WIDE, figure

R, RHO = 1.0, 0.6
X, T = (RHO, 0.0), (R * R / RHO, 0.0)
Y = (math.cos(math.radians(62)), math.sin(math.radians(62)))
for p in [Y] + [(math.cos(k / 10), math.sin(k / 10)) for k in range(60)]:
    assert abs(math.dist(p, X) - RHO / R * math.dist(p, T)) < 1e-12
assert abs(math.dist((0, 0), X) * math.dist((0, 0), T) - R * R) < 1e-12

ALT = ("A circle with the center 0. A ray from 0 passes through the point x inside the circle and through its image "
       "outside. A point y on the circle is joined to 0, to x and to the image point. The small triangle 0, x, y lies "
       "in the large triangle 0, y, image.")


@figure("n9-pgn-ball-image", size=(WIDE * 0.9, 2.3), aspect="equal", alt=ALT)
def draw(c):
    c.region([(0, 0), T, Y], color="accent", k=0.92)
    c.region([(0, 0), X, Y], color="accent", k=0.8)
    c.circle((0, 0), R, color="ink", width=1.0)
    c.segment((0, 0), T, color="accent", width=1.0)
    c.segment((0, 0), Y, color="accent", width=1.0)
    c.segment(Y, X, color="accent", width=1.0)
    c.segment(Y, T, color="accent", width=1.0)
    c.point((0, 0), color="ink")
    c.point(X, color="ink")
    c.point(T, color="ink")
    c.point(Y, color="ink")
    c.label((0, 0), "0", pos="below left", size="footnotesize", gap=3)
    c.label(X, "x", pos="below", size="footnotesize", gap=4)
    c.label(T, r"\tilde x", pos="below", size="footnotesize", gap=4)
    c.label(Y, "y", pos="above", size="footnotesize", gap=4)
    c.label((Y[0] / 2, Y[1] / 2), "r", pos="above left", size="footnotesize", gap=2)
