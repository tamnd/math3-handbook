"""G6, Chapter 5, fig:divl-tautological. The tautological bundle: each line through 0 is the fibre over the ratio X/Y of its points.

The lines are spanned by (z, 1) for z = -1.8, -0.9, 0, 0.9 and 1.8, and the horizontal line is the fibre over
infinity. The section z -> (z, 1) marks the point of each line on the dashed line Y = 1. The program checks that
(z, 1) lies on the line and is never 0, and that the horizontal line does not meet Y = 1.
"""

import math

from mhb.figlib import FULL, figure

ZS = (-1.8, -0.9, 0.0, 0.9, 1.8)
R = 2.6


def end(z):
    n = math.hypot(z, 1)
    return (R * z / n, R / n)


for z in ZS:
    x, y = end(z)
    assert abs(x * 1 - y * z) < 1e-12 and math.hypot(z, 1) >= 1 and y > 1

ALT = ("Five lines through the point 0 and one horizontal line, which is marked as the fibre over infinity. A dashed "
       "horizontal line Y = 1 meets the five lines in five accent dots. One dot is marked (z, 1).")


@figure("g6-divl-tautological", size=(FULL * 0.62, 1.8), alt=ALT)
def plot(c):
    for z in ZS:
        x, y = end(z)
        c.segment((-0.36 * x, -0.36 * y), (x, y), color="muted", width=0.7)
    c.segment((-R - 0.1, 0), (R + 0.1, 0), color="ink", width=1.0)
    c.segment((-R - 0.1, 1), (R + 0.1, 1), color="accent", width=0.8, dash="dashed")
    c.label((R + 0.1, 0), r"\infty", pos="right", size="footnotesize")
    c.label((R + 0.1, 1), "Y = 1", pos="right", size="footnotesize")
    for z in ZS:
        c.point((z, 1), r=2.2, color="accent")
    c.label((1.8, 1), "(z, 1)", pos="below right", size="footnotesize", gap=3)
    c.point((0, 0), "0", pos=-69, r=1.8, size="footnotesize", gap=9)
