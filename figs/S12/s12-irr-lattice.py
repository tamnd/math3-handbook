"""S12, Chapter 8, fig:irr-lattice. The points (q, p) with whole coordinates, 0 <= q <= 12 and 0 <= p <= 17, and the
line p = sqrt(2) q through the origin. The points (2, 3), (5, 7) and (12, 17), the best fractions 3/2, 7/5 and
17/12, are marked in the accent; the line passes near them and through no point except the origin.

Method: best_p of the kit gives the closest p for each q in whole numbers. The code checks that p^2 - 2 q^2 is not
0 for every point of the picture except the origin, so no point lies on the line.
"""

import os
import sys

sys.path.insert(0, os.path.dirname(__file__))
from s12kit_irr import best_p  # noqa: E402

from mhb.figlib import figure  # noqa: E402

Q, P = 12, 17
assert all(p * p != 2 * q * q for q in range(Q + 1) for p in range(P + 1) if (q, p) != (0, 0))
NEAR = [(2, 3), (5, 7), (12, 17)]
assert all(best_p(q) == p and abs(p * p - 2 * q * q) == 1 for q, p in NEAR)
R = 2 ** 0.5


@figure("s12-irr-lattice", size=(2.9, 3.5), alt="A grid of dots for the points with whole coordinates q from 0 to 12 and p from 0 to 17, and a straight line from the origin with slope root 2. The dots (2, 3), (5, 7) and (12, 17) are coloured and lie near the line, but no dot is on it.")
def lattice(c):
    c.axes(0, Q + 0.4, 0, P + 0.4, xlabel="q", ylabel="p", xticks=range(0, Q + 1, 2), yticks=range(0, P + 1, 2))
    for q in range(Q + 1):
        for p in range(P + 1):
            if (q, p) not in NEAR:
                c.point((q, p), color="muted", r=0.9)
    c.segment((0, 0), ((P + 0.3) / R, P + 0.3), color="accent", width=1.0)
    c.label(((P + 0.3) / R, P + 0.3), r"p = \sqrt{2}\,q", pos="above", color="accent")
    for (q, p), pos in zip(NEAR, ("left", "left", "right")):
        c.point((q, p), color="accent", r=1.8)
        c.label((q, p), f"({q}, {p})", pos=pos, size="footnotesize", halo=True)
