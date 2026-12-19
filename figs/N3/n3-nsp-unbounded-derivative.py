"""N3, Chapter 7, fig:nsp-unbounded-derivative.

The functions sin(nx) on [0, pi] for n = 2 and n = 6 both have the sup norm 1. Their derivatives n cos(nx) have the
sup norm n, which is the slope of the tangent at 0, drawn as a short segment. So no constant M gives
||f'|| <= M ||f|| for all f, and d/dx is not a bounded map for the sup norm.

The method: the program checks the two norms on a grid for each n drawn.
"""

import math

from mhb.figlib import FULL, figure

XS = [math.pi * i / 600 for i in range(601)]
for n in (2, 6):
    assert abs(max(abs(math.sin(n * x)) for x in XS) - 1) < 1e-4
    assert abs(max(abs(n * math.cos(n * x)) for x in XS) - n) < 1e-9
ALT = ("Axes with x from 0 to pi and y from -1 to 1. Two sine waves of height 1: a slow wave with two humps and a "
       "fast wave with six humps. At the origin a short tangent segment for each wave shows the slope 2 for the "
       "slow wave and the slope 6 for the fast wave.")


@figure("n3-nsp-unbounded-derivative", size=(FULL * 0.75, 1.9), alt=ALT)
def waves(c):
    c.view(-0.35, 4.15, -1.3, 1.45)
    c.axes(0, math.pi + 0.4, -1.1, 1.1, xticks=(math.pi,), xticklabels=("",), yticks=(-1, 1), over=0.35)
    # The curves cross the axis at pi, so its tick label sits below right of the tick.
    c.label((math.pi, 0), r"\pi", pos="below right", size="footnotesize")
    c.curve([(x, math.sin(2 * x)) for x in XS], color="series1", width=1.0)
    c.curve([(x, math.sin(6 * x)) for x in XS], color="series2", width=1.0)
    c.segment((0, 0), (0.65, 1.3), color="series1", width=0.6, dash="dashed")
    c.segment((0, 0), (0.22, 1.32), color="series2", width=0.6, dash="dashed")
    c.label((3 * math.pi / 4, -1), r"\sin 2x", pos="below right", size="scriptsize", color="series1")
    c.label((5 * math.pi / 12, 1), r"\sin 6x", pos="above right", size="scriptsize", color="series2")
