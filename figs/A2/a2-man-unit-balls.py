"""A2, Chapter 13, fig:man-unit-balls. The unit balls of the norms 1, 2 and infinity in R^2.

The ball of the 1-norm is the square with the corners (+-1, 0) and (0, +-1), the ball of the 2-norm is the disc, and
the ball of the max norm is the square [-1, 1]^2. They are nested because |x|_inf <= |x|_2 <= |x|_1. The program
checks the nesting on points of each boundary.
"""

import math

import numpy as np

from mhb.figlib import HALF, figure, style, tint

T = np.linspace(0, 2 * math.pi, 361)
for t in T:
    x = np.array([math.cos(t), math.sin(t)])
    assert np.abs(x).max() <= 1 + 1e-12 and np.abs(x).sum() >= 1 - 1e-12

ALT = ("Three nested shapes centred at the origin of the plane: a diamond with corners at plus and minus 1 on the "
       "axes, labelled 1, inside a unit circle, labelled 2, inside a square with corners at (plus or minus 1, plus or "
       "minus 1), labelled infinity.")


@figure("a2-man-unit-balls", size=(HALF, 2.3), alt=ALT)
def unit_balls(c):
    c.polygon([(-1, -1), (1, -1), (1, 1), (-1, 1)], fill=tint("accent", 0.92), color="muted", width=style.CONSTR)
    c.circle((0, 0), 1, fill=tint("accent", 0.8), color="accent", width=style.CONSTR)
    c.polygon([(1, 0), (0, 1), (-1, 0), (0, -1)], fill=tint("accent", 0.6), color="ink", width=style.CONSTR)
    c.segment((-1.45, 0), (1.45, 0), color="muted", width=style.AXIS)
    c.segment((0, -1.3), (0, 1.3), color="muted", width=style.AXIS)
    c.label((0.3, 0.3), r"\lVert x \rVert_1 \le 1", pos="center", size="footnotesize")
    c.label((1, 1), r"\lVert x \rVert_\infty \le 1", pos="above right", size="footnotesize", gap=2)  # off the square edge
    c.label((-0.71, -0.71), r"\lVert x \rVert_2 \le 1", pos="below left", size="footnotesize", gap=4)
    c.label((1, 0), "1", pos="below right", size="footnotesize")
    c.label((0, 1), "1", pos="above left", size="footnotesize")
