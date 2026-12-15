"""N3, Chapter 6, fig:mcon-sine-curve.

The topologist's sine curve: the graph of sin(1/x) for 0 < x <= 1, together with the segment of the y-axis from
-1 to 1. The graph oscillates faster and faster as x tends to 0, and each point of the segment is a limit of points
of the graph.

The method: the graph is sampled on a grid that is finer near 0, so that each oscillation gets many points. The
program checks that the graph comes within 0.02 of the points (0, y) for y = -1, -0.5, 0, 0.5, 1. The picture
stretches the x-axis by the factor K.
"""

import math

from mhb.figlib import FULL, figure

XS = [0.012 * (1 / 0.012) ** (k / 5999) for k in range(6000)]
PTS = [(x, math.sin(1 / x)) for x in XS]
for y in (-1, -0.5, 0, 0.5, 1):
    assert min(math.hypot(px, py - y) for px, py in PTS) < 0.02
K = 2.6
ALT = ("Axes with the graph of sine of 1 over x for x between 0 and 1. Near the y-axis the graph swings between "
       "-1 and 1 faster and faster. A thick segment on the y-axis from -1 to 1 is drawn in a second colour.")


@figure("n3-mcon-sine-curve", size=(FULL * 0.8, 2.2), alt=ALT)
def sine(c):
    c.view(-0.3, 3.15, -1.3, 1.4)
    c.axes(-0.1, 2.85, -1.2, 1.2, xticks=(K,), xticklabels=("1",), yticks=(-1, 1), over=0.12)
    c.curve([(K * x, y) for x, y in PTS], color="series1", width=0.5)
    c.segment((0, -1), (0, 1), color="series2", width=2.0)
    c.point((K, math.sin(1)), r=1.4)
    c.label((K, math.sin(1)), r"(1, \sin 1)", pos="above", size="scriptsize")
