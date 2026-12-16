"""G1, Chapter 4, fig:tcon-quasi. A space where a component and a quasi-component differ.

The segments S_n = {1/n} x [0, 1] for n = 1, ..., N, with the two points p = (0, 0) and q = (0, 1). The x-axis is
stretched by SX. The program checks the two facts behind prop:tcon-quasi: for each eps the segments with 1/n < eps
meet the disc of radius eps about p (at their feet) and about q (at their tops), and the segments are pairwise
disjoint, at distance 1/n - 1/(n + 1) > 0, so each S_n is clopen in the space.
"""

import math

from mhb.figlib import FULL, figure

N = 25
SX = 2.6
for eps in (0.5, 0.2, 0.05):
    ns = [n for n in range(1, N + 1) if 1 / n < eps]
    assert ns and all(math.dist((1 / n, 0), (0, 0)) < eps and math.dist((1 / n, 1), (0, 1)) < eps for n in ns)
assert all(1 / n - 1 / (n + 1) > 0 for n in range(1, N))
ALT = ("Vertical segments of equal height standing at x = 1, 1/2, 1/3 and so on, crowding towards the left; at the "
       "left edge, where the segments accumulate, there is no segment, only two dots, p at the bottom and q at the top.")


@figure("g1-tcon-quasi", size=(FULL * 0.7, 2.0), alt=ALT)
def quasi(c):
    c.view(-0.4, SX + 0.25, -0.3, 1.25)
    for n in range(1, N + 1):
        c.segment((SX / n, 0), (SX / n, 1), color="accent", width=0.9 if n < 12 else 0.5)
    for n in (1, 2, 3):
        c.label((SX / n, 0), r"S_{%d}" % n, pos="below", size="footnotesize", gap=3)
    for y, name in ((0, "p"), (1, "q")):
        c.point((0, y), r=1.8)
        c.label((0, y), name, pos="left", size="footnotesize", gap=4)
