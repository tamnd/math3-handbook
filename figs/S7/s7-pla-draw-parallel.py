"""S7, Chapter 1, fig:pla-draw-parallel. How to draw parallel lines with a ruler and a set square. The ruler stays
still. The set square sits on the ruler, and we draw a line along its long edge. Then we slide the set square along
the ruler, without turning it, and draw a second line along the same edge. The two lines are parallel.

Method: the set square has its right angle at (x, 0) and legs of 1.6 and 2.2; the long edge runs from (x + 1.6, 0)
to (x, 2.2), so the two drawn lines have the same slope, which an assert checks.
"""

import os
import sys

sys.path.insert(0, os.path.dirname(__file__))
from s7_pla import LIGHT, kid, rect  # noqa: E402

from mhb.figlib import WIDE, figure  # noqa: E402

BASE, TALL = 1.6, 2.2
X1, X2 = 0.6, 3.0


def edge(x, over=0.5):
    """The line along the long edge of the set square at x, from the ruler to a little past the top corner."""
    p, q = (x + BASE, 0.0), (x, TALL)
    dx, dy = (q[0] - p[0]) / 2.72, (q[1] - p[1]) / 2.72
    return p, (q[0] + over * dx, q[1] + over * dy)


S1 = (edge(X1)[1][1] - edge(X1)[0][1]) / (edge(X1)[1][0] - edge(X1)[0][0])
S2 = (edge(X2)[1][1] - edge(X2)[0][1]) / (edge(X2)[1][0] - edge(X2)[0][0])
assert abs(S1 - S2) < 1e-12


@figure("s7-pla-draw-parallel", size=(WIDE, 1.75), alt="A ruler lies flat. A set square sits on it in two places, the first drawn dashed. A line is drawn along the long edge of the set square in each place. An arrow along the ruler shows the slide. The two lines are parallel.")
def pla_draw_parallel(c):
    kid(c, "normalsize")
    rect(c, -0.4, -0.95, 6.0, 0.0, fill=LIGHT)
    for k in range(1, 26):
        c.segment((-0.4 + 0.25 * k, 0.0), (-0.4 + 0.25 * k, -0.12 if k % 4 else -0.22), width=0.35)
    c.polygon([(X1, 0), (X1 + BASE, 0), (X1, TALL)], fill=None, width=0.8, dash="dashed")
    c.polygon([(X2, 0), (X2 + BASE, 0), (X2, TALL)], fill=LIGHT, width=0.9)
    c.right_angle((X2, 0), (X2 + 1, 0), (X2, 1), s=6)
    for x in (X1, X2):
        p, q = edge(x)
        c.segment(p, q, color="accent", width=1.5)
    c.arrow((X1 + 0.3, -0.42), (X2 + 0.3, -0.42), color="ink", width=0.9)
    c.text((X1 + 1.5, -0.72), "slide", pos="center", size="normalsize")
    c.text((5.0, -0.55), "ruler", pos="center", size="normalsize")
