"""N4, Chapter 11, fig:phpl-index-types. The field on the unit circle around four linear equilibria.

The saddle (x, -y), the node (-x, -2y), the focus (-x/4 - y, x - y/4) and the center (-y, x). Each panel draws the
unit circle, arrows of length 0.32 in the direction of the field at 12 points, and a few orbits of x' = A x in grey.
The program checks the index of each circle with the turning angles of alg:phpl-index (-1, 1, 1, 1) and that it is
the sign of det A, as prop:phpl-index-types says.
"""

import numpy as np
from n4kit import draw_orbit, frame, linear_orbit
from phplkit import circle_points, field_arrows, turning_index

from mhb.figlib import WIDE, figure, style

BOX = (-1.6, 1.6, -1.6, 1.6)
TYPES = [
    ("saddle, $-1$", np.array([[1.0, 0.0], [0.0, -1.0]]), [(s * 0.15, t * 1.6) for s in (1, -1) for t in (1, -1)]
     + [(s * 0.6, t * 1.6) for s in (1, -1) for t in (1, -1)], 3.0),
    ("node, $+1$", np.array([[-1.0, 0.0], [0.0, -2.0]]), [(s * 1.6, t * y) for s in (1, -1) for t in (1, -1)
                                                          for y in (0.5, 1.4)] + [(0, 1.6), (0, -1.6)], 6.0),
    ("focus, $+1$", np.array([[-0.25, -1.0], [1.0, -0.25]]), [(1.6, 1.6), (-1.6, -1.6)], 12.0),
    ("center, $+1$", np.array([[0.0, -1.0], [1.0, 0.0]]), [(0.5, 0.0), (1.4, 0.0)], 6.3),
]
RING = circle_points((0, 0), 1.0, 12)
for _, A, _, _ in TYPES:
    ind = turning_index(lambda p, A=A: A @ p, RING)
    assert abs(ind - np.sign(np.linalg.det(A))) < 1e-12, ind

ALT = ("Four square panels, each with a circle and twelve arrows on it. Saddle: the arrows turn once the other way "
       "round as one goes around the circle. Node, focus and center: the arrows point inward, spiral inward, or run "
       "along the circle, and turn once the same way.")


@figure("n4-phpl-index-types", size=(WIDE, 1.75), panels=4, alt=ALT)
def index_types(*cs):
    for c, (name, A, starts, t1) in zip(cs, TYPES):
        frame(c, *BOX)
        c.caption = name
        for p in starts:
            pts = linear_orbit(A, p, 0.0, t1, 500)
            draw_orbit(c, [(float(x), float(y)) for x, y in pts], BOX, at=0.25, color="muted", width=style.CONSTR)
        c.circle((0, 0), 1.0, color="ink", width=style.CTRL)
        field_arrows(c, lambda p, A=A: A @ p, RING, 0.32, color="accent")
        c.point((0, 0), color="ink", r=1.7)
