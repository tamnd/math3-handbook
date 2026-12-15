"""S12, Chapter 1, fig:apl-slide. A set square slides along a ruler, and its edge draws two lines. The ruler does
not turn, so the edge makes the same angle of 60 degrees with the ruler in both places, and the two lines are
parallel. This is the way to draw parallel lines from S7.

Method: the ruler is a long thin rectangle along y = 0; the set square is a right triangle with its legs 1.0 along
the ruler and its slanted edge at 60 degrees, drawn at x = 0 and at x = 2.4. The lines along the slanted edge are
extended. The code checks that the angle at both corners is 60 degrees.
"""

import os
import sys

sys.path.insert(0, os.path.dirname(__file__))
from s12kit_apl import LIGHT, direction, full_line, kid, mark, polar  # noqa: E402

from mhb.figlib import WIDE, figure, tint  # noqa: E402

ANG = 60
LEG = 1.0
SHIFT = 2.4


def square_at(x):
    p = (x, 0.0)
    q = (x + LEG, 0.0)
    r = (q[0], polar(p, LEG / 0.5, ANG)[1])     # the top corner, above q: the right angle is at q
    return p, q, r


P0, Q0, R0 = square_at(0.0)
P1, Q1, R1 = square_at(SHIFT)
assert abs(direction(P0, R0) - ANG) < 1e-9 and abs(direction(P1, R1) - ANG) < 1e-9


@figure("s12-apl-slide", size=(WIDE, 2.0), alt="A ruler lies flat. A set square stands on it in two places, one to the right of the other. Its slanted edge makes 60 degrees with the ruler in both places, and the lines along the edge are parallel.")
def apl_slide(c):
    kid(c)
    c.polygon([(-1.2, 0.0), (5.0, 0.0), (5.0, -0.35), (-1.2, -0.35)], fill=tint("muted", 0.8), color="ink",
              width=0.6)
    for k in range(-1, 50):
        x = -1.2 + 0.125 * (k + 1)
        if x < 5.0:
            c.segment((x, 0.0), (x, -0.08 if k % 4 else -0.15), color="ink", width=0.3)
    c.text((4.4, -0.62), "ruler", size="normalsize")
    for p, q, r, light in ((P0, Q0, R0, True), (P1, Q1, R1, False)):
        c.polygon([p, q, r], fill=LIGHT if light else tint("accent", 0.65), color="ink", width=0.8)
        full_line(c, p, ANG, 0.6, 2.6, color="ink")
        mark(c, p, 0, ANG, label=r"60^\circ", r=15, color="ink")
    c.arrow((Q0[0] + 0.15, 0.3), (P1[0] - 0.1, 0.3), color="accent")
    c.text(((Q0[0] + P1[0]) / 2, 0.55), "slide", size="normalsize", color="accent")
