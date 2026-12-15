"""S12, Chapter 7, fig:sqr-abs. The graph of y = sqrt(x^2) for x from -4 to 4, which is the graph of y = |x|: two
half lines that meet at the origin. The dashed line y = x agrees with it only for x >= 0. The points (-3, 3) and
(3, 3) are marked.

Method: the values sqrt(x^2) are computed at 81 points and checked to equal |x|. The marked points come from the same
rule, and the code checks that the value at -3 is 3 and not -3.
"""

import math

from mhb.figlib import WIDE, figure

XS = [k / 10 for k in range(-40, 41)]
assert all(abs(math.sqrt(x * x) - abs(x)) < 1e-12 for x in XS)
assert math.sqrt((-3) ** 2) == 3


@figure("s12-sqr-abs", size=(WIDE, 2.4), alt="Axes from minus 4 to 4. A V-shaped graph with its corner at the origin goes up to the left and to the right. The points minus 3, 3 and 3, 3 are marked. A dashed line y equals x goes down to the left, under the V.")
def absgraph(c):
    c.axes(-4, 4, -3, 4, xticks=range(-3, 4), yticks=range(-3, 4), zero="")
    c.segment((-3, -3), (0, 0), color="muted", dash="dashed")
    c.curve([(x, math.sqrt(x * x)) for x in XS])
    for x in (-3, 3):
        c.point((x, abs(x)), color="accent")
    c.label((-3, 3), "(-3,\\ 3)", pos="below left")
    c.label((3, 3), "(3,\\ 3)", pos="below right")
    c.label((-3, -3), "y = x", pos="below right")
    c.label((4, 4), "y = \\sqrt{x^2}", pos="right")
