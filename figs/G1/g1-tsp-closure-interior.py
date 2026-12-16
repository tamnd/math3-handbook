"""G1, Chapter 1, fig:tsp-closure-interior. A set A of the plane, its interior, its closure and its boundary.

A is the open unit disc without the slit {(t, 0) : 0 <= t < 1}, together with the whisker {(0, y) : 1 <= y <= 1.6} and
the point q = (1.6, -0.75). The interior is the slit disc, since the whisker and q contain no disc. The closure is the
closed disc with the whisker and q, since every point of the slit and of the circle is a limit of points of the slit
disc. The boundary is the closure without the interior: the circle, the slit, the whisker and q. The program checks
that q lies outside the closed disc and that the whisker meets the closed disc only at (0, 1).
"""

import math

import numpy as np

from mhb.figlib import FULL, figure

Q = (1.6, -0.75)
WHISKER = [(0.0, 1.0), (0.0, 1.6)]
SLIT = [(0.0, 0.0), (1.0, 0.0)]
TS = np.linspace(0, 2 * math.pi, 241)
CIRCLE = [(math.cos(t), math.sin(t)) for t in TS]
assert math.hypot(*Q) > 1.5
assert all(math.hypot(0, y) > 1 for y in np.linspace(1.001, 1.6, 50)) and math.hypot(*WHISKER[0]) == 1

ALT = ("Four panels of one set A. First, A: a shaded disc with a dashed edge, a slit from its centre to its right "
       "edge left white, a short segment, the whisker, standing on the top of the disc, and a single point to the lower "
       "right. Second, the interior: the shaded disc with the slit and a dashed edge, without the whisker and the "
       "point. Third, the closure: the shaded disc with a solid edge and the slit filled in, the whisker and the "
       "point. Fourth, the boundary: the circle, the slit, the whisker and the point, with no shading.")


def disc(cv, edge):
    cv.region(CIRCLE)
    cv.path(CIRCLE, color="accent", width=0.8 if edge == "dashed" else 1.0, dash=edge, closed=True)


@figure("g1-tsp-closure-interior", size=(FULL, 1.7), panels=4, share=False, alt=ALT)
def closure_interior(s, a, b, c):
    for cv in (s, a, b, c):
        cv.view(-1.25, 2.0, -1.25, 1.75)
    disc(s, "dashed")
    s.segment(*SLIT, color="white", width=1.6)
    s.segment(*WHISKER, color="accent", width=1.2)
    s.point(Q, "q", pos="below", color="accent", r=1.5)
    s.caption = r"$A$"
    disc(a, "dashed")
    a.segment(*SLIT, color="white", width=1.6)
    a.caption = r"$\operatorname{int} A$"
    disc(b, "solid")
    b.segment(*WHISKER, color="accent", width=1.2)
    b.point(Q, "q", pos="below", color="accent", r=1.5)
    b.caption = r"$\overline{A}$"
    c.path(CIRCLE, color="accent", width=1.0, closed=True)
    c.segment(*SLIT, color="accent", width=1.2)
    c.segment(*WHISKER, color="accent", width=1.2)
    c.point(Q, "q", pos="below", color="accent", r=1.5)
    c.caption = r"$\partial A$"
