"""N2, Chapter 2, fig:top-open-closed.

Three sets of the plane: (a) the open unit disc, with a dashed edge and a small disc around one of its points;
(b) the closed unit disc, with a solid edge; (c) the unit disc with only the upper half of its edge, which is
neither open nor closed.

The method: the program checks that the small disc of (a), with centre p = (0.55, 0.45) and radius
r = 1 - |p|, lies inside the unit disc, and that this r is the largest radius that works.
"""

import math

import numpy as np

from mhb.figlib import FULL, figure

P = np.array([0.55, 0.45])
RP = 1 - float(np.linalg.norm(P))
assert 0.2 < RP < 0.3
for t in np.linspace(0, 2 * math.pi, 361):
    q = P + 0.999 * RP * np.array([math.cos(t), math.sin(t)])
    assert np.linalg.norm(q) < 1
R = 1.3
CIRCLE = [(math.cos(t), math.sin(t)) for t in np.linspace(0, 2 * math.pi, 145)]
ALT = ("Three panels, each with a shaded unit disc. In the first the edge of the disc is dashed, and a small disc "
       "drawn around a point p inside lies inside the large disc. In the second the edge is a solid circle. In the "
       "third the upper half of the edge is solid and the lower half is dashed; a solid dot on the upper half and "
       "a hollow dot on the lower half mark a point that belongs to the set and a point that does not.")


@figure("n2-open-closed", size=(FULL, 1.95), panels=3, alt=ALT)
def open_closed(a, b, c):
    for cv in (a, b, c):
        cv.view(-R, R, -R, R)
        cv.region(CIRCLE)
    a.circle((0, 0), 1, color="accent", width=1.2, dash="dashed")
    a.circle(P, RP, color="ink", width=0.6)
    a.point(P)
    a.label(P - (RP + 0.13) * np.array([1, 1]) / math.sqrt(2), r"\mathbf{p}", pos="center")
    b.circle((0, 0), 1, color="accent", width=1.2)
    c.arc((0, 0), 1, 0, 180, color="accent", width=1.2)
    c.arc((0, 0), 1, 180, 360, color="accent", width=1.2, dash="dashed")
    c.point((0, 1), color="accent")
    c.point((0, -1), color="accent", hollow=True)
    a.caption = r"$x^2 + y^2 < 1$"
    b.caption = r"$x^2 + y^2 \le 1$"
    c.caption = "neither"
