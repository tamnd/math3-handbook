"""A7, Chapter 10, fig:dede-lattice-bound. The bound for a short vector, for the ideal Q of Z[sqrt(-5)].

The bound of eq:dede-short-bound is N(alpha) <= (2/sqrt 3) sqrt 5 N(Q) = sqrt(20/3) * 3 = 7.745..., the square of the
radius of the disc. The program lists the points of Q in the disc: 0 and +-(1 + sqrt(-5)), of norm 6.
"""

import math

from mhb.figlib import WIDE, figure, tint

S = math.sqrt(5)
R2 = 2 / math.sqrt(3) * S * 3
assert abs(R2 - 3 * math.sqrt(20 / 3)) < 1e-12 and 7.74 < R2 < 7.75
Q = [(a, b) for a in range(-5, 6) for b in range(-2, 3) if (a - b) % 3 == 0]
IN = sorted(u for u in Q if u[0] ** 2 + 5 * u[1] ** 2 <= R2)
assert IN == [(-1, -1), (0, 0), (1, 1)]
assert min(a * a + 5 * b * b for a, b in Q if (a, b) != (0, 0)) == 6

ALT = ("A lattice of filled points with a shaded disc around the point 0. A radius of the disc is labeled r. Two "
       "lattice points other than 0 lie in the disc, 1 + sqrt(-5) and its negative, both labeled. The point 3 lies "
       "outside the disc.")

COL = "accent"


@figure("a7-dede-lattice-bound", size=(WIDE * 0.8, 2.6), alt=ALT)
def bound(c):
    r = math.sqrt(R2)
    c.circle((0, 0), r, color=COL, width=0.8, fill=tint(COL, 0.88))
    t = math.radians(150)
    c.segment((0, 0), (r * math.cos(t), r * math.sin(t)), color="muted", width=0.7, dash="dashed")
    c.label((0.55 * r * math.cos(t), 0.55 * r * math.sin(t)), "r", pos="above", size="footnotesize")
    for a, b in Q:
        c.point((a, b * S), color=COL, r=2.0)
    c.label((0, 0), "0", pos="below right", size="footnotesize")
    c.label((3, 0), "3", pos="below", size="footnotesize")
    c.label((1, S), r"1 + \sqrt{-5}", pos="below", size="footnotesize")
    c.label((-1, -S), r"-1 - \sqrt{-5}", pos="above", size="footnotesize")
