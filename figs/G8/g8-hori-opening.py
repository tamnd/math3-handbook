"""G8, Chapter 6, fig:hori-opening.

Four curves from (-1, 0) to (1, 0) in the plane without the origin. Each one has two segments and goes through (0, h)
for h = 1, 0.5, 0.25 and 0.1. The program checks the lengths 2 sqrt(1 + h^2) = 2.828, 2.236, 2.062 and 2.010.
"""

import math

from mhb.figlib import WIDE, figure

LOOPS = ((1.0, "2.828"), (0.5, "2.236"), (0.25, "2.062"), (0.1, "2.010"))
for h, text in LOOPS:
    assert f"{2 * math.hypot(1, h):.3f}" == text
COLORS = ("series1", "series2", "series3", "series4")
ALT = ("Four roof-shaped paths between two points on a horizontal line. The tops of the paths come closer and closer to "
       "a missing point, drawn hollow, in the middle of the line.")


@figure("g8-hori-opening", size=(WIDE, 2.0), aspect="auto", alt=ALT)
def picture(ax):
    ax.path([(-1, 0), (1, 0)], color="muted", width=0.6, dash="dashed")
    for (h, text), color in zip(LOOPS, COLORS):
        ax.path([(-1, 0), (0, h), (1, 0)], color=color, width=1.1)
        ax.label((0, h), text, pos="above", color=color, size="footnotesize")
    ax.point((-1, 0), "p", pos="below")
    ax.point((1, 0), "q", pos="below")
    ax.point((0, 0), "0", pos="below", hollow=True)
