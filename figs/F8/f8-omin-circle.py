"""F8 Chapter 13, fig:omin-circle. The 13 pieces of the plane that belong to the unit circle.

The program counts the roots of y^2 = 1 - x^2 at a sample point of each column and checks that the columns have
1, 3, 5, 3, 1 pieces.
"""

import math
from fractions import Fraction as Q

from mhb.figlib import FULL, figure, tint

SAMPLES = [Q(-2), Q(-1), Q(0), Q(1), Q(2)]
ROOTS = [0 if x * x > 1 else 1 if x * x == 1 else 2 for x in SAMPLES]
COUNT = [2 * k + 1 for k in ROOTS]
assert COUNT == [1, 3, 5, 3, 1] and sum(COUNT) == 13

ALT = ("The unit circle with a shaded region inside. Two dotted vertical lines pass through (-1, 0) and (1, 0), and "
       "these two points are marked. The upper and the lower arc have different colors from the lines. Below the "
       "picture stand the numbers 1, 3, 5, 3, 1, one under each strip and each line.")


@figure("f8-omin-circle", size=(FULL * 0.7, 2.5), alt=ALT)
def circle(c):
    n = 60
    up = [(math.cos(math.pi * k / n), math.sin(math.pi * k / n)) for k in range(n + 1)]
    low = [(x, -y) for x, y in reversed(up)]
    c.region(up + low, "accent", 0.86)
    c.curve(up, color="accent", width=1.4)
    c.curve(low, color="accent", width=1.4)
    for x in (-1, 1):
        c.segment((x, -1.45), (x, 1.45), color="muted", width=0.7, dash="dashed")
        c.point((x, 0), r=2.4)
    c.arrow((-2.6, -1.62), (2.7, -1.62), color="muted", width=0.5)
    c.label((2.7, -1.62), "x", pos="right", size="footnotesize", gap=3)
    for x in (-1, 1):
        c.tick((x, -1.62))
        c.label((x, -1.62), str(x), pos="below", size="footnotesize", gap=4, color="muted")
    for x, k in zip((-1.8, -1, 0, 1, 1.8), COUNT):
        c.label((x, -2.12), str(k), pos="center", size="small", color="accent")
